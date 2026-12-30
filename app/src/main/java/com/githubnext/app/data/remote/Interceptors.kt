package com.githubnext.app.data.remote

import com.githubnext.app.data.security.TokenVault
import com.githubnext.app.domain.model.RateLimitState
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import okhttp3.HttpUrl.Companion.toHttpUrlOrNull
import okhttp3.Interceptor
import okhttp3.Response
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class RateLimitTracker @Inject constructor() {
    private val _state = MutableStateFlow(RateLimitState())
    val state: StateFlow<RateLimitState> = _state.asStateFlow()

    fun updateFromRestHeaders(limit: Int?, remaining: Int?, resetEpoch: Long?, secondaryLimited: Boolean) {
        _state.update { cur ->
            cur.copy(
                limit = limit ?: cur.limit,
                remaining = remaining ?: cur.remaining,
                resetEpochSeconds = resetEpoch ?: cur.resetEpochSeconds,
                isSecondaryLimited = secondaryLimited,
            )
        }
    }

    fun updateGraphQl(limit: Int, remaining: Int) {
        _state.update { it.copy(graphQlLimit = limit, graphQlRemaining = remaining) }
    }
}

class AuthHeaderInterceptor(
    private val tokenVault: TokenVault,
) : Interceptor {
    override fun intercept(chain: Interceptor.Chain): Response {
        val original = chain.request()
        val account = tokenVault.getActiveAccountSync()

        var targetUrl = original.url
        if (account != null && account.apiBaseUrl != "https://api.github.com/" &&
            original.url.host == "api.github.com"
        ) {
            account.apiBaseUrl.toHttpUrlOrNull()?.let { customBase ->
                targetUrl = original.url.newBuilder()
                    .scheme(customBase.scheme)
                    .host(customBase.host)
                    .port(customBase.port)
                    .build()
            }
        }

        val builder = original.newBuilder()
            .url(targetUrl)
            .header("Accept", "application/vnd.github+json")
            .header("X-GitHub-Api-Version", "2022-11-28")
            .header("User-Agent", "GitHubNext/1.0.0 (Android)")

        if (original.header("Authorization") == null && !account?.token.isNullOrBlank()) {
            builder.header("Authorization", "Bearer ${account!!.token}")
        }

        return chain.proceed(builder.build())
    }
}

class RateLimitInterceptor(
    private val tracker: RateLimitTracker,
) : Interceptor {
    override fun intercept(chain: Interceptor.Chain): Response {
        val response = chain.proceed(chain.request())
        val limit = response.header("X-RateLimit-Limit")?.toIntOrNull()
        val remaining = response.header("X-RateLimit-Remaining")?.toIntOrNull()
        val reset = response.header("X-RateLimit-Reset")?.toLongOrNull()
        val secondary = response.code == 429 ||
            (response.code == 403 && response.header("Retry-After") != null)
        if (limit != null || remaining != null || secondary) {
            tracker.updateFromRestHeaders(limit, remaining, reset, secondary)
        }
        return response
    }
}
