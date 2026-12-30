package com.githubnext.app.data.repository

import android.content.Context
import android.net.Uri
import android.util.Base64
import com.githubnext.app.data.local.CachedRepoEntity
import com.githubnext.app.data.local.LocalDraftDao
import com.githubnext.app.data.local.LocalDraftEntity
import com.githubnext.app.data.local.RepoDao
import com.githubnext.app.data.remote.CreateGitRefRequestDto
import com.githubnext.app.data.remote.CreateRepoRequestDto
import com.githubnext.app.data.remote.GitHubAuthApi
import com.githubnext.app.data.remote.GitHubGraphQlClient
import com.githubnext.app.data.remote.GitHubRestApi
import com.githubnext.app.data.remote.PutContentRequestDto
import com.githubnext.app.data.remote.RepoDto
import com.githubnext.app.data.remote.UpdateRepoRequestDto
import com.githubnext.app.data.security.TokenVault
import com.githubnext.app.domain.model.AuthAccount
import com.githubnext.app.domain.model.BranchInfo
import com.githubnext.app.domain.model.CommitInfo
import com.githubnext.app.domain.model.DeviceCodeState
import com.githubnext.app.domain.model.FileContent
import com.githubnext.app.domain.model.RepoTreeNode
import com.githubnext.app.domain.model.Repository
import com.githubnext.app.engine.git.BulkDeleteEngine
import com.githubnext.app.engine.git.JGitImporter
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.withContext
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class GitHubRepository @Inject constructor(
    @ApplicationContext private val context: Context,
    private val authApi: GitHubAuthApi,
    private val restApi: GitHubRestApi,
    private val graphQlClient: GitHubGraphQlClient,
    private val tokenVault: TokenVault,
    private val repoDao: RepoDao,
    private val draftDao: LocalDraftDao,
    private val bulkDeleteEngine: BulkDeleteEngine,
    private val jGitImporter: JGitImporter,
) {
    // --- Authentication ---

    suspend fun startDeviceFlow(clientId: String): Result<DeviceCodeState> = withContext(Dispatchers.IO) {
        runCatching {
            val dto = authApi.requestDeviceCode(clientId = clientId)
            DeviceCodeState(
                deviceCode = dto.deviceCode,
                userCode = dto.userCode,
                verificationUri = dto.verificationUri,
                expiresInSeconds = dto.expiresIn,
                intervalSeconds = dto.interval,
            )
        }
    }

    suspend fun pollDeviceToken(clientId: String, deviceCode: String): Result<String?> = withContext(Dispatchers.IO) {
        runCatching {
            val resp = authApi.pollDeviceAccessToken(clientId = clientId, deviceCode = deviceCode)
            when {
                !resp.accessToken.isNullOrBlank() -> resp.accessToken
                resp.error == "authorization_pending" || resp.error == "slow_down" -> null
                else -> error(resp.errorDescription ?: resp.error ?: "Authorization failed")
            }
        }
    }

    suspend fun signInWithToken(
        token: String,
        apiBaseUrl: String = "https://api.github.com/",
        authMethod: String = "PAT",
    ): Result<AuthAccount> = withContext(Dispatchers.IO) {
        runCatching {
            val cleanToken = token.trim()
            if (cleanToken.isBlank()) error("Token cannot be empty.")
            val normalizedBase = apiBaseUrl.trim().ifBlank { "https://api.github.com/" }
                .let { if (it.endsWith("/")) it else "$it/" }

            // Temporarily store baseUrl if GHES so AuthHeaderInterceptor routes verifyToken correctly
            val user = restApi.verifyToken("Bearer $cleanToken")
            val account = AuthAccount(
                login = user.login,
                name = user.name.orEmpty(),
                avatarUrl = user.avatarUrl,
                token = cleanToken,
                apiBaseUrl = normalizedBase,
                authMethod = authMethod,
            )
            tokenVault.saveAccount(account)
            account
        }
    }

    // --- Repositories ---

    fun observeCachedRepos(accountLogin: String): Flow<List<Repository>> {
        return repoDao.observeRepos(accountLogin).map { list -> list.map { it.toDomain() } }
    }

    suspend fun refreshRepos(): Result<List<Repository>> = withContext(Dispatchers.IO) {
        runCatching {
            val account = tokenVault.getActiveAccountSync() ?: error("Not signed in.")
            val dtos = restApi.listUserRepos(perPage = 100, page = 1)
            val entities = dtos.map { it.toEntity(account.login) }
            repoDao.deleteForAccount(account.login)
            repoDao.upsertAll(entities)
            entities.map { it.toDomain() }
        }
    }

    suspend fun createRepository(
        name: String,
        description: String?,
        isPrivate: Boolean,
        autoInit: Boolean,
        gitignoreTemplate: String?,
        licenseTemplate: String?,
    ): Result<Repository> = withContext(Dispatchers.IO) {
        runCatching {
            val account = tokenVault.getActiveAccountSync() ?: error("Not signed in.")
            val dto = restApi.createRepo(
                CreateRepoRequestDto(
                    name = name.trim(),
                    description = description?.trim()?.takeIf { it.isNotEmpty() },
                    isPrivate = isPrivate,
                    autoInit = autoInit,
                    gitignoreTemplate = gitignoreTemplate?.takeIf { it.isNotBlank() },
                    licenseTemplate = licenseTemplate?.takeIf { it.isNotBlank() },
                )
            )
            val entity = dto.toEntity(account.login)
            repoDao.upsertAll(listOf(entity))
            entity.toDomain()
        }
    }

    suspend fun importRepositoryFromUrl(
        sourceUrl: String,
        sourceUsername: String?,
        sourcePassword: String?,
        newRepoName: String,
        description: String?,
        isPrivate: Boolean,
        onStatus: (String) -> Unit,
    ): Result<Repository> = withContext(Dispatchers.IO) {
        runCatching {
            val account = tokenVault.getActiveAccountSync() ?: error("Not signed in.")
            onStatus("Creating empty destination repository on GitHub...")
            val created = restApi.createRepo(
                CreateRepoRequestDto(
                    name = newRepoName.trim(),
                    description = description?.trim()?.takeIf { it.isNotEmpty() },
                    isPrivate = isPrivate,
                    autoInit = false,
                )
            )
            val pushResult = jGitImporter.cloneAndPush(
                sourceUrl = sourceUrl,
                sourceUsername = sourceUsername,
                sourcePassword = sourcePassword,
                targetCloneUrl = created.cloneUrl,
                githubUsername = account.login,
                githubToken = account.token,
                onStatus = onStatus,
            )
            pushResult.getOrThrow()
            val entity = created.toEntity(account.login)
            repoDao.upsertAll(listOf(entity))
            entity.toDomain()
        }
    }

    suspend fun updateRepository(
        owner: String,
        repo: String,
        description: String?,
        homepage: String?,
        isPrivate: Boolean?,
        archived: Boolean?,
    ): Result<Repository> = withContext(Dispatchers.IO) {
        runCatching {
            val account = tokenVault.getActiveAccountSync() ?: error("Not signed in.")
            val dto = restApi.updateRepo(
                owner = owner,
                repo = repo,
                body = UpdateRepoRequestDto(
                    description = description,
                    homepage = homepage,
                    isPrivate = isPrivate,
                    archived = archived,
                ),
            )
            val entity = dto.toEntity(account.login)
            repoDao.upsertAll(listOf(entity))
            entity.toDomain()
        }
    }

    suspend fun deleteRepository(owner: String, repo: String): Result<Unit> = withContext(Dispatchers.IO) {
        runCatching {
            val resp = restApi.deleteRepo(owner, repo)
            if (!resp.isSuccessful) {
                error("Delete failed (HTTP ${resp.code()}): Check token delete_repo / administration permissions.")
            }
            repoDao.deleteByFullName("$owner/$repo")
        }
    }

    // --- File Explorer & Recursive Tree ---

    suspend fun fetchRepoTree(owner: String, repo: String, branch: String): Result<List<RepoTreeNode>> =
        withContext(Dispatchers.IO) {
            runCatching {
                val refResp = restApi.getBranchRef(owner, repo, branch)
                if (refResp.code() == 409 || refResp.code() == 404) {
                    return@runCatching emptyList()
                }
                if (!refResp.isSuccessful || refResp.body() == null) {
                    error("Unable to load branch '$branch' (HTTP ${refResp.code()}).")
                }
                val headSha = refResp.body()!!.obj.sha
                val treeSha = restApi.getGitCommit(owner, repo, headSha).tree.sha
                val treeResp = restApi.getGitTree(owner, repo, treeSha, recursive = 1)
                treeResp.tree.map { item ->
                    RepoTreeNode(
                        path = item.path,
                        name = item.path.substringAfterLast('/'),
                        isDirectory = item.type == "tree",
                        sha = item.sha.orEmpty(),
                        size = item.size ?: 0L,
                        mode = item.mode,
                    )
                }
            }
        }

    suspend fun fetchFileContent(owner: String, repo: String, branch: String, path: String): Result<FileContent> =
        withContext(Dispatchers.IO) {
            runCatching {
                val dto = restApi.getFileContent(owner, repo, path, branch)
                val rawB64 = dto.content?.replace("\n", "")?.replace("\r", "").orEmpty()
                val bytes = if (rawB64.isNotEmpty()) Base64.decode(rawB64, Base64.DEFAULT) else ByteArray(0)
                val isBinary = bytes.take(4096).any { it == 0.toByte() }
                val text = if (isBinary) "" else String(bytes, Charsets.UTF_8)
                FileContent(
                    path = dto.path,
                    name = dto.name,
                    sha = dto.sha,
                    content = text,
                    size = dto.size,
                    isBinary = isBinary,
                )
            }
        }

    suspend fun commitSingleFileEdit(
        owner: String,
        repo: String,
        branch: String,
        path: String,
        content: String,
        existingSha: String?,
        commitMessage: String,
    ): Result<String> = withContext(Dispatchers.IO) {
        runCatching {
            // Try GraphQL createCommitOnBranch fast-path first for GitHub-signed Verified commits
            val refResp = restApi.getBranchRef(owner, repo, branch)
            if (refResp.isSuccessful && refResp.body() != null) {
                val headOid = refResp.body()!!.obj.sha
                val gql = graphQlClient.createSignedCommitOnBranch(
                    owner = owner,
                    repo = repo,
                    branch = branch,
                    expectedHeadOid = headOid,
                    commitMessage = commitMessage,
                    filePath = path,
                    utf8Content = content,
                )
                if (gql.isSuccess) {
                    draftDao.deleteDraft(owner, repo, branch, path)
                    return@runCatching gql.getOrThrow()
                }
            }

            // Fallback to Contents API (handles empty repos or GHES variations)
            val encoded = Base64.encodeToString(content.toByteArray(Charsets.UTF_8), Base64.NO_WRAP)
            val resp = restApi.putFileContent(
                owner = owner,
                repo = repo,
                path = path,
                body = PutContentRequestDto(
                    message = commitMessage,
                    content = encoded,
                    branch = branch,
                    sha = existingSha,
                ),
            )
            draftDao.deleteDraft(owner, repo, branch, path)
            resp.commit?.sha.orEmpty()
        }
    }

    suspend fun deletePathsAtomically(
        owner: String,
        repo: String,
        branch: String,
        paths: Set<String>,
        commitMessage: String,
    ): Result<String> = bulkDeleteEngine.deletePathsInSingleCommit(owner, repo, branch, paths, commitMessage)

    suspend fun downloadRepoZipToUri(owner: String, repo: String, ref: String, destinationUri: Uri): Result<Long> =
        withContext(Dispatchers.IO) {
            runCatching {
                val resp = restApi.downloadZipball(owner, repo, ref)
                if (!resp.isSuccessful || resp.body() == null) {
                    error("Failed to download repository ZIP (HTTP ${resp.code()}).")
                }
                var total = 0L
                resp.body()!!.byteStream().use { input ->
                    context.contentResolver.openOutputStream(destinationUri)?.use { output ->
                        val buf = ByteArray(64 * 1024)
                        while (true) {
                            val read = input.read(buf)
                            if (read <= 0) break
                            output.write(buf, 0, read)
                            total += read
                        }
                    } ?: error("Unable to open destination file for writing.")
                }
                total
            }
        }

    // --- Branches & Commits ---

    suspend fun listBranches(owner: String, repo: String, defaultBranch: String): Result<List<BranchInfo>> =
        withContext(Dispatchers.IO) {
            runCatching {
                restApi.listBranches(owner, repo).map {
                    BranchInfo(
                        name = it.name,
                        commitSha = it.commit.sha,
                        isProtected = it.protected,
                        isDefault = it.name == defaultBranch,
                    )
                }
            }
        }

    suspend fun createBranch(owner: String, repo: String, newBranchName: String, fromSha: String): Result<Unit> =
        withContext(Dispatchers.IO) {
            runCatching {
                restApi.createGitRef(
                    owner = owner,
                    repo = repo,
                    body = CreateGitRefRequestDto(ref = "refs/heads/${newBranchName.trim()}", sha = fromSha),
                )
            }
        }

    suspend fun deleteBranch(owner: String, repo: String, branchName: String): Result<Unit> =
        withContext(Dispatchers.IO) {
            runCatching {
                val resp = restApi.deleteBranchRef(owner, repo, branchName)
                if (!resp.isSuccessful) error("Delete branch failed (HTTP ${resp.code()}).")
            }
        }

    suspend fun listCommits(owner: String, repo: String, branch: String): Result<List<CommitInfo>> =
        withContext(Dispatchers.IO) {
            runCatching {
                restApi.listCommits(owner, repo, sha = branch).map { dto ->
                    CommitInfo(
                        sha = dto.sha,
                        shortSha = dto.sha.take(7),
                        message = dto.commit.message,
                        authorName = dto.commit.author?.name?.ifBlank { dto.author?.login } ?: "Unknown",
                        authorAvatarUrl = dto.author?.avatarUrl,
                        date = dto.commit.author?.date.orEmpty(),
                        isVerified = dto.commit.verification?.verified == true,
                    )
                }
            }
        }

    // --- Draft Auto-Save ---

    suspend fun getDraft(owner: String, repo: String, branch: String, path: String): LocalDraftEntity? =
        draftDao.getDraft(owner, repo, branch, path)

    suspend fun saveDraft(owner: String, repo: String, branch: String, path: String, content: String, baseSha: String) {
        draftDao.saveDraft(LocalDraftEntity(owner, repo, branch, path, content, baseSha))
    }

    suspend fun refreshGraphQlRateLimit() = graphQlClient.refreshGraphQlRateLimit()

    private fun RepoDto.toEntity(accountLogin: String) = CachedRepoEntity(
        id = id,
        accountLogin = accountLogin,
        name = name,
        fullName = fullName,
        ownerLogin = owner.login,
        ownerAvatarUrl = owner.avatarUrl,
        description = description.orEmpty(),
        isPrivate = isPrivate,
        isFork = fork,
        isArchived = archived,
        defaultBranch = defaultBranch,
        language = language,
        stargazersCount = stargazersCount,
        forksCount = forksCount,
        sizeKb = size,
        updatedAt = updatedAt,
        htmlUrl = htmlUrl,
        cloneUrl = cloneUrl,
        homepage = homepage.orEmpty(),
    )

    private fun CachedRepoEntity.toDomain() = Repository(
        id = id,
        name = name,
        fullName = fullName,
        ownerLogin = ownerLogin,
        ownerAvatarUrl = ownerAvatarUrl,
        description = description,
        isPrivate = isPrivate,
        isFork = isFork,
        isArchived = isArchived,
        defaultBranch = defaultBranch,
        language = language,
        stargazersCount = stargazersCount,
        forksCount = forksCount,
        sizeKb = sizeKb,
        updatedAt = updatedAt,
        htmlUrl = htmlUrl,
        cloneUrl = cloneUrl,
        homepage = homepage,
    )
}
