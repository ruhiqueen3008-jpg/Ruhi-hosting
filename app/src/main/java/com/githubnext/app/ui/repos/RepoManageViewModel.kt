package com.githubnext.app.ui.repos

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.githubnext.app.data.repository.GitHubRepository
import com.githubnext.app.domain.model.Repository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class RepoManageUiState(
    val isWorking: Boolean = false,
    val statusMessage: String = "",
    val error: String? = null,
    val createdRepo: Repository? = null,
)

@HiltViewModel
class RepoManageViewModel @Inject constructor(
    private val repository: GitHubRepository,
) : ViewModel() {

    private val _uiState = MutableStateFlow(RepoManageUiState())
    val uiState: StateFlow<RepoManageUiState> = _uiState.asStateFlow()

    fun createRepo(
        name: String,
        description: String,
        isPrivate: Boolean,
        autoInit: Boolean,
        gitignore: String,
        license: String,
    ) {
        if (name.isBlank()) {
            _uiState.update { it.copy(error = "Repository name is required.") }
            return
        }
        viewModelScope.launch {
            _uiState.update { it.copy(isWorking = true, error = null, statusMessage = "Creating repository...") }
            repository.createRepository(
                name = name,
                description = description,
                isPrivate = isPrivate,
                autoInit = autoInit,
                gitignoreTemplate = gitignore,
                licenseTemplate = license,
            ).fold(
                onSuccess = { repo -> _uiState.update { it.copy(isWorking = false, createdRepo = repo) } },
                onFailure = { e -> _uiState.update { it.copy(isWorking = false, error = e.message ?: "Creation failed") } },
            )
        }
    }

    fun importRepo(
        sourceUrl: String,
        sourceUser: String,
        sourcePass: String,
        newRepoName: String,
        description: String,
        isPrivate: Boolean,
    ) {
        if (sourceUrl.isBlank() || newRepoName.isBlank()) {
            _uiState.update { it.copy(error = "Source Git URL and destination repo name are required.") }
            return
        }
        viewModelScope.launch {
            _uiState.update { it.copy(isWorking = true, error = null, statusMessage = "Starting JGit import...") }
            repository.importRepositoryFromUrl(
                sourceUrl = sourceUrl,
                sourceUsername = sourceUser.takeIf { it.isNotBlank() },
                sourcePassword = sourcePass.takeIf { it.isNotBlank() },
                newRepoName = newRepoName,
                description = description,
                isPrivate = isPrivate,
                onStatus = { msg -> _uiState.update { it.copy(statusMessage = msg) } },
            ).fold(
                onSuccess = { repo -> _uiState.update { it.copy(isWorking = false, createdRepo = repo) } },
                onFailure = { e -> _uiState.update { it.copy(isWorking = false, error = e.message ?: "Import failed") } },
            )
        }
    }
}
