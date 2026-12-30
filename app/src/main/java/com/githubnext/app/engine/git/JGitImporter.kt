package com.githubnext.app.engine.git

import android.content.Context
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.eclipse.jgit.api.Git
import org.eclipse.jgit.transport.URIish
import org.eclipse.jgit.transport.UsernamePasswordCredentialsProvider
import java.io.File
import java.util.UUID
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class JGitImporter @Inject constructor(
    @ApplicationContext private val context: Context,
) {
    suspend fun cloneAndPush(
        sourceUrl: String,
        sourceUsername: String?,
        sourcePassword: String?,
        targetCloneUrl: String,
        githubUsername: String,
        githubToken: String,
        onStatus: (String) -> Unit,
    ): Result<Unit> = withContext(Dispatchers.IO) {
        val workDir = File(context.cacheDir, "jgit_import/${UUID.randomUUID()}")
        try {
            workDir.mkdirs()
            onStatus("Cloning source repository...")
            val cloneCmd = Git.cloneRepository()
                .setURI(sourceUrl.trim())
                .setDirectory(workDir)
                .setCloneAllBranches(true)

            if (!sourceUsername.isNullOrBlank() && !sourcePassword.isNullOrBlank()) {
                cloneCmd.setCredentialsProvider(
                    UsernamePasswordCredentialsProvider(sourceUsername, sourcePassword)
                )
            }

            cloneCmd.call().use { git ->
                onStatus("Configuring destination remote...")
                git.remoteAdd()
                    .setName("githubnext-dest")
                    .setUri(URIish(targetCloneUrl))
                    .call()

                onStatus("Pushing branches and tags to GitHub...")
                git.push()
                    .setRemote("githubnext-dest")
                    .setPushAll()
                    .setPushTags()
                    .setCredentialsProvider(
                        UsernamePasswordCredentialsProvider(githubUsername, githubToken)
                    )
                    .call()
            }
            onStatus("Import complete!")
            Result.success(Unit)
        } catch (e: Exception) {
            Result.failure(e)
        } finally {
            runCatching { workDir.deleteRecursively() }
        }
    }
}
