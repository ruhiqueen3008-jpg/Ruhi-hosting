package com.githubnext.app.data.remote

import okhttp3.RequestBody
import okhttp3.ResponseBody
import retrofit2.Response
import retrofit2.http.Body
import retrofit2.http.DELETE
import retrofit2.http.GET
import retrofit2.http.Header
import retrofit2.http.PATCH
import retrofit2.http.POST
import retrofit2.http.PUT
import retrofit2.http.Path
import retrofit2.http.Query
import retrofit2.http.Streaming

interface GitHubRestApi {

    @GET("user")
    suspend fun getAuthenticatedUser(): UserDto

    @GET("user")
    suspend fun verifyToken(
        @Header("Authorization") bearerToken: String,
    ): UserDto

    @GET("user/repos")
    suspend fun listUserRepos(
        @Query("sort") sort: String = "updated",
        @Query("direction") direction: String = "desc",
        @Query("per_page") perPage: Int = 100,
        @Query("page") page: Int = 1,
        @Query("affiliation") affiliation: String = "owner,collaborator,organization_member",
    ): List<RepoDto>

    @POST("user/repos")
    suspend fun createRepo(
        @Body body: CreateRepoRequestDto,
    ): RepoDto

    @PATCH("repos/{owner}/{repo}")
    suspend fun updateRepo(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Body body: UpdateRepoRequestDto,
    ): RepoDto

    @DELETE("repos/{owner}/{repo}")
    suspend fun deleteRepo(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
    ): Response<Unit>

    @GET("repos/{owner}/{repo}/contents/{path}")
    suspend fun getFileContent(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Path("path", encoded = true) path: String,
        @Query("ref") ref: String,
    ): ContentItemDto

    @PUT("repos/{owner}/{repo}/contents/{path}")
    suspend fun putFileContent(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Path("path", encoded = true) path: String,
        @Body body: PutContentRequestDto,
    ): PutContentResponseDto

    @GET("repos/{owner}/{repo}/branches")
    suspend fun listBranches(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Query("per_page") perPage: Int = 100,
    ): List<BranchDto>

    @GET("repos/{owner}/{repo}/commits")
    suspend fun listCommits(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Query("sha") sha: String,
        @Query("per_page") perPage: Int = 50,
        @Query("page") page: Int = 1,
    ): List<RepoCommitListItemDto>

    @GET("repos/{owner}/{repo}/git/ref/heads/{branch}")
    suspend fun getBranchRef(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Path("branch", encoded = true) branch: String,
    ): Response<GitRefDto>

    @POST("repos/{owner}/{repo}/git/refs")
    suspend fun createGitRef(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Body body: CreateGitRefRequestDto,
    ): GitRefDto

    @PATCH("repos/{owner}/{repo}/git/refs/heads/{branch}")
    suspend fun updateBranchRef(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Path("branch", encoded = true) branch: String,
        @Body body: UpdateGitRefRequestDto,
    ): Response<GitRefDto>

    @DELETE("repos/{owner}/{repo}/git/refs/heads/{branch}")
    suspend fun deleteBranchRef(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Path("branch", encoded = true) branch: String,
    ): Response<Unit>

    @GET("repos/{owner}/{repo}/git/commits/{sha}")
    suspend fun getGitCommit(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Path("sha") sha: String,
    ): GitCommitDto

    @POST("repos/{owner}/{repo}/git/commits")
    suspend fun createGitCommit(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Body body: CreateGitCommitRequestDto,
    ): GitCommitDto

    @GET("repos/{owner}/{repo}/git/trees/{sha}")
    suspend fun getGitTree(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Path("sha") sha: String,
        @Query("recursive") recursive: Int? = 1,
    ): GitTreeResponseDto

    @POST("repos/{owner}/{repo}/git/blobs")
    suspend fun createGitBlobStreaming(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Body body: RequestBody,
    ): Response<CreateGitBlobResponseDto>

    @POST("repos/{owner}/{repo}/git/trees")
    suspend fun createGitTree(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Body body: CreateGitTreeRequestDto,
    ): GitTreeResponseDto

    @Streaming
    @GET("repos/{owner}/{repo}/zipball/{ref}")
    suspend fun downloadZipball(
        @Path("owner") owner: String,
        @Path("repo") repo: String,
        @Path("ref", encoded = true) ref: String,
    ): Response<ResponseBody>
}
