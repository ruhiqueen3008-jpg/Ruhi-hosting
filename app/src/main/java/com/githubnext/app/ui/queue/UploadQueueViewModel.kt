package com.githubnext.app.ui.queue

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.githubnext.app.data.local.UploadJobEntity
import com.githubnext.app.worker.UploadQueueManager
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import javax.inject.Inject

@HiltViewModel
class UploadQueueViewModel @Inject constructor(
    private val queueManager: UploadQueueManager,
) : ViewModel() {

    val jobs: StateFlow<List<UploadJobEntity>> = queueManager.jobsFlow
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    fun retry(jobId: String) {
        viewModelScope.launch { queueManager.retryJob(jobId) }
    }

    fun cancel(jobId: String) {
        viewModelScope.launch { queueManager.cancelJob(jobId) }
    }

    fun clearFinished() {
        viewModelScope.launch { queueManager.clearFinishedJobs() }
    }
}
