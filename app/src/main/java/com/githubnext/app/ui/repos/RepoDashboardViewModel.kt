package com.githubnext.app.ui.repos

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.githubnext.app.data.repository.GitHubRepository
import com.githubnext.app.data.security.TokenVault
import com.githubnext.app.domain.model.Repository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.flatMapLatest
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

enum class RepoFilter { ALL, PUBLIC, PRIVATE, FORKS }

data class RepoDashboardUiState(
    val repos: List<Repository> = emptyList(),
    val searchQuery: String = "",
    val filter: RepoFilter = RepoFilter.ALL,
    val isRefreshing: Boolean = false,
    val error: String? = null,
    val accountLogin: String = "",
)

@OptIn(ExperimentalCoroutinesApi::class)
@HiltViewModel
class RepoDashboardViewModel @Inject constructor(
    private val repository: GitHubRepository,
    tokenVault: TokenVault,
) : ViewModel() {

    private val searchQuery = MutableStateFlow("")
    private val filter = MutableStateFlow(RepoFilter.ALL)
    private val refreshState = MutableStateFlow(false to (null as String?))

    private val cachedReposFlow = tokenVault.activeAccountFlow.flatMapLatest { acc ->
        if (acc == null) flowOf(emptyList()) else repository.observeCachedRepos(acc.login)
    }

    val uiState: StateFlow<RepoDashboardUiState> = combine(
        cachedReposFlow,
        searchQuery,
        filter,
        refreshState,
        tokenVault.activeAccountFlow,
    ) { repos, query, activeFilter, (refreshing, err), account ->
        val filtered = repos.filter { r ->
            val matchesQuery = query.isBlank() ||
                r.name.contains(query, ignoreCase = true) ||
                r.description.contains(query, ignoreCase = true) ||
                (r.language?.contains(query, ignoreCase = true) == true)
            val matchesFilter = when (activeFilter) {
                RepoFilter.ALL -> true
                RepoFilter.PUBLIC -> !r.isPrivate
                RepoFilter.PRIVATE -> r.isPrivate
                RepoFilter.FORKS -> r.isFork
            }
            matchesQuery && matchesFilter
        }
        RepoDashboardUiState(
            repos = filtered,
            searchQuery = query,
            filter = activeFilter,
            isRefreshing = refreshing,
            error = err,
            accountLogin = account?.login.orEmpty(),
        )
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), RepoDashboardUiState())

    init {
        refresh()
    }

    fun onSearchChanged(q: String) {
        searchQuery.value = q
    }

    fun onFilterSelected(f: RepoFilter) {
        filter.value = f
    }

    fun refresh() {
        viewModelScope.launch {
            refreshState.update { true to null }
            repository.refreshRepos().fold(
                onSuccess = { refreshState.update { false to null } },
                onFailure = { e -> refreshState.update { false to (e.message ?: "Failed to refresh repositories") } },
            )
        }
    }
}
