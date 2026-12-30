package com.githubnext.app.data.remote

import android.util.Base64
import com.githubnext.app.data.security.TokenVault
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import kotlinx.serialization.json.Json
import kotlinx.serialization.json.JsonObject
import kotlinx.serialization.json.buildJsonObject
import kotlinx.serialization.json.intOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive
import kotlinx.serialization.json.put
import kotlinx.serialization.json.putJsonArray
import kotlinx.serialization.json.putJsonObject
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class GitHubGraphQlClient @Inject constructor(
    private val okHttpClient: OkHttpClient,
    private val tokenVault: TokenVault,
    private val rateLimitTracker: RateLimitTracker,
    private val json: Json,
) {
    private val jsonMediaType = "application/json; charset=utf-8".toMediaType()

    private fun graphQlEndpoint(): String {
        val base = tokenVault.getActiveAccountSync()?.apiBaseUrl ?: "https://api.github.com/"
        return if (base.endsWith("/")) "${base}graphql" else "$base/graphql"
    }

    suspend fun refreshGraphQlRateLimit(): Result<Pair<Int, Int>> = withContext(Dispatchers.IO) {
        runCatching {
            val payload = buildJsonObject {
                put("query", "query { rateLimit { limit remaining resetAt } }")
            }
            val body = execute(payload)
            val rl = body["data"]?.jsonObject?.get("rateLimit")?.jsonObject
                ?: error("Missing rateLimit in GraphQL response")
            val limit = rl["limit"]?.jsonPrimitive?.intOrNull ?: 5000
            val remaining = rl["remaining"]?.jsonPrimitive?.intOrNull ?: 5000
            rateLimitTracker.updateGraphQl(limit = limit, remaining = remaining)
            remaining to limit
        }
    }

    suspend fun createSignedCommitOnBranch(
        owner: String,
        repo: String,
        branch: String,
        expectedHeadOid: String,
        commitMessage: String,
        filePath: String,
        utf8Content: String,
    ): Result<String> = withContext(Dispatchers.IO) {
        runCatching {
            val encodedContents = Base64.encodeToString(utf8Content.toByteArray(Charsets.UTF_8), Base64.NO_WRAP)
            val mutation = """
                mutation CreateSignedCommit(${'$'}input: CreateCommitOnBranchInput!) {
                  createCommitOnBranch(input: ${'$'}input) {
                    commit { oid }
                  }
                }
            """.trimIndent()

            val payload = buildJsonObject {
                put("query", mutation)
                putJsonObject("variables") {
                    putJsonObject("input") {
                        putJsonObject("branch") {
                            put("repositoryNameWithOwner", "$owner/$repo")
                            put("branchName", branch)
                        }
                        put("expectedHeadOid", expectedHeadOid)
                        putJsonObject("message") {
                            put("headline", commitMessage.lineSequence().firstOrNull().orEmpty().ifBlank { "Update $filePath" })
                            val rest = commitMessage.lineSequence().drop(1).joinToString("\n").trim()
                            if (rest.isNotEmpty()) put("body", rest)
                        }
                        putJsonObject("fileChanges") {
                            putJsonArray("additions") {
                                add(
                                    buildJsonObject {
                                        put("path", filePath)
                                        put("contents", encodedContents)
                                    }
                                )
                            }
                        }
                    }
                }
            }

            val responseJson = execute(payload)
            val errors = responseJson["errors"]
            if (errors != null) {
                error("GraphQL commit error: $errors")
            }
            responseJson["data"]?.jsonObject
                ?.get("createCommitOnBranch")?.jsonObject
                ?.get("commit")?.jsonObject
                ?.get("oid")?.jsonPrimitive?.content
                ?: error("Missing commit oid in GraphQL response")
        }
    }

    private fun execute(payload: JsonObject): JsonObject {
        val request = Request.Builder()
            .url(graphQlEndpoint())
            .post(payload.toString().toRequestBody(jsonMediaType))
            .build()
        okHttpClient.newCall(request).execute().use { resp ->
            val raw = resp.body?.string().orEmpty()
            if (!resp.isSuccessful) {
                error("GraphQL HTTP ${resp.code}: $raw")
            }
            return json.parseToJsonElement(raw).jsonObject
        }
    }
}
