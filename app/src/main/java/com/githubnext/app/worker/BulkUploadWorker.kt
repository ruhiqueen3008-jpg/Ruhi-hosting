package com.githubnext.app.worker

import android.content.Context
import androidx.hilt.work.HiltWorker
import androidx.work.CoroutineWorker
import androidx.work.WorkerParameters
import com.githubnext.app.data.local.UploadJobDao
import com.githubnext.app.domain.model.UploadPhase
import com.githubnext.app.engine.git.AtomicCommitOrchestrator
import dagger.assisted.Assisted
import dagger.assisted.AssistedInject

@HiltWorker
class BulkUploadWorker @AssistedInject constructor(
    @Assisted appContext: Context,
    @Assisted params: WorkerParameters,
    private val orchestrator: AtomicCommitOrchestrator,
    private val uploadJobDao: UploadJobDao,
    private val notificationHelper: UploadNotificationHelper,
) : CoroutineWorker(appContext, params) {

    companion object {
        const val KEY_JOB_ID = "job_id"
    }

    override suspend fun doWork(): Result {
        val jobId = inputData.getString(KEY_JOB_ID) ?: return Result.failure()
        val job = uploadJobDao.getJob(jobId) ?: return Result.failure()
        val notificationId = jobId.hashCode()

        setForeground(
            notificationHelper.createForegroundInfo(
                notificationId = notificationId,
                title = "Uploading to ${job.owner}/${job.repo}",
                content = "Preparing atomic commit...",
                progress = 0,
                max = 100,
                indeterminate = true,
            )
        )

        val result = orchestrator.executeJob(jobId) { phase, completed, total, msg ->
            if (!isStopped) {
                setForeground(
                    notificationHelper.createForegroundInfo(
                        notificationId = notificationId,
                        title = "${job.owner}/${job.repo} (${phase.name.lowercase()})",
                        content = msg,
                        progress = completed,
                        max = total.coerceAtLeast(1),
                        indeterminate = phase == UploadPhase.EXTRACTING || phase == UploadPhase.COMMITTING,
                    )
                )
            }
        }

        return result.fold(
            onSuccess = { commitSha ->
                notificationHelper.notifyCompletion(
                    notificationId = notificationId + 1,
                    title = "Upload complete: ${job.owner}/${job.repo}",
                    content = "Committed ${commitSha.take(7)} to ${job.branch}",
                )
                Result.success()
            },
            onFailure = { err ->
                notificationHelper.notifyCompletion(
                    notificationId = notificationId + 1,
                    title = "Upload paused: ${job.owner}/${job.repo}",
                    content = err.message ?: "Tap Retry in Queue to resume from checkpoint.",
                )
                Result.failure()
            },
        )
    }
}
