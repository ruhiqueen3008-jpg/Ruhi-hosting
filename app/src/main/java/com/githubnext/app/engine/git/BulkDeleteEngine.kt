package com.githubnext.app.engine.git

import com.githubnext.app.data.remote.CreateGitCommitRequestDto
import com.githubnext.app.data.remote.CreateGitTreeRequestDto
import com.githubnext.app.data.remote.GitHubRestApi
import com.githubnext.app.data.remote.TreeBlobEntryDto
import com.githubnext.app.data.remote.UpdateGitRefRequestDto
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class BulkDeleteEngine @Inject constructor(
    private val restApi: GitHubRestApi,
) {
    /**
     * Deletes any mix of files and nested folders in ONE atomic commit by setting sha = null
     * exclusively on leaf blobs (never on tree/directory nodes, avoiding HTTP 422 errors).
     */
    suspend fun deletePathsInSingleCommit(
        owner: String,
        repo: String,
        branch: String,
        selectedPaths: Set<String>,
        commitMessage: String,
    ): Result<String> = withContext(Dispatchers.IO) {
        runCatching {
            if (selectedPaths.isEmpty()) error("No files or folders selected.")

            val refResp = restApi.getBranchRef(owner, repo, branch)
            if (!refResp.isSuccessful || refResp.body() == null) {
                error("Unable to resolve branch '$branch' (HTTP ${refResp.code()}).")
            }
            val baseCommitSha = refResp.body()!!.obj.sha
            val baseTreeSha = restApi.getGitCommit(owner, repo, baseCommitSha).tree.sha
            val recursiveTree = restApi.getGitTree(owner, repo, baseTreeSha, recursive = 1)

            val normalizedSelected = selectedPaths.map { it.trim('/') }
            val leafBlobsToDelete = recursiveTree.tree.filter { entry ->
                entry.type == "blob" && normalizedSelected.any { sel ->
                    entry.path == sel || entry.path.startsWith("$sel/")
                }
            }

            if (leafBlobsToDelete.isEmpty()) {
                error("No matching files found on branch '$branch'.")
            }

            val deleteEntries = leafBlobsToDelete.map { entry ->
                TreeBlobEntryDto(
                    path = entry.path,
                    mode = entry.mode,
                    type = "blob",
                    sha = null,
                )
            }

            var currentTreeSha = baseTreeSha
            for (chunk in deleteEntries.chunked(500)) {
                currentTreeSha = restApi.createGitTree(
                    owner = owner,
                    repo = repo,
                    body = CreateGitTreeRequestDto(
                        baseTree = currentTreeSha,
                        tree = chunk,
                    ),
                ).sha
            }

            val commit = restApi.createGitCommit(
                owner = owner,
                repo = repo,
                body = CreateGitCommitRequestDto(
                    message = commitMessage,
                    tree = currentTreeSha,
                    parents = listOf(baseCommitSha),
                ),
            )

            val updateResp = restApi.updateBranchRef(
                owner = owner,
                repo = repo,
                branch = branch,
                body = UpdateGitRefRequestDto(sha = commit.sha, force = false),
            )
            if (!updateResp.isSuccessful) {
                error("Failed to update branch ref (HTTP ${updateResp.code()}).")
            }
            commit.sha
        }
    }
}
