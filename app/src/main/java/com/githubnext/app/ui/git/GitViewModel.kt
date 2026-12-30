package com.githubnext.app.ui.git

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.githubnext.app.data.repository.GitHubRepository
import com.githubnext.app.domain.model.BranchInfo
import com.githubnext.app.domain.model.CommitInfo
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class GitUiState(
    val branches: List<BranchInfo> = emptyList(),
    val commits: List<CommitInfo> = emptyList(),
    val isLoading: Boolean = false,
    val statusMessage: String? = null,
    val error: String? = null,
)

@HiltViewModel
class GitViewModel @Inject constructor(
    private val repository: GitHubRepository,
) : ViewModel() {

    private val _uiState = MutableStateFlow(GitUiState())
    val uiState: StateFlow<GitUiState> = _uiState.asStateFlow()

    fun loadBranches(owner: String, repo: String, defaultBranch: String) {
        viewModelScope.launch {
            _uiState.update { it.copy(isLoading = true, error = null) }
            repository.listBranches(owner, repo, defaultBranch).fold(
                onSuccess = { list -> _uiState.update { it.copy(isLoading = false, branches = list) } },
                onFailure = { e -> _uiState.update { it.copy(isLoading = false, error = e.message ?: "Failed to load branches") } },
            )
        }
    }

    fun createBranch(owner: String, repo: String, newName: String, fromSha: String, defaultBranch: String) {
        if (newName.isBlank()) return
        viewModelScope.launch {
            _uiState.update { it.copy(isLoading = true, error = null) }
            repository.createBranch(owner, repo, newName, fromSha).fold(
                onSuccess = {
                    _uiState.update { it.copy(statusMessage = "Created branch $newName") }
                    loadBranches(owner, repo, defaultBranch)
                },
                onFailure = { e -> _uiState.update { it.copy(isLoading = false, error = e.message ?: "Create branch failed") } },
            )
        }
    }

    fun deleteBranch(owner: String, repo: String, branchName: String, defaultBranch: String) {
        viewModelScope.launch {
            _uiState.update { it.copy(isLoading = true, error = null) }
            repository.deleteBranch(owner, repo, branchName).fold(
                onSuccess = {
                    _uiState.update { it.copy(statusMessage = "Deleted branch $branchName") }
                    loadBranches(owner, repo, defaultBranch)
                },
                onFailure = { e -> _uiState.update { it.copy(isLoading = false, error = e.message ?: "Delete branch failed") } },
            )
        }
    }

    fun loadCommits(owner: String, repo: String, branch: String) {
        viewModelScope.launch {
            _uiState.update { it.copy(isLoading = true, error = null) }
            repository.listCommits(owner, repo, branch).fold(
                onSuccess = { list -> _uiState.update { it.copy(isLoading = false, commits = list) } },
                onFailure = { e -> _uiState.update { it.copy(isLoading = false, error = e.message ?: "Failed to load commits") } },
            )
        }
    }
}
