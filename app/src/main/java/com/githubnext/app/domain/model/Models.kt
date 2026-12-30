package com.githubnext.app.domain.model

import androidx.compose.runtime.Immutable
import kotlinx.serialization.Serializable

@Immutable
@Serializable
data class AuthAccount(
    val login: String,
    val name: String = "",
    val avatarUrl: String = "",
    val token: String,
    val apiBaseUrl: String = "https://api.github.com/",
    val authMethod: String = "PAT",
)

@Immutable
data class DeviceCodeState(
    val deviceCode: String,
    val userCode: String,
    val verificationUri: String,
    val expiresInSeconds: Int,
    val intervalSeconds: Int,
)

@Immutable
data class Repository(
    val id: Long,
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

@Immutable
data class RepoTreeNode(
    val path: String,
    val name: String,
    val isDirectory: Boolean,
    val sha: String,
    val size: Long,
    val mode: String,
)

@Immutable
data class FileContent(
    val path: String,
    val name: String,
    val sha: String,
    val content: String,
    val size: Long,
    val isBinary: Boolean = false,
)

@Immutable
data class BranchInfo(
    val name: String,
    val commitSha: String,
    val isProtected: Boolean,
    val isDefault: Boolean = false,
)

@Immutable
data class CommitInfo(
    val sha: String,
    val shortSha: String,
    val message: String,
    val authorName: String,
    val authorAvatarUrl: String?,
    val date: String,
    val isVerified: Boolean,
)

@Immutable
data class RateLimitState(
    val limit: Int = 5000,
    val remaining: Int = 5000,
    val resetEpochSeconds: Long = 0L,
    val graphQlRemaining: Int = 5000,
    val graphQlLimit: Int = 5000,
    val isSecondaryLimited: Boolean = false,
)

enum class UploadPhase {
    QUEUED,
    EXTRACTING,
    DEDUPLICATING,
    UPLOADING,
    COMMITTING,
    COMPLETED,
    FAILED,
    CANCELLED,
}

enum class CollisionStrategy {
    OVERWRITE,
    SKIP_EXISTING,
    MIRROR_SYNC,
}

enum class AppThemeMode {
    DARK,
    AMOLED,
    LIGHT,
    DYNAMIC,
}

@Immutable
data class UserPreferences(
    val themeMode: AppThemeMode = AppThemeMode.DARK,
    val proModeEnabled: Boolean = false,
    val biometricLockEnabled: Boolean = false,
)

@Immutable
data class ZipEntryPreview(
    val rawPath: String,
    val normalizedPath: String,
    val uncompressedSize: Long,
    val isDirectory: Boolean,
    val isExcludedByDefault: Boolean,
)

@Immutable
data class ZipArchivePreview(
    val fileName: String,
    val totalFiles: Int,
    val totalUncompressedBytes: Long,
    val isEncrypted: Boolean,
    val commonTopFolder: String?,
    val entries: List<ZipEntryPreview>,
)
