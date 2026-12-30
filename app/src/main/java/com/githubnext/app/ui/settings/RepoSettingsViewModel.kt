package com.githubnext.app.ui.settings

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.githubnext.app.data.repository.GitHubRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class RepoSettingsUiState(
    val isWorking: Boolean = false,
    val statusMessage: String? = null,
    val error: String? = null,
    val deleted: Boolean = false,
)

@HiltViewModel
class RepoSettingsViewModel @Inject constructor(
    private val repository: GitHubRepository,
) : ViewModel() {

    private val _uiState = MutableStateFlow(RepoSettingsUiState())
    val uiState: StateFlow<RepoSettingsUiState> = _uiState.asStateFlow()

    fun updateMetadata(owner: String, repo: String, description: String, homepage: String) {
        viewModelScope.launch {
            _uiState.update { it.copy(isWorking = true, error = null, statusMessage = null) }
            repository.updateRepository(
                owner = owner,
                repo = repo,
                description = description.trim(),
                homepage = homepage.trim(),
                isPrivate = null,
                archived = null,
            ).fold(
                onSuccess = { _uiState.update { it.copy(isWorking = false, statusMessage = "Repository updated.") } },
                onFailure = { e -> _uiState.update { it.copy(isWorking = false, error = e.message ?: "Update failed") } },
            )
        }
    }

    fun setVisibility(owner: String, repo: String, isPrivate: Boolean) {
        viewModelScope.launch {
            _uiState.update { it.copy(isWorking = true, error = null) }
            repository.updateRepository(owner, repo, null, null, isPrivate = isPrivate, archived = null).fold(
                onSuccess = {
                    val label = if (isPrivate) "Private" else "Public"
                    _uiState.update { it.copy(isWorking = false, statusMessage = "Visibility set to $label.") }
                },
                onFailure = { e -> _uiState.update { it.copy(isWorking = false, error = e.message ?: "Visibility update failed") } },
            )
        }
    }

    fun setArchived(owner: String, repo: String, archived: Boolean) {
        viewModelScope.launch {
            _uiState.update { it.copy(isWorking = true, error = null) }
            repository.updateRepository(owner, repo, null, null, isPrivate = null, archived = archived).fold(
                onSuccess = {
                    _uiState.update {
                        it.copy(isWorking = false, statusMessage = if (archived) "Repository archived." else "Repository unarchived.")
                    }
                },
                onFailure = { e -> _uiState.update { it.copy(isWorking = false, error = e.message ?: "Archive update failed") } },
            )
        }
    }

    fun deleteRepository(owner: String, repo: String) {
        viewModelScope.launch {
            _uiState.update { it.copy(isWorking = true, error = null) }
            repository.deleteRepository(owner, repo).fold(
                onSuccess = { _uiState.update { it.copy(isWorking = false, deleted = true) } },
                onFailure = { e -> _uiState.update { it.copy(isWorking = false, error = e.message ?: "Delete failed") } },
            )
        }
    }
}
