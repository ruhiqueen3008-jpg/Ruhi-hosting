package com.githubnext.app.engine.zip

import android.content.Context
import android.net.Uri
import android.os.storage.StorageManager
import android.provider.OpenableColumns
import com.githubnext.app.domain.model.ZipArchivePreview
import com.githubnext.app.domain.model.ZipEntryPreview
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import net.lingala.zip4j.ZipFile
import net.lingala.zip4j.model.FileHeader
import java.io.File
import java.io.FileInputStream
import java.io.FileOutputStream
import java.security.MessageDigest
import javax.inject.Inject
import javax.inject.Singleton

data class ExtractedFileItem(
    val repoPath: String,
    val localFile: File,
    val fileMode: String,
    val sizeBytes: Long,
)

@Singleton
class SafeZipExtractor @Inject constructor(
    @ApplicationContext private val context: Context,
) {
    companion object {
        const val MAX_PATH_DEPTH = 32
        const val MAX_COMPRESSION_RATIO = 100.0
        const val MIN_FREE_STORAGE_BUFFER_BYTES = 250L * 1024L * 1024L // 250 MB safety floor
        const val MAX_SINGLE_BLOB_BYTES = 100L * 1024L * 1024L // 100 MB Git Data API ceiling

        private val DEFAULT_EXCLUDED_SEGMENTS = setOf(
            "__MACOSX",
            ".DS_Store",
            ".git",
            "Thumbs.db",
            "node_modules",
        )

        fun computeGitBlobSha1(file: File): String {
            val digest = MessageDigest.getInstance("SHA-1")
            val header = "blob ${file.length()}\u0000".toByteArray(Charsets.US_ASCII)
            digest.update(header)
            val buffer = ByteArray(64 * 1024)
            FileInputStream(file).use { fis ->
                while (true) {
                    val read = fis.read(buffer)
                    if (read <= 0) break
                    digest.update(buffer, 0, read)
                }
            }
            return digest.digest().joinToString("") { "%02x".format(it) }
        }

        fun normalizeZipPath(raw: String): String {
            return raw.replace('\\', '/')
                .trimStart('/')
                .replace(Regex("/+"), "/")
        }

        fun isExcludedByDefault(normalizedPath: String): Boolean {
            val segments = normalizedPath.split('/').filter { it.isNotEmpty() }
            return segments.any { it in DEFAULT_EXCLUDED_SEGMENTS }
        }

        fun detectCommonTopFolder(paths: List<String>): String? {
            val nonExcluded = paths.filterNot { isExcludedByDefault(it) }
                .filter { it.isNotBlank() && !it.endsWith("/") }
            if (nonExcluded.isEmpty()) return null
            val firstSegments = nonExcluded.map { it.substringBefore('/', missingDelimiterValue = "") }
            val candidate = firstSegments.first()
            if (candidate.isBlank()) return null
            return if (firstSegments.all { it == candidate }) candidate else null
        }

        fun isSafeRelativePath(normalizedPath: String): Boolean {
            if (normalizedPath.isBlank()) return false
            if (normalizedPath.startsWith("/") || normalizedPath.contains(":")) return false
            val segments = normalizedPath.split('/').filter { it.isNotEmpty() }
            if (segments.size > MAX_PATH_DEPTH) return false
            return segments.none { it == ".." || it == "." }
        }
    }

    suspend fun copySafUriToTempZip(uri: Uri, targetFile: File): String = withContext(Dispatchers.IO) {
        targetFile.parentFile?.mkdirs()
        val displayName = resolveDisplayName(uri) ?: "archive.zip"
        context.contentResolver.openInputStream(uri)?.use { input ->
            FileOutputStream(targetFile).use { output ->
                input.copyTo(output, bufferSize = 64 * 1024)
            }
        } ?: error("Unable to open selected file stream.")
        displayName
    }

    suspend fun inspectZip(zipFileOnDisk: File, displayName: String): ZipArchivePreview = withContext(Dispatchers.IO) {
        ZipFile(zipFileOnDisk).use { zf ->
            val headers = zf.fileHeaders
            validateHeadersSecurity(headers, zipFileOnDisk.parentFile ?: context.cacheDir)

            val entries = headers.map { header ->
                val norm = normalizeZipPath(header.fileName)
                ZipEntryPreview(
                    rawPath = header.fileName,
                    normalizedPath = norm,
                    uncompressedSize = header.uncompressedSize.coerceAtLeast(0L),
                    isDirectory = header.isDirectory,
                    isExcludedByDefault = isExcludedByDefault(norm),
                )
            }
            val activeFiles = entries.filter { !it.isDirectory && !it.isExcludedByDefault }
            ZipArchivePreview(
                fileName = displayName,
                totalFiles = activeFiles.size,
                totalUncompressedBytes = activeFiles.sumOf { it.uncompressedSize },
                isEncrypted = zf.isEncrypted,
                commonTopFolder = detectCommonTopFolder(entries.map { it.normalizedPath }),
                entries = entries,
            )
        }
    }

    suspend fun extractSafely(
        zipFileOnDisk: File,
        stagingDir: File,
        stripTopFolder: String?,
        targetSubfolder: String,
        passwordChars: CharArray?,
        preserveEmptyFolders: Boolean = true,
    ): List<ExtractedFileItem> = withContext(Dispatchers.IO) {
        stagingDir.mkdirs()
        val canonicalRoot = stagingDir.canonicalPath + File.separator
        val extracted = mutableListOf<ExtractedFileItem>()
        val emptyDirs = mutableSetOf<String>()
        val populatedDirs = mutableSetOf<String>()
        val cleanSubfolder = targetSubfolder.trim('/').takeIf { it.isNotEmpty() }

        try {
            val zf = if (passwordChars != null && passwordChars.isNotEmpty()) {
                ZipFile(zipFileOnDisk, passwordChars)
            } else {
                ZipFile(zipFileOnDisk)
            }

            zf.use { archive ->
                val headers = archive.fileHeaders
                validateHeadersSecurity(headers, stagingDir)

                for (header in headers) {
                    val norm = normalizeZipPath(header.fileName)
                    if (isExcludedByDefault(norm)) continue

                    val stripped = if (!stripTopFolder.isNullOrBlank() && norm.startsWith("$stripTopFolder/")) {
                        norm.removePrefix("$stripTopFolder/")
                    } else if (!stripTopFolder.isNullOrBlank() && norm == stripTopFolder) {
                        continue
                    } else {
                        norm
                    }

                    if (stripped.isBlank()) continue
                    val cleanRelative = stripped.trimEnd('/')
                    if (!isSafeRelativePath(cleanRelative)) continue

                    val finalRepoPath = if (cleanSubfolder != null) "$cleanSubfolder/$cleanRelative" else cleanRelative

                    if (header.isDirectory) {
                        emptyDirs.add(finalRepoPath)
                        continue
                    }

                    val outFile = File(stagingDir, finalRepoPath)
                    if (!outFile.canonicalPath.startsWith(canonicalRoot)) {
                        throw SecurityException("Blocked Zip-Slip path: $norm")
                    }
                    outFile.parentFile?.mkdirs()

                    archive.getInputStream(header).use { zis ->
                        FileOutputStream(outFile).use { fos ->
                            val buf = ByteArray(64 * 1024)
                            var written = 0L
                            while (true) {
                                val read = zis.read(buf)
                                if (read <= 0) break
                                written += read
                                if (written > MAX_SINGLE_BLOB_BYTES) {
                                    throw IllegalStateException("File exceeds 100 MB Git Data API limit: $finalRepoPath")
                                }
                                fos.write(buf, 0, read)
                            }
                        }
                    }

                    // Track populated parent directories
                    var parent = finalRepoPath.substringBeforeLast('/', "")
                    while (parent.isNotEmpty()) {
                        populatedDirs.add(parent)
                        parent = parent.substringBeforeLast('/', "")
                    }

                    val isExecutable = isUnixExecutable(header)
                    extracted.add(
                        ExtractedFileItem(
                            repoPath = finalRepoPath,
                            localFile = outFile,
                            fileMode = if (isExecutable) "100755" else "100644",
                            sizeBytes = outFile.length(),
                        )
                    )
                }
            }

            if (preserveEmptyFolders) {
                val trulyEmpty = emptyDirs.filterNot { it in populatedDirs }
                for (dir in trulyEmpty) {
                    val gitkeepPath = "$dir/.gitkeep"
                    val outFile = File(stagingDir, gitkeepPath)
                    if (outFile.canonicalPath.startsWith(canonicalRoot)) {
                        outFile.parentFile?.mkdirs()
                        if (!outFile.exists()) outFile.createNewFile()
                        extracted.add(
                            ExtractedFileItem(
                                repoPath = gitkeepPath,
                                localFile = outFile,
                                fileMode = "100644",
                                sizeBytes = 0L,
                            )
                        )
                    }
                }
            }
        } finally {
            passwordChars?.fill('\u0000')
        }

        extracted
    }

    private fun validateHeadersSecurity(headers: List<FileHeader>, destinationDir: File) {
        val seenOffsets = HashSet<Long>(headers.size)
        var totalUncompressed = 0L

        for (header in headers) {
            val norm = normalizeZipPath(header.fileName).trimEnd('/')
            if (norm.isNotEmpty() && !isSafeRelativePath(norm)) {
                throw SecurityException("Unsafe path detected in ZIP archive: ${header.fileName}")
            }
            if (isUnixSymlink(header)) {
                throw SecurityException("Symlinks are blocked for security: ${header.fileName}")
            }
            if (!header.isDirectory) {
                if (!seenOffsets.add(header.offsetLocalHeader)) {
                    throw SecurityException("Duplicate/overlapping local file header detected (possible archive aliasing).")
                }
                val comp = header.compressedSize.coerceAtLeast(1L)
                val uncomp = header.uncompressedSize.coerceAtLeast(0L)
                if (uncomp > 10L * 1024L * 1024L && (uncomp.toDouble() / comp.toDouble()) > MAX_COMPRESSION_RATIO) {
                    throw SecurityException("Suspicious compression ratio (possible zip bomb): ${header.fileName}")
                }
                totalUncompressed += uncomp
            }
        }

        val availableBytes = runCatching {
            val sm = context.getSystemService(StorageManager::class.java)
            sm.getAllocatableBytes(sm.getUuidForPath(destinationDir))
        }.getOrElse { destinationDir.usableSpace }

        if (totalUncompressed + MIN_FREE_STORAGE_BUFFER_BYTES > availableBytes) {
            throw IllegalStateException(
                "Not enough storage to extract archive safely (needs ${totalUncompressed / (1024 * 1024)} MB plus 250 MB buffer)."
            )
        }
    }

    private fun isUnixSymlink(header: FileHeader): Boolean {
        val ext = header.externalFileAttributes ?: return false
        if (ext.size < 4) return false
        val unixMode = ((ext[3].toInt() and 0xFF) shl 8) or (ext[2].toInt() and 0xFF)
        return (unixMode and 0xF000) == 0xA000
    }

    private fun isUnixExecutable(header: FileHeader): Boolean {
        val ext = header.externalFileAttributes ?: return false
        if (ext.size < 4) return false
        val unixMode = ((ext[3].toInt() and 0xFF) shl 8) or (ext[2].toInt() and 0xFF)
        return (unixMode and 0x49) != 0
    }

    fun resolveDisplayName(uri: Uri): String? {
        return context.contentResolver.query(uri, arrayOf(OpenableColumns.DISPLAY_NAME), null, null, null)?.use { c ->
            if (c.moveToFirst()) c.getString(0) else null
        }
    }
}
