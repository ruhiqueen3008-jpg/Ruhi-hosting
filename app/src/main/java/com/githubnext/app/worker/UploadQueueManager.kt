package com.githubnext.app.worker

import android.content.Context
import android.net.Uri
import androidx.work.Constraints
import androidx.work.ExistingWorkPolicy
import androidx.work.NetworkType
import androidx.work.OneTimeWorkRequestBuilder
import androidx.work.WorkManager
import androidx.work.workDataOf
import com.githubnext.app.data.local.UploadFileCheckpointEntity
import com.githubnext.app.data.local.UploadJobDao
import com.githubnext.app.data.local.UploadJobEntity
import com.githubnext.app.domain.model.CollisionStrategy
import com.githubnext.app.domain.model.UploadPhase
import com.githubnext.app.engine.zip.SafeZipExtractor
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.withContext
import java.io.File
import java.io.FileOutputStream
import java.util.UUID
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class UploadQueueManager @Inject constructor(
    @ApplicationContext private val context: Context,
    private val uploadJobDao: UploadJobDao,
    private val safeZipExtractor: SafeZipExtractor,
) {
    private val workManager: WorkManager by lazy { WorkManager.getInstance(context) }

    val jobsFlow: Flow<List<UploadJobEntity>> = uploadJobDao.observeAllJobs()

    suspend fun enqueueZipUpload(
        owner: String,
        repo: String,
        branch: String,
        zipFileOnDisk: File,
        displayName: String,
        stripTopFolder: String?,
        targetSubfolder: String,
        commitMessage: String,
        collisionStrategy: CollisionStrategy,
        passwordChars: CharArray?,
    ): Result<String> = withContext(Dispatchers.IO) {
        runCatching {
            val jobId = UUID.randomUUID().toString()
            val stagingDir = File(context.cacheDir, "zip_jobs/$jobId/extracted")

            uploadJobDao.upsertJob(
                UploadJobEntity(
                    jobId = jobId,
                    owner = owner,
                    repo = repo,
                    branch = branch,
                    targetSubfolder = targetSubfolder,
                    commitMessage = commitMessage.ifBlank { "feat: upload $displayName" },
                    collisionStrategy = collisionStrategy.name,
                    sourceLabel = displayName,
                    phase = UploadPhase.EXTRACTING.name,
                )
            )

            val extracted = safeZipExtractor.extractSafely(
                zipFileOnDisk = zipFileOnDisk,
                stagingDir = stagingDir,
                stripTopFolder = stripTopFolder,
                targetSubfolder = targetSubfolder,
                passwordChars = passwordChars,
            )
            if (extracted.isEmpty()) {
                error("No uploadable files found inside $displayName.")
            }

            val checkpoints = extracted.map { item ->
                UploadFileCheckpointEntity(
                    jobId = jobId,
                    repoPath = item.repoPath,
                    localFilePath = item.localFile.absolutePath,
                    fileMode = item.fileMode,
                    sizeBytes = item.sizeBytes,
                    status = "PENDING",
                )
            }
            uploadJobDao.insertCheckpoints(checkpoints)
            uploadJobDao.updateProgress(jobId, UploadPhase.QUEUED.name, checkpoints.size, 0, 0)
            scheduleWorker(jobId)
            jobId
        }
    }

    suspend fun enqueueFilesUpload(
        owner: String,
        repo: String,
        branch: String,
        targetFolder: String,
        uris: List<Uri>,
        commitMessage: String,
    ): Result<String> = withContext(Dispatchers.IO) {
        runCatching {
            if (uris.isEmpty()) error("No files selected.")
            val jobId = UUID.randomUUID().toString()
            val stagingDir = File(context.cacheDir, "zip_jobs/$jobId/files").apply { mkdirs() }
            val cleanPrefix = targetFolder.trim('/').takeIf { it.isNotEmpty() }

            val checkpoints = mutableListOf<UploadFileCheckpointEntity>()
            for (uri in uris) {
                val fileName = safeZipExtractor.resolveDisplayName(uri) ?: "file_${UUID.randomUUID().toString().take(8)}"
                val outFile = File(stagingDir, fileName)
                context.contentResolver.openInputStream(uri)?.use { input ->
                    FileOutputStream(outFile).use { output ->
                        input.copyTo(output, bufferSize = 64 * 1024)
                    }
                } ?: continue

                if (outFile.length() > SafeZipExtractor.MAX_SINGLE_BLOB_BYTES) {
                    error("File '$fileName' exceeds 100 MB Git Data API limit.")
                }

                val repoPath = if (cleanPrefix != null) "$cleanPrefix/$fileName" else fileName
                checkpoints.add(
                    UploadFileCheckpointEntity(
                        jobId = jobId,
                        repoPath = repoPath,
                        localFilePath = outFile.absolutePath,
                        fileMode = "100644",
                        sizeBytes = outFile.length(),
                        status = "PENDING",
                    )
                )
            }

            if (checkpoints.isEmpty()) error("Unable to read selected files.")

            val label = if (checkpoints.size == 1) checkpoints.first().repoPath else "${checkpoints.size} files"
            uploadJobDao.upsertJob(
                UploadJobEntity(
                    jobId = jobId,
                    owner = owner,
                    repo = repo,
                    branch = branch,
                    targetSubfolder = targetFolder,
                    commitMessage = commitMessage.ifBlank { "feat: upload $label" },
                    collisionStrategy = CollisionStrategy.OVERWRITE.name,
                    sourceLabel = label,
                    phase = UploadPhase.QUEUED.name,
                    totalFiles = checkpoints.size,
                )
            )
            uploadJobDao.insertCheckpoints(checkpoints)
            scheduleWorker(jobId)
            jobId
        }
    }

    suspend fun retryJob(jobId: String) {
        uploadJobDao.resetFailedCheckpoints(jobId)
        val job = uploadJobDao.getJob(jobId) ?: return
        uploadJobDao.updateProgress(
            jobId = jobId,
            phase = UploadPhase.QUEUED.name,
            total = job.totalFiles,
            uploaded = job.uploadedFiles,
            skipped = job.skippedFiles,
            error = null,
        )
        scheduleWorker(jobId)
    }

    suspend fun cancelJob(jobId: String) {
        workManager.cancelUniqueWork("upload_$jobId")
        val job = uploadJobDao.getJob(jobId) ?: return
        uploadJobDao.updateProgress(
            jobId = jobId,
            phase = UploadPhase.CANCELLED.name,
            total = job.totalFiles,
            uploaded = job.uploadedFiles,
            skipped = job.skippedFiles,
            error = "Cancelled by user",
        )
        runCatching { File(context.cacheDir, "zip_jobs/$jobId").deleteRecursively() }
    }

    suspend fun clearFinishedJobs() {
        uploadJobDao.clearFinished()
    }

    private fun scheduleWorker(jobId: String) {
        val constraints = Constraints.Builder()
            .setRequiredNetworkType(NetworkType.CONNECTED)
            .build()
        val request = OneTimeWorkRequestBuilder<BulkUploadWorker>()
            .setConstraints(constraints)
            .setInputData(workDataOf(BulkUploadWorker.KEY_JOB_ID to jobId))
            .build()
        workManager.enqueueUniqueWork("upload_$jobId", ExistingWorkPolicy.REPLACE, request)
    }
}
