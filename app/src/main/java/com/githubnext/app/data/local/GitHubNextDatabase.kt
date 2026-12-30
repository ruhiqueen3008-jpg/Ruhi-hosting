package com.githubnext.app.data.local

import androidx.room.Database
import androidx.room.RoomDatabase

@Database(
    entities = [
        CachedRepoEntity::class,
        UploadJobEntity::class,
        UploadFileCheckpointEntity::class,
        LocalDraftEntity::class,
    ],
    version = 1,
    exportSchema = false,
)
abstract class GitHubNextDatabase : RoomDatabase() {
    abstract fun repoDao(): RepoDao
    abstract fun uploadJobDao(): UploadJobDao
    abstract fun localDraftDao(): LocalDraftDao
}
