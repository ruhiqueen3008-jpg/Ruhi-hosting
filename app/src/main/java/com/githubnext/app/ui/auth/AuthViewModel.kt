package com.githubnext.app.ui.auth

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.githubnext.app.BuildConfig
import com.githubnext.app.data.repository.GitHubRepository
import com.githubnext.app.domain.model.DeviceCodeState
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.isActive
import kotlinx.coroutines.launch
import javax.inject.Inject

data class AuthUiState(
    val tokenInput: String = "",
    val ghesBaseUrl: String = "https://api.github.com/",
    val showAdvancedHost: Boolean = false,
    val isLoading: Boolean = false,
    val error: String? = null,
    val deviceCode: DeviceCodeState? = null,
    val isPollingDevice: Boolean = false,
    val signedInSuccess: Boolean = false,
)

@HiltViewModel
class AuthViewModel @Inject constructor(
    private val repository: GitHubRepository,
) : ViewModel() {

    private val _uiState = MutableStateFlow(AuthUiState())
    val uiState: StateFlow<AuthUiState> = _uiState.asStateFlow()

    private var pollJob: Job? = null

    fun onTokenChanged(value: String) {
        _uiState.update { it.copy(tokenInput = value, error = null) }
    }

    fun onGhesUrlChanged(value: String) {
        _uiState.update { it.copy(ghesBaseUrl = value, error = null) }
    }

    fun toggleAdvancedHost() {
        _uiState.update { it.copy(showAdvancedHost = !it.showAdvancedHost) }
    }

    fun signInWithPat() {
        val state = _uiState.value
        if (state.tokenInput.isBlank()) {
            _uiState.update { it.copy(error = "Enter a GitHub Personal Access Token.") }
            return
        }
        viewModelScope.launch {
            _uiState.update { it.copy(isLoading = true, error = null) }
            repository.signInWithToken(
                token = state.tokenInput,
                apiBaseUrl = if (state.showAdvancedHost) state.ghesBaseUrl else "https://api.github.com/",
                authMethod = "PAT",
            ).fold(
                onSuccess = { _uiState.update { it.copy(isLoading = false, signedInSuccess = true) } },
                onFailure = { e -> _uiState.update { it.copy(isLoading = false, error = e.message ?: "Sign-in failed") } },
            )
        }
    }

    fun startDeviceFlow(customClientId: String = BuildConfig.GITHUB_OAUTH_CLIENT_ID) {
        if (customClientId.isBlank()) {
            _uiState.update {
                it.copy(
                    error = "OAuth Client ID is not configured in BuildConfig. Sign in with a Fine-Grained or Classic PAT below, or set GITHUB_OAUTH_CLIENT_ID when building."
                )
            }
            return
        }
        viewModelScope.launch {
            _uiState.update { it.copy(isLoading = true, error = null) }
            repository.startDeviceFlow(customClientId).fold(
                onSuccess = { dc ->
                    _uiState.update { it.copy(isLoading = false, deviceCode = dc, isPollingDevice = true) }
                    beginPolling(customClientId, dc)
                },
                onFailure = { e ->
                    _uiState.update { it.copy(isLoading = false, error = e.message ?: "Could not start Device Flow") }
                },
            )
        }
    }

    private fun beginPolling(clientId: String, dc: DeviceCodeState) {
        pollJob?.cancel()
        pollJob = viewModelScope.launch {
            val intervalMs = (dc.intervalSeconds.coerceAtLeast(5)) * 1000L
            val deadline = System.currentTimeMillis() + dc.expiresInSeconds * 1000L
            while (isActive && System.currentTimeMillis() < deadline) {
                delay(intervalMs)
                val poll = repository.pollDeviceToken(clientId, dc.deviceCode)
                poll.fold(
                    onSuccess = { token ->
                        if (!token.isNullOrBlank()) {
                            val loginRes = repository.signInWithToken(token = token, authMethod = "DEVICE_OAUTH")
                            loginRes.fold(
                                onSuccess = {
                                    _uiState.update { it.copy(isPollingDevice = false, signedInSuccess = true) }
                                    return@launch
                                },
                                onFailure = { err ->
                                    _uiState.update { it.copy(isPollingDevice = false, error = err.message) }
                                    return@launch
                                },
                            )
                        }
                    },
                    onFailure = { err ->
                        _uiState.update { it.copy(isPollingDevice = false, error = err.message) }
                        return@launch
                    },
                )
            }
            _uiState.update { it.copy(isPollingDevice = false, error = "Device code expired. Please try again.") }
        }
    }

    override fun onCleared() {
        pollJob?.cancel()
        super.onCleared()
    }
}
