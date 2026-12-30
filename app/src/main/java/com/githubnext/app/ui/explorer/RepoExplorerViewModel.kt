package com.githubnext.app.ui.explorer

import android.net.Uri
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.githubnext.app.data.repository.GitHubRepository
import com.githubnext.app.domain.model.RepoTreeNode
import com.githubnext.app.worker.UploadQueueManager
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class RepoExplorerUiState(
    val owner: String = "",
    val repo: String = "",
    val branch: String = "main",
    val currentPath: String = "",
    val allNodes: List<RepoTreeNode> = emptyList(),
    val visibleNodes: List<RepoTreeNode> = emptyList(),
    val selectedPaths: Set<String> = emptySet(),
    val isLoading: Boolean = false,
    val statusMessage: String? = null,
    val error: String? = null,
)

@HiltViewModel
class RepoExplorerViewModel @Inject constructor(
    private val repository: GitHubRepository,
    private val uploadQueueManager: UploadQueueManager,
) : ViewModel() {

    private val _uiState = MutableStateFlow(RepoExplorerUiState())
    val uiState: StateFlow<RepoExplorerUiState> = _uiState.asStateFlow()

    fun load(owner: String, repo: String, branch: String) {
        _uiState.update {
            it.copy(owner = owner, repo = repo, branch = branch, isLoading = true, error = null, selectedPaths = emptySet())
        }
        viewModelScope.launch {
            repository.fetchRepoTree(owner, repo, branch).fold(
                onSuccess = { nodes ->
                    val currentPath = _uiState.value.currentPath
                    _uiState.update {
                        it.copy(
                            isLoading = false,
                            allNodes = nodes,
                            visibleNodes = filterForDirectory(nodes, currentPath),
                        )
                    }
                },
                onFailure = { e ->
                    _uiState.update { it.copy(isLoading = false, error = e.message ?: "Failed to load files") }
                },
            )
        }
    }

    fun navigateInto(path: String) {
        _uiState.update {
            it.copy(
                currentPath = path,
                visibleNodes = filterForDirectory(it.allNodes, path),
                selectedPaths = emptySet(),
            )
        }
    }

    fun navigateUp(): Boolean {
        val cur = _uiState.value.currentPath
        if (cur.isEmpty()) return false
        val parent = cur.substringBeforeLast('/', "")
        navigateInto(parent)
        return true
    }

    fun toggleSelection(path: String) {
        _uiState.update { state ->
            val next = if (path in state.selectedPaths) state.selectedPaths - path else state.selectedPaths + path
            state.copy(selectedPaths = next)
        }
    }

    fun clearSelection() {
        _uiState.update { it.copy(selectedPaths = emptySet()) }
    }

    fun deleteSelected(commitMessage: String) {
        val state = _uiState.value
        if (state.selectedPaths.isEmpty()) return
        viewModelScope.launch {
            _uiState.update { it.copy(isLoading = true, error = null) }
            repository.deletePathsAtomically(
                owner = state.owner,
                repo = state.repo,
                branch = state.branch,
                paths = state.selectedPaths,
                commitMessage = commitMessage.ifBlank { "chore: delete ${state.selectedPaths.size} item(s)" },
            ).fold(
                onSuccess = { sha ->
                    _uiState.update { it.copy(statusMessage = "Deleted in commit ${sha.take(7)}", selectedPaths = emptySet()) }
                    load(state.owner, state.repo, state.branch)
                },
                onFailure = { e ->
                    _uiState.update { it.copy(isLoading = false, error = e.message ?: "Bulk delete failed") }
                },
            )
        }
    }

    fun uploadFiles(uris: List<Uri>, commitMessage: String) {
        val state = _uiState.value
        viewModelScope.launch {
            uploadQueueManager.enqueueFilesUpload(
                owner = state.owner,
                repo = state.repo,
                branch = state.branch,
                targetFolder = state.currentPath,
                uris = uris,
                commitMessage = commitMessage,
            ).fold(
                onSuccess = { _uiState.update { it.copy(statusMessage = "Queued ${uris.size} file(s) for atomic commit.") } },
                onFailure = { e -> _uiState.update { it.copy(error = e.message ?: "Failed to queue upload") } },
            )
        }
    }

    fun createNewFile(fileName: String, initialContent: String, commitMessage: String) {
        val state = _uiState.value
        val cleanName = fileName.trim().trimStart('/')
        if (cleanName.isBlank()) return
        val fullPath = if (state.currentPath.isEmpty()) cleanName else "${state.currentPath}/$cleanName"
        viewModelScope.launch {
            _uiState.update { it.copy(isLoading = true, error = null) }
            repository.commitSingleFileEdit(
                owner = state.owner,
                repo = state.repo,
                branch = state.branch,
                path = fullPath,
                content = initialContent,
                existingSha = null,
                commitMessage = commitMessage.ifBlank { "feat: create $cleanName" },
            ).fold(
                onSuccess = {
                    _uiState.update { it.copy(statusMessage = "Created $fullPath") }
                    load(state.owner, state.repo, state.branch)
                },
                onFailure = { e ->
                    _uiState.update { it.copy(isLoading = false, error = e.message ?: "Could not create file") }
                },
            )
        }
    }

    fun downloadZipBackup(destinationUri: Uri) {
        val state = _uiState.value
        viewModelScope.launch {
            _uiState.update { it.copy(statusMessage = "Downloading repository ZIP...") }
            repository.downloadRepoZipToUri(state.owner, state.repo, state.branch, destinationUri).fold(
                onSuccess = { bytes ->
                    _uiState.update { it.copy(statusMessage = "Saved backup (${bytes / 1024} KB)") }
                },
                onFailure = { e ->
                    _uiState.update { it.copy(error = e.message ?: "ZIP download failed") }
                },
            )
        }
    }

    fun clearMessage() {
        _uiState.update { it.copy(statusMessage = null, error = null) }
    }

    private fun filterForDirectory(all: List<RepoTreeNode>, dirPath: String): List<RepoTreeNode> {
        val prefix = if (dirPath.isEmpty()) "" else "$dirPath/"
        val directChildren = all.filter { node ->
            if (!node.path.startsWith(prefix)) return@filter false
            val remainder = node.path.removePrefix(prefix)
            remainder.isNotEmpty() && !remainder.contains('/')
        }
        return directChildren.sortedWith(compareByDescending<RepoTreeNode> { it.isDirectory }.thenBy { it.name.lowercase() })
    }
}
