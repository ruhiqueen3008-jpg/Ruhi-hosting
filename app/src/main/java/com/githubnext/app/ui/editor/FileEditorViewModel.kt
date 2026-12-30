package com.githubnext.app.ui.editor

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.githubnext.app.data.repository.GitHubRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class FileEditorUiState(
    val path: String = "",
    val content: String = "",
    val originalContent: String = "",
    val sha: String = "",
    val isBinary: Boolean = false,
    val isLoading: Boolean = false,
    val isSaving: Boolean = false,
    val restoredFromDraft: Boolean = false,
    val savedCommitSha: String? = null,
    val error: String? = null,
) {
    val hasChanges: Boolean get() = content != originalContent
}

@HiltViewModel
class FileEditorViewModel @Inject constructor(
    private val repository: GitHubRepository,
) : ViewModel() {

    private val _uiState = MutableStateFlow(FileEditorUiState())
    val uiState: StateFlow<FileEditorUiState> = _uiState.asStateFlow()

    private var owner = ""
    private var repo = ""
    private var branch = ""
    private var autoSaveJob: Job? = null

    fun loadFile(owner: String, repo: String, branch: String, path: String) {
        this.owner = owner
        this.repo = repo
        this.branch = branch
        _uiState.update { it.copy(path = path, isLoading = true, error = null) }

        viewModelScope.launch {
            val draft = repository.getDraft(owner, repo, branch, path)
            repository.fetchFileContent(owner, repo, branch, path).fold(
                onSuccess = { file ->
                    val useDraft = draft != null && draft.baseSha == file.sha && draft.content != file.content
                    _uiState.update {
                        it.copy(
                            isLoading = false,
                            sha = file.sha,
                            isBinary = file.isBinary,
                            originalContent = file.content,
                            content = if (useDraft) draft!!.content else file.content,
                            restoredFromDraft = useDraft,
                        )
                    }
                },
                onFailure = { e ->
                    _uiState.update { it.copy(isLoading = false, error = e.message ?: "Failed to load file") }
                },
            )
        }
    }

    fun onContentChanged(newContent: String) {
        _uiState.update { it.copy(content = newContent, error = null) }
        autoSaveJob?.cancel()
        autoSaveJob = viewModelScope.launch {
            delay(1500L)
            val s = _uiState.value
            if (s.sha.isNotEmpty()) {
                repository.saveDraft(owner, repo, branch, s.path, s.content, s.sha)
            }
        }
    }

    fun commitChanges(commitMessage: String) {
        val s = _uiState.value
        viewModelScope.launch {
            _uiState.update { it.copy(isSaving = true, error = null) }
            repository.commitSingleFileEdit(
                owner = owner,
                repo = repo,
                branch = branch,
                path = s.path,
                content = s.content,
                existingSha = s.sha.takeIf { it.isNotEmpty() },
                commitMessage = commitMessage.ifBlank { "chore: update ${s.path}" },
            ).fold(
                onSuccess = { commitSha ->
                    _uiState.update {
                        it.copy(
                            isSaving = false,
                            originalContent = it.content,
                            restoredFromDraft = false,
                            savedCommitSha = commitSha,
                        )
                    }
                },
                onFailure = { e ->
                    _uiState.update { it.copy(isSaving = false, error = e.message ?: "Commit failed") }
                },
            )
        }
    }
}
