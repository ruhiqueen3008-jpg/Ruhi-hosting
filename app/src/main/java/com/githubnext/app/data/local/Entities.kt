package com.githubnext.app.data.local

import androidx.room.Entity
import androidx.room.ForeignKey
import androidx.room.Index
import androidx.room.PrimaryKey

@Entity(tableName = "cached_repos")
data class CachedRepoEntity(
    @PrimaryKey val id: Long,
    val accountLogin: String,
    val name: String,
    val fullName: String,
    val ownerLogin: String,
    val ownerAvatarUrl: String,
    val description: String,
    val isPrivate: Boolean,
    val isFork: Boolean,
    val isArchived: Boolean,
    val defaultBranch: String,
    val language: String?,
    val stargazersCount: Int,
    val forksCount: Int,
    val sizeKb: Long,
    val updatedAt: String,
    val htmlUrl: String,
    val cloneUrl: String,
    val homepage: String,
)

@Entity(tableName = "upload_jobs")
data class UploadJobEntity(
    @PrimaryKey val jobId: String,
    val owner: String,
    val repo: String,
    val branch: String,
    val targetSubfolder: String,
    val commitMessage: String,
    val collisionStrategy: String,
    val sourceLabel: String,
    val phase: String,
    val totalFiles: Int = 0,
    val uploadedFiles: Int = 0,
    val skippedFiles: Int = 0,
    val baseCommitSha: String? = null,
    val baseTreeSha: String? = null,
    val resultCommitSha: String? = null,
    val errorMessage: String? = null,
    val createdAtEpochMs: Long = System.currentTimeMillis(),
    val updatedAtEpochMs: Long = System.currentTimeMillis(),
)

@Entity(
    tableName = "upload_file_checkpoints",
    foreignKeys = [
        ForeignKey(
            entity = UploadJobEntity::class,
            parentColumns = ["jobId"],
            childColumns = ["jobId"],
            onDelete = ForeignKey.CASCADE,
        )
    ],
    indices = [Index("jobId")],
)
data class UploadFileCheckpointEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val jobId: String,
    val repoPath: String,
    val localFilePath: String,
    val fileMode: String = "100644",
    val sizeBytes: Long = 0L,
    val localGitSha1: String? = null,
    val uploadedBlobSha: String? = null,
    val status: String = "PENDING", // PENDING, SKIPPED_UNCHANGED, UPLOADED, FAILED
)

@Entity(
    tableName = "local_drafts",
    primaryKeys = ["owner", "repo", "branch", "path"],
)
data class LocalDraftEntity(
    val owner: String,
    val repo: String,
    val branch: String,
    val path: String,
    val content: String,
    val baseSha: String,
    val updatedAtEpochMs: Long = System.currentTimeMillis(),
)
