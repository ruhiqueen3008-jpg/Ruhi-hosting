package com.githubnext.app.ui.settings

import android.content.Context
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.githubnext.app.data.remote.RateLimitTracker
import com.githubnext.app.data.repository.GitHubRepository
import com.githubnext.app.data.security.PreferencesRepository
import com.githubnext.app.data.security.TokenVault
import com.githubnext.app.domain.model.AppThemeMode
import com.githubnext.app.domain.model.AuthAccount
import com.githubnext.app.domain.model.RateLimitState
import com.githubnext.app.domain.model.UserPreferences
import dagger.hilt.android.lifecycle.HiltViewModel
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import javax.inject.Inject

@HiltViewModel
class SettingsViewModel @Inject constructor(
    @ApplicationContext private val context: Context,
    private val preferencesRepository: PreferencesRepository,
    private val tokenVault: TokenVault,
    private val rateLimitTracker: RateLimitTracker,
    private val repository: GitHubRepository,
) : ViewModel() {

    val preferences: StateFlow<UserPreferences> = preferencesRepository.preferencesFlow
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), UserPreferences())

    val activeAccount: StateFlow<AuthAccount?> = tokenVault.activeAccountFlow
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), null)

    val rateLimit: StateFlow<RateLimitState> = rateLimitTracker.state

    private val _cacheCleanedMessage = MutableStateFlow<String?>(null)
    val cacheCleanedMessage: StateFlow<String?> = _cacheCleanedMessage.asStateFlow()

    init {
        viewModelScope.launch { repository.refreshGraphQlRateLimit() }
    }

    fun setThemeMode(mode: AppThemeMode) {
        viewModelScope.launch { preferencesRepository.setThemeMode(mode) }
    }

    fun setProMode(enabled: Boolean) {
        viewModelScope.launch { preferencesRepository.setProMode(enabled) }
    }

    fun setBiometricLock(enabled: Boolean) {
        viewModelScope.launch { preferencesRepository.setBiometricLock(enabled) }
    }

    fun clearCache() {
        viewModelScope.launch(Dispatchers.IO) {
            val freed = context.cacheDir.walkTopDown().filter { it.isFile }.sumOf { it.length() }
            context.cacheDir.listFiles()?.forEach { it.deleteRecursively() }
            _cacheCleanedMessage.value = "Cleared ${freed / 1024} KB of staging and preview cache."
        }
    }

    fun signOut(onSignedOut: () -> Unit) {
        viewModelScope.launch {
            tokenVault.clearAll()
            onSignedOut()
        }
    }
}
