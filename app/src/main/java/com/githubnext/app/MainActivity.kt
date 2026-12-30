package com.githubnext.app

import android.os.Bundle
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.runtime.getValue
import androidx.fragment.app.FragmentActivity
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.githubnext.app.data.security.PreferencesRepository
import com.githubnext.app.data.security.TokenVault
import com.githubnext.app.domain.model.UserPreferences
import com.githubnext.app.ui.navigation.GitHubNextRoot
import com.githubnext.app.ui.theme.GitHubNextTheme
import dagger.hilt.android.AndroidEntryPoint
import javax.inject.Inject

@AndroidEntryPoint
class MainActivity : FragmentActivity() {

    @Inject
    lateinit var tokenVault: TokenVault

    @Inject
    lateinit var preferencesRepository: PreferencesRepository

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()

        setContent {
            val prefs by preferencesRepository.preferencesFlow.collectAsStateWithLifecycle(
                initialValue = UserPreferences()
            )
            val activeAccount by tokenVault.activeAccountFlow.collectAsStateWithLifecycle(
                initialValue = tokenVault.getActiveAccountSync()
            )

            GitHubNextTheme(themeMode = prefs.themeMode) {
                GitHubNextRoot(isSignedIn = activeAccount != null)
            }
        }
    }
}
