package com.githubnext.app

import com.githubnext.app.engine.git.TokenBucketPacer
import kotlinx.coroutines.test.runTest
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class TokenBucketPacerTest {

    @Test
    fun `secondary rate limit halves current RPM down to minimum floor`() = runTest {
        var fakeNow = 1000L
        val pacer = TokenBucketPacer(initialRequestsPerMinute = 60, minRequestsPerMinute = 15) { fakeNow }
        assertEquals(60, pacer.currentRatePerMinute())
        pacer.onSecondaryRateLimit(retryAfterSeconds = 10L)
        assertEquals(30, pacer.currentRatePerMinute())
        pacer.onSecondaryRateLimit(retryAfterSeconds = 10L)
        assertEquals(15, pacer.currentRatePerMinute())
        pacer.onSecondaryRateLimit(retryAfterSeconds = 10L)
        assertTrue(pacer.currentRatePerMinute() >= 15)
    }
}
