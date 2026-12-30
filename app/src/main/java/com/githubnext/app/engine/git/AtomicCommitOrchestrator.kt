package com.githubnext.app.engine.git

import android.content.Context
import android.util.Base64
import com.githubnext.app.data.local.UploadJobDao
import com.githubnext.app.data.remote.CreateGitCommitRequestDto
import com.githubnext.app.data.remote.CreateGitTreeRequestDto
import com.githubnext.app.data.remote.GitHubRestApi
import com.githubnext.app.data.remote.PutContentRequestDto
import com.githubnext.app.data.remote.TreeBlobEntryDto
import com.githubnext.app.data.remote.UpdateGitRefRequestDto
import com.githubnext.app.domain.model.CollisionStrategy
import com.githubnext.app.domain.model.UploadPhase
import com.githubnext.app.engine.zip.SafeZipExtractor
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.async
import kotlinx.coroutines.awaitAll
import kotlinx.coroutines.coroutineScope
import kotlinx.coroutines.delay
import kotlinx.coroutines.sync.Semaphore
import kotlinx.coroutines.sync.withPermit
import kotlinx.coroutines.withContext
import java.io.File
import java.util.concurrent.atomic.AtomicInteger
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class AtomicCommitOrchestrator @Inject constructor(
    @ApplicationContext private val context: Context,
    private val restApi: GitHubRestApi,
    private val uploadJobDao: UploadJobDao,
) {
    companion object {
        private const val TREE_BATCH_SIZE = 500
        private const val MAX_BLOB_CONCURRENCY = 2
        private const val MAX_BLOB_RETRIES = 4
    }

    suspend fun executeJob(
        jobId: String,
        onProgress: suspend (phase: UploadPhase, completed: Int, total: Int, message: String) -> Unit,
    ): Result<String> = withContext(Dispatchers.IO) {
        runCatching {
            val job = uploadJobDao.getJob(jobId) ?: error("Upload job $jobId not found.")
            val strategy = runCatching { CollisionStrategy.valueOf(job.collisionStrategy) }
                .getOrDefault(CollisionStrategy.OVERWRITE)

            val checkpoints = uploadJobDao.getCheckpoints(jobId)
            if (checkpoints.isEmpty()) error("No staged files found for upload job.")

            // Phase 2: Resolve Branch HEAD (with Empty-Repo 409 Auto-Bootstrap)
            onProgress(UploadPhase.DEDUPLICATING, 0, checkpoints.size, "Inspecting branch ${job.branch}...")
            val (baseCommitSha, baseTreeSha, bootstrappedGitkeep) = resolveOrBootstrapBranchHead(
                owner = job.owner,
                repo = job.repo,
                branch = job.branch,
            )
            uploadJobDao.updateBaseRefs(jobId, baseCommitSha, baseTreeSha)

            // Phase 3: Remote Tree Fetch & Local Git SHA-1 Deduplication
            val remoteTree = restApi.getGitTree(job.owner, job.repo, baseTreeSha, recursive = 1)
            val remoteBlobsByPath = remoteTree.tree
                .filter { it.type == "blob" && !it.sha.isNullOrBlank() }
                .associate { it.path to it.sha!! }

            var skippedCount = 0
            val stagedPaths = HashSet<String>(checkpoints.size)

            for (cp in checkpoints) {
                stagedPaths.add(cp.repoPath)
                if (cp.status == "UPLOADED" && !cp.uploadedBlobSha.isNullOrBlank()) {
                    continue
                }
                if (strategy == CollisionStrategy.SKIP_EXISTING && remoteBlobsByPath.containsKey(cp.repoPath)) {
                    uploadJobDao.updateCheckpointShaAndStatus(cp.id, remoteBlobsByPath[cp.repoPath]!!, "SKIPPED_UNCHANGED")
                    skippedCount++
                    continue
                }
                val file = File(cp.localFilePath)
                if (!file.exists()) error("Staged file missing: ${cp.repoPath}")
                val localSha1 = cp.localGitSha1 ?: SafeZipExtractor.computeGitBlobSha1(file)
                if (remoteBlobsByPath[cp.repoPath] == localSha1) {
                    uploadJobDao.updateCheckpointShaAndStatus(cp.id, localSha1, "SKIPPED_UNCHANGED")
                    skippedCount++
                } else {
                    uploadJobDao.updateCheckpointShaAndStatus(cp.id, localSha1, "PENDING")
                }
            }

            // Phase 4: Paced Streaming Blob Uploads (Concurrency = 2, Token Bucket)
            val refreshed = uploadJobDao.getCheckpoints(jobId)
            val toUpload = refreshed.filter { it.status == "PENDING" || it.status == "FAILED" }
            val alreadyUploaded = refreshed.count { it.status == "UPLOADED" }
            val uploadedCounter = AtomicInteger(alreadyUploaded)
            val totalFiles = refreshed.size

            uploadJobDao.updateProgress(jobId, UploadPhase.UPLOADING.name, totalFiles, alreadyUploaded, skippedCount)
            onProgress(
                UploadPhase.UPLOADING,
                alreadyUploaded + skippedCount,
                totalFiles,
                "Uploading ${toUpload.size} modified/new files (${skippedCount} unchanged skipped)..."
            )

            val pacer = TokenBucketPacer(initialRequestsPerMinute = 65)
            val semaphore = Semaphore(MAX_BLOB_CONCURRENCY)

            coroutineScope {
                toUpload.map { cp ->
                    async {
                        semaphore.withPermit {
                            val blobSha = uploadBlobWithRetry(
                                owner = job.owner,
                                repo = job.repo,
                                file = File(cp.localFilePath),
                                pacer = pacer,
                            )
                            uploadJobDao.markCheckpointUploaded(cp.id, blobSha)
                            val done = uploadedCounter.incrementAndGet()
                            uploadJobDao.updateProgress(jobId, UploadPhase.UPLOADING.name, totalFiles, done, skippedCount)
                            onProgress(
                                UploadPhase.UPLOADING,
                                done + skippedCount,
                                totalFiles,
                                "Uploaded $done / ${toUpload.size + alreadyUploaded} blobs"
                            )
                        }
                    }
                }.awaitAll()
            }

            // Phase 5, 6, 7: Atomic Tree Assembly, Single Commit, Fast-Forward Ref (with 422 Replay)
            onProgress(UploadPhase.COMMITTING, totalFiles, totalFiles, "Creating atomic commit...")
            uploadJobDao.updateProgress(jobId, UploadPhase.COMMITTING.name, totalFiles, uploadedCounter.get(), skippedCount)

            val finalCheckpoints = uploadJobDao.getCheckpoints(jobId)
            val treeEntries = mutableListOf<TreeBlobEntryDto>()

            for (cp in finalCheckpoints) {
                if (cp.status == "UPLOADED" && !cp.uploadedBlobSha.isNullOrBlank()) {
                    treeEntries.add(
                        TreeBlobEntryDto(
                            path = cp.repoPath,
                            mode = cp.fileMode,
                            type = "blob",
                            sha = cp.uploadedBlobSha,
                        )
                    )
                }
            }

            if (bootstrappedGitkeep && !stagedPaths.contains(".gitkeep")) {
                treeEntries.add(TreeBlobEntryDto(path = ".gitkeep", mode = "100644", type = "blob", sha = null))
            }

            if (strategy == CollisionStrategy.MIRROR_SYNC) {
                val prefix = job.targetSubfolder.trim('/').takeIf { it.isNotEmpty() }?.let { "$it/" } ?: ""
                for (remotePath in remoteBlobsByPath.keys) {
                    if (remotePath.startsWith(prefix) && !stagedPaths.contains(remotePath)) {
                        treeEntries.add(TreeBlobEntryDto(path = remotePath, mode = "100644", type = "blob", sha = null))
                    }
                }
            }

            if (treeEntries.isEmpty()) {
                uploadJobDao.markCompleted(jobId, baseCommitSha)
                cleanupStagingDir(jobId)
                onProgress(UploadPhase.COMPLETED, totalFiles, totalFiles, "All files already up to date.")
                return@runCatching baseCommitSha
            }

            val commitSha = commitAndFastForwardWithReplay(
                owner = job.owner,
                repo = job.repo,
                branch = job.branch,
                initialBaseCommitSha = baseCommitSha,
                initialBaseTreeSha = baseTreeSha,
                entries = treeEntries,
                commitMessage = job.commitMessage,
            )

            uploadJobDao.markCompleted(jobId, commitSha)
            cleanupStagingDir(jobId)
            onProgress(UploadPhase.COMPLETED, totalFiles, totalFiles, "Committed ${commitSha.take(7)}")
            commitSha
        }.onFailure { err ->
            val cur = uploadJobDao.getJob(jobId)
            uploadJobDao.updateProgress(
                jobId = jobId,
                phase = UploadPhase.FAILED.name,
                total = cur?.totalFiles ?: 0,
                uploaded = cur?.uploadedFiles ?: 0,
                skipped = cur?.skippedFiles ?: 0,
                error = err.message ?: "Upload failed",
            )
        }
    }

    private suspend fun resolveOrBootstrapBranchHead(
        owner: String,
        repo: String,
        branch: String,
    ): Triple<String, String, Boolean> {
        val refResp = restApi.getBranchRef(owner, repo, branch)
        if (refResp.isSuccessful && refResp.body() != null) {
            val headSha = refResp.body()!!.obj.sha
            val commit = restApi.getGitCommit(owner, repo, headSha)
            return Triple(headSha, commit.tree.sha, false)
        }
        if (refResp.code() == 409 || refResp.code() == 404) {
            // Empty repository bootstrap via Contents API
            restApi.putFileContent(
                owner = owner,
                repo = repo,
                path = ".gitkeep",
                body = PutContentRequestDto(
                    message = "chore: initialize repository",
                    content = Base64.encodeToString(ByteArray(0), Base64.NO_WRAP),
                    branch = branch,
                ),
            )
            // Poll with exponential backoff until Git Data replica catches up
            val delays = listOf(500L, 1000L, 2000L, 4000L)
            for (waitMs in delays) {
                delay(waitMs)
                val poll = restApi.getBranchRef(owner, repo, branch)
                if (poll.isSuccessful && poll.body() != null) {
                    val headSha = poll.body()!!.obj.sha
                    val commit = restApi.getGitCommit(owner, repo, headSha)
                    return Triple(headSha, commit.tree.sha, true)
                }
            }
            error("Repository bootstrapped, but Git Data API did not reflect branch '$branch' in time.")
        }
        error("Failed to fetch branch '$branch': HTTP ${refResp.code()}")
    }

    private suspend fun uploadBlobWithRetry(
        owner: String,
        repo: String,
        file: File,
        pacer: TokenBucketPacer,
    ): String {
        var lastErr: Throwable? = null
        repeat(MAX_BLOB_RETRIES) { attempt ->
            pacer.acquirePermit()
            try {
                val body = StreamingBase64BlobRequestBody(file)
                val resp = restApi.createGitBlobStreaming(owner, repo, body)
                if (resp.isSuccessful && resp.body() != null) {
                    return resp.body()!!.sha
                }
                if (resp.code() == 403 || resp.code() == 429) {
                    val retryAfter = resp.headers()["Retry-After"]?.toLongOrNull()
                    pacer.onSecondaryRateLimit(retryAfter)
                } else if (resp.code() in 500..599) {
                    delay(1500L * (attempt + 1))
                } else {
                    error("Blob upload rejected (${resp.code()}): ${resp.errorBody()?.string().orEmpty()}")
                }
            } catch (e: Exception) {
                lastErr = e
                delay(1000L * (attempt + 1))
            }
        }
        throw lastErr ?: IllegalStateException("Failed to upload blob for ${file.name} after $MAX_BLOB_RETRIES attempts.")
    }

    private suspend fun commitAndFastForwardWithReplay(
        owner: String,
        repo: String,
        branch: String,
        initialBaseCommitSha: String,
        initialBaseTreeSha: String,
        entries: List<TreeBlobEntryDto>,
        commitMessage: String,
    ): String {
        var baseCommit = initialBaseCommitSha
        var baseTree = initialBaseTreeSha

        repeat(2) { attempt ->
            // Chain POST /git/trees in chunks of 500 to avoid ~30s API timeout
            var currentTreeSha = baseTree
            for (chunk in entries.chunked(TREE_BATCH_SIZE)) {
                val created = restApi.createGitTree(
                    owner = owner,
                    repo = repo,
                    body = CreateGitTreeRequestDto(
                        baseTree = currentTreeSha,
                        tree = chunk,
                    ),
                )
                currentTreeSha = created.sha
            }

            val commit = restApi.createGitCommit(
                owner = owner,
                repo = repo,
                body = CreateGitCommitRequestDto(
                    message = commitMessage,
                    tree = currentTreeSha,
                    parents = listOf(baseCommit),
                ),
            )

            val patchResp = restApi.updateBranchRef(
                owner = owner,
                repo = repo,
                branch = branch,
                body = UpdateGitRefRequestDto(sha = commit.sha, force = false),
            )

            if (patchResp.isSuccessful) {
                return commit.sha
            }

            if (patchResp.code() == 422 && attempt == 0) {
                // Non-fast-forward conflict: replay Phases 5-7 against latest HEAD reusing all uploaded blobs
                val latestRef = restApi.getBranchRef(owner, repo, branch)
                if (latestRef.isSuccessful && latestRef.body() != null) {
                    baseCommit = latestRef.body()!!.obj.sha
                    baseTree = restApi.getGitCommit(owner, repo, baseCommit).tree.sha
                } else {
                    error("Branch moved during upload and could not re-read HEAD (HTTP ${latestRef.code()}).")
                }
            } else {
                error("Failed to update branch '$branch' (HTTP ${patchResp.code()}): ${patchResp.errorBody()?.string().orEmpty()}")
            }
        }
        error("Could not fast-forward branch '$branch' after conflict replay.")
    }

    private fun cleanupStagingDir(jobId: String) {
        runCatching {
            File(context.cacheDir, "zip_jobs/$jobId").deleteRecursively()
        }
    }
}
