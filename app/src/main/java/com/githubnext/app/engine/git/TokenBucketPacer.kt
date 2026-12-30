package com.githubnext.app.engine.git

import kotlinx.coroutines.delay
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import kotlin.math.max

/**
 * Governs mutative GitHub REST requests safely below the 900 pts/min (180 POSTs/min)
 * and 80 content-creating requests/min secondary limits.
 */
class TokenBucketPacer(
    initialRequestsPerMinute: Int = 65,
    private val minRequestsPerMinute: Int = 15,
    private val timeProviderMs: () -> Long = { System.currentTimeMillis() },
) {
    private val mutex = Mutex()
    private var currentRpm: Int = initialRequestsPerMinute
    private var nextAllowedEpochMs: Long = 0L

    suspend fun acquirePermit() {
        val waitMs = mutex.withLock {
            val now = timeProviderMs()
            val intervalMs = 60_000L / max(currentRpm, minRequestsPerMinute)
            val scheduled = max(now, nextAllowedEpochMs)
            nextAllowedEpochMs = scheduled + intervalMs
            (scheduled - now).coerceAtLeast(0L)
        }
        if (waitMs > 0L) {
            delay(waitMs)
        }
    }

    suspend fun onSecondaryRateLimit(retryAfterSeconds: Long?) {
        val backoffMs = ((retryAfterSeconds ?: 60L).coerceAtLeast(10L)) * 1000L
        mutex.withLock {
            currentRpm = max(currentRpm / 2, minRequestsPerMinute)
            val resumeAt = timeProviderMs() + backoffMs
            if (resumeAt > nextAllowedEpochMs) {
                nextAllowedEpochMs = resumeAt
            }
        }
        delay(backoffMs)
    }

    fun currentRatePerMinute(): Int = currentRpm
}
