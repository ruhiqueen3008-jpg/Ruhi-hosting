package com.githubnext.app.data.remote

import kotlinx.serialization.EncodeDefault
import kotlinx.serialization.ExperimentalSerializationApi
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

@Serializable
data class DeviceCodeResponseDto(
    @SerialName("device_code") val deviceCode: String,
    @SerialName("user_code") val userCode: String,
    @SerialName("verification_uri") val verificationUri: String,
    @SerialName("expires_in") val expiresIn: Int,
    @SerialName("interval") val interval: Int = 5,
)

@Serializable
data class AccessTokenResponseDto(
    @SerialName("access_token") val accessToken: String? = null,
    @SerialName("token_type") val tokenType: String? = null,
    @SerialName("scope") val scope: String? = null,
    @SerialName("error") val error: String? = null,
    @SerialName("error_description") val errorDescription: String? = null,
    @SerialName("interval") val interval: Int? = null,
)

@Serializable
data class UserDto(
    val id: Long = 0L,
    val login: String,
    val name: String? = null,
    @SerialName("avatar_url") val avatarUrl: String = "",
)

@Serializable
data class RepoOwnerDto(
    val login: String,
    @SerialName("avatar_url") val avatarUrl: String = "",
)

@Serializable
data class RepoDto(
    val id: Long,
    val name: String,
    @SerialName("full_name") val fullName: String,
    val owner: RepoOwnerDto,
    val description: String? = null,
    @SerialName("private") val isPrivate: Boolean = false,
    val fork: Boolean = false,
    val archived: Boolean = false,
    @SerialName("default_branch") val defaultBranch: String = "main",
    val language: String? = null,
    @SerialName("stargazers_count") val stargazersCount: Int = 0,
    @SerialName("forks_count") val forksCount: Int = 0,
    val size: Long = 0L,
    @SerialName("updated_at") val updatedAt: String = "",
    @SerialName("html_url") val htmlUrl: String = "",
    @SerialName("clone_url") val cloneUrl: String = "",
    val homepage: String? = null,
)

@Serializable
data class CreateRepoRequestDto(
    val name: String,
    val description: String? = null,
    @SerialName("private") val isPrivate: Boolean = false,
    @SerialName("auto_init") val autoInit: Boolean = true,
    @SerialName("gitignore_template") val gitignoreTemplate: String? = null,
    @SerialName("license_template") val licenseTemplate: String? = null,
)

@Serializable
data class UpdateRepoRequestDto(
    val name: String? = null,
    val description: String? = null,
    val homepage: String? = null,
    @SerialName("private") val isPrivate: Boolean? = null,
    val archived: Boolean? = null,
    @SerialName("default_branch") val defaultBranch: String? = null,
)

@Serializable
data class ContentItemDto(
    val name: String,
    val path: String,
    val sha: String,
    val size: Long = 0L,
    val type: String,
    val content: String? = null,
    val encoding: String? = null,
)

@Serializable
data class PutContentRequestDto(
    val message: String,
    val content: String,
    val branch: String? = null,
    val sha: String? = null,
)

@Serializable
data class PutContentResponseDto(
    val content: ContentItemDto? = null,
    val commit: SimpleCommitRefDto? = null,
)

@Serializable
data class SimpleCommitRefDto(
    val sha: String = "",
)

@Serializable
data class GitRefDto(
    val ref: String,
    @SerialName("object") val obj: GitObjectRefDto,
)

@Serializable
data class GitObjectRefDto(
    val sha: String,
    val type: String = "commit",
)

@Serializable
data class CreateGitRefRequestDto(
    val ref: String,
    val sha: String,
)

@Serializable
data class UpdateGitRefRequestDto(
    val sha: String,
    val force: Boolean = false,
)

@Serializable
data class GitCommitDto(
    val sha: String,
    val tree: GitObjectRefDto,
    val message: String = "",
)

@Serializable
data class CreateGitCommitRequestDto(
    val message: String,
    val tree: String,
    val parents: List<String>,
)

@Serializable
data class GitTreeResponseDto(
    val sha: String,
    val truncated: Boolean = false,
    val tree: List<GitTreeEntryResponseDto> = emptyList(),
)

@Serializable
data class GitTreeEntryResponseDto(
    val path: String,
    val mode: String = "100644",
    val type: String = "blob",
    val sha: String? = null,
    val size: Long? = null,
)

@Serializable
data class CreateGitBlobResponseDto(
    val sha: String,
    val url: String = "",
)

@OptIn(ExperimentalSerializationApi::class)
@Serializable
data class TreeBlobEntryDto(
    val path: String,
    val mode: String = "100644",
    val type: String = "blob",
    @EncodeDefault val sha: String?,
)

@Serializable
data class CreateGitTreeRequestDto(
    @SerialName("base_tree") val baseTree: String? = null,
    val tree: List<TreeBlobEntryDto>,
)

@Serializable
data class BranchDto(
    val name: String,
    val commit: SimpleCommitRefDto,
    val protected: Boolean = false,
)

@Serializable
data class RepoCommitListItemDto(
    val sha: String,
    val commit: CommitDetailDto,
    val author: RepoOwnerDto? = null,
)

@Serializable
data class CommitDetailDto(
    val message: String,
    val author: CommitAuthorDto? = null,
    val verification: CommitVerificationDto? = null,
)

@Serializable
data class CommitAuthorDto(
    val name: String = "",
    val email: String = "",
    val date: String = "",
)

@Serializable
data class CommitVerificationDto(
    val verified: Boolean = false,
)
