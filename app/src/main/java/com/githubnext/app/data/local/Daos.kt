package com.githubnext.app.data.local

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import kotlinx.coroutines.flow.Flow

@Dao
interface RepoDao {
    @Query("SELECT * FROM cached_repos WHERE accountLogin = :accountLogin ORDER BY updatedAt DESC")
    fun observeRepos(accountLogin: String): Flow<List<CachedRepoEntity>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsertAll(repos: List<CachedRepoEntity>)

    @Query("DELETE FROM cached_repos WHERE accountLogin = :accountLogin")
    suspend fun deleteForAccount(accountLogin: String)

    @Query("DELETE FROM cached_repos WHERE fullName = :fullName")
    suspend fun deleteByFullName(fullName: String)
}

@Dao
interface UploadJobDao {
    @Query("SELECT * FROM upload_jobs ORDER BY createdAtEpochMs DESC")
    fun observeAllJobs(): Flow<List<UploadJobEntity>>

    @Query("SELECT * FROM upload_jobs WHERE jobId = :jobId LIMIT 1")
    suspend fun getJob(jobId: String): UploadJobEntity?

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsertJob(job: UploadJobEntity)

    @Query(
        "UPDATE upload_jobs SET phase = :phase, totalFiles = :total, uploadedFiles = :uploaded, " +
            "skippedFiles = :skipped, errorMessage = :error, updatedAtEpochMs = :now WHERE jobId = :jobId"
    )
    suspend fun updateProgress(
        jobId: String,
        phase: String,
        total: Int,
        uploaded: Int,
        skipped: Int,
        error: String? = null,
        now: Long = System.currentTimeMillis(),
    )

    @Query(
        "UPDATE upload_jobs SET baseCommitSha = :commitSha, baseTreeSha = :treeSha, updatedAtEpochMs = :now WHERE jobId = :jobId"
    )
    suspend fun updateBaseRefs(
        jobId: String,
        commitSha: String,
        treeSha: String,
        now: Long = System.currentTimeMillis(),
    )

    @Query(
        "UPDATE upload_jobs SET phase = 'COMPLETED', resultCommitSha = :commitSha, errorMessage = NULL, updatedAtEpochMs = :now WHERE jobId = :jobId"
    )
    suspend fun markCompleted(
        jobId: String,
        commitSha: String,
        now: Long = System.currentTimeMillis(),
    )

    @Query("DELETE FROM upload_jobs WHERE phase IN ('COMPLETED', 'CANCELLED')")
    suspend fun clearFinished()

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertCheckpoints(items: List<UploadFileCheckpointEntity>)

    @Query("SELECT * FROM upload_file_checkpoints WHERE jobId = :jobId ORDER BY id ASC")
    suspend fun getCheckpoints(jobId: String): List<UploadFileCheckpointEntity>

    @Query(
        "UPDATE upload_file_checkpoints SET localGitSha1 = :sha1, status = :status WHERE id = :id"
    )
    suspend fun updateCheckpointShaAndStatus(id: Long, sha1: String, status: String)

    @Query(
        "UPDATE upload_file_checkpoints SET uploadedBlobSha = :blobSha, status = 'UPLOADED' WHERE id = :id"
    )
    suspend fun markCheckpointUploaded(id: Long, blobSha: String)

    @Query("UPDATE upload_file_checkpoints SET status = 'FAILED' WHERE id = :id")
    suspend fun markCheckpointFailed(id: Long)

    @Query("UPDATE upload_file_checkpoints SET status = 'PENDING' WHERE jobId = :jobId AND status = 'FAILED'")
    suspend fun resetFailedCheckpoints(jobId: String)
}

@Dao
interface LocalDraftDao {
    @Query("SELECT * FROM local_drafts WHERE owner = :owner AND repo = :repo AND branch = :branch AND path = :path LIMIT 1")
    suspend fun getDraft(owner: String, repo: String, branch: String, path: String): LocalDraftEntity?

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun saveDraft(draft: LocalDraftEntity)

    @Query("DELETE FROM local_drafts WHERE owner = :owner AND repo = :repo AND branch = :branch AND path = :path")
    suspend fun deleteDraft(owner: String, repo: String, branch: String, path: String)
}
