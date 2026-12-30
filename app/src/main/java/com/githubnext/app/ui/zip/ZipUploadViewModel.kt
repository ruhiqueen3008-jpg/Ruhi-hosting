package com.githubnext.app.ui.zip

import android.content.Context
import android.net.Uri
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.githubnext.app.domain.model.CollisionStrategy
import com.githubnext.app.domain.model.ZipArchivePreview
import com.githubnext.app.engine.zip.SafeZipExtractor
import com.githubnext.app.worker.UploadQueueManager
import dagger.hilt.android.lifecycle.HiltViewModel
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import java.io.File
import java.util.UUID
import javax.inject.Inject

data class ZipUploadUiState(
    val preview: ZipArchivePreview? = null,
    val stagedZipPath: String? = null,
    val stripTopFolder: Boolean = true,
    val targetSubfolder: String = "",
    val commitMessage: String = "",
    val password: String = "",
    val collisionStrategy: CollisionStrategy = CollisionStrategy.OVERWRITE,
    val isInspecting: Boolean = false,
    val isEnqueuing: Boolean = false,
    val enqueuedJobId: String? = null,
    val error: String? = null,
)

@HiltViewModel
class ZipUploadViewModel @Inject constructor(
    @ApplicationContext private val context: Context,
    private val safeZipExtractor: SafeZipExtractor,
    private val uploadQueueManager: UploadQueueManager,
) : ViewModel() {

    private val _uiState = MutableStateFlow(ZipUploadUiState())
    val uiState: StateFlow<ZipUploadUiState> = _uiState.asStateFlow()

    fun setInitialSubfolder(subfolder: String) {
        _uiState.update { it.copy(targetSubfolder = subfolder) }
    }

    fun onZipSelected(uri: Uri) {
        viewModelScope.launch {
            _uiState.update { it.copy(isInspecting = true, error = null) }
            runCatching {
                val tempFile = File(context.cacheDir, "zip_preview/${UUID.randomUUID()}.zip")
                val name = safeZipExtractor.copySafUriToTempZip(uri, tempFile)
                val preview = safeZipExtractor.inspectZip(tempFile, name)
                tempFile to preview
            }.fold(
                onSuccess = { (file, preview) ->
                    _uiState.update {
                        it.copy(
                            isInspecting = false,
                            preview = preview,
                            stagedZipPath = file.absolutePath,
                            stripTopFolder = preview.commonTopFolder != null,
                            commitMessage = "feat: upload and extract ${preview.fileName}",
                        )
                    }
                },
                onFailure = { e ->
                    _uiState.update { it.copy(isInspecting = false, error = e.message ?: "Unable to read ZIP archive") }
                },
            )
        }
    }

    fun setStripTopFolder(strip: Boolean) = _uiState.update { it.copy(stripTopFolder = strip) }
    fun setTargetSubfolder(path: String) = _uiState.update { it.copy(targetSubfolder = path) }
    fun setCommitMessage(msg: String) = _uiState.update { it.copy(commitMessage = msg) }
    fun setPassword(pwd: String) = _uiState.update { it.copy(password = pwd) }
    fun setCollisionStrategy(strategy: CollisionStrategy) = _uiState.update { it.copy(collisionStrategy = strategy) }

    fun startAtomicUpload(owner: String, repo: String, branch: String) {
        val state = _uiState.value
        val zipPath = state.stagedZipPath ?: return
        val preview = state.preview ?: return
        viewModelScope.launch {
            _uiState.update { it.copy(isEnqueuing = true, error = null) }
            val pwdChars = state.password.takeIf { it.isNotEmpty() }?.toCharArray()
            uploadQueueManager.enqueueZipUpload(
                owner = owner,
                repo = repo,
                branch = branch,
                zipFileOnDisk = File(zipPath),
                displayName = preview.fileName,
                stripTopFolder = if (state.stripTopFolder) preview.commonTopFolder else null,
                targetSubfolder = state.targetSubfolder,
                commitMessage = state.commitMessage,
                collisionStrategy = state.collisionStrategy,
                passwordChars = pwdChars,
            ).fold(
                onSuccess = { jobId ->
                    _uiState.update { it.copy(isEnqueuing = false, enqueuedJobId = jobId, password = "") }
                },
                onFailure = { e ->
                    _uiState.update { it.copy(isEnqueuing = false, error = e.message ?: "Extraction failed") }
                },
            )
        }
    }
}
