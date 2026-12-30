package com.githubnext.app.di

import android.content.Context
import androidx.room.Room
import com.githubnext.app.data.local.GitHubNextDatabase
import com.githubnext.app.data.local.LocalDraftDao
import com.githubnext.app.data.local.RepoDao
import com.githubnext.app.data.local.UploadJobDao
import com.githubnext.app.data.remote.AuthHeaderInterceptor
import com.githubnext.app.data.remote.GitHubAuthApi
import com.githubnext.app.data.remote.GitHubRestApi
import com.githubnext.app.data.remote.RateLimitInterceptor
import com.githubnext.app.data.remote.RateLimitTracker
import com.githubnext.app.data.security.TokenVault
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.android.qualifiers.ApplicationContext
import dagger.hilt.components.SingletonComponent
import kotlinx.serialization.json.Json
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import retrofit2.Retrofit
import retrofit2.converter.kotlinx.serialization.asConverterFactory
import java.util.concurrent.TimeUnit
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
object AppModule {

    @Provides
    @Singleton
    fun provideJson(): Json = Json {
        ignoreUnknownKeys = true
        encodeDefaults = false
        explicitNulls = true
        isLenient = true
    }

    @Provides
    @Singleton
    fun provideOkHttpClient(
        tokenVault: TokenVault,
        rateLimitTracker: RateLimitTracker,
    ): OkHttpClient {
        return OkHttpClient.Builder()
            .addInterceptor(AuthHeaderInterceptor(tokenVault))
            .addInterceptor(RateLimitInterceptor(rateLimitTracker))
            .connectTimeout(30, TimeUnit.SECONDS)
            .readTimeout(90, TimeUnit.SECONDS)
            .writeTimeout(120, TimeUnit.SECONDS)
            .build()
    }

    @Provides
    @Singleton
    fun provideGitHubRestApi(
        okHttpClient: OkHttpClient,
        json: Json,
    ): GitHubRestApi {
        val contentType = "application/json; charset=utf-8".toMediaType()
        return Retrofit.Builder()
            .baseUrl("https://api.github.com/")
            .client(okHttpClient)
            .addConverterFactory(json.asConverterFactory(contentType))
            .build()
            .create(GitHubRestApi::class.java)
    }

    @Provides
    @Singleton
    fun provideGitHubAuthApi(json: Json): GitHubAuthApi {
        val client = OkHttpClient.Builder()
            .connectTimeout(20, TimeUnit.SECONDS)
            .readTimeout(30, TimeUnit.SECONDS)
            .build()
        val contentType = "application/json; charset=utf-8".toMediaType()
        return Retrofit.Builder()
            .baseUrl("https://github.com/")
            .client(client)
            .addConverterFactory(json.asConverterFactory(contentType))
            .build()
            .create(GitHubAuthApi::class.java)
    }

    @Provides
    @Singleton
    fun provideDatabase(@ApplicationContext context: Context): GitHubNextDatabase {
        return Room.databaseBuilder(
            context,
            GitHubNextDatabase::class.java,
            "githubnext.db",
        ).fallbackToDestructiveMigration(dropAllTables = true).build()
    }

    @Provides
    fun provideRepoDao(db: GitHubNextDatabase): RepoDao = db.repoDao()

    @Provides
    fun provideUploadJobDao(db: GitHubNextDatabase): UploadJobDao = db.uploadJobDao()

    @Provides
    fun provideLocalDraftDao(db: GitHubNextDatabase): LocalDraftDao = db.localDraftDao()
}
