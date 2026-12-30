package com.githubnext.app.ui.navigation

import android.net.Uri
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.CloudUpload
import androidx.compose.material.icons.filled.Folder
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material3.Icon
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.navigation.NavType
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.currentBackStackEntryAsState
import androidx.navigation.compose.rememberNavController
import androidx.navigation.navArgument
import com.githubnext.app.ui.auth.AuthScreen
import com.githubnext.app.ui.editor.FileEditorScreen
import com.githubnext.app.ui.explorer.RepoExplorerScreen
import com.githubnext.app.ui.git.BranchManagerScreen
import com.githubnext.app.ui.git.CommitHistoryScreen
import com.githubnext.app.ui.queue.UploadQueueScreen
import com.githubnext.app.ui.repos.CreateRepoScreen
import com.githubnext.app.ui.repos.ImportRepoScreen
import com.githubnext.app.ui.repos.RepoDashboardScreen
import com.githubnext.app.ui.settings.RepoSettingsScreen
import com.githubnext.app.ui.settings.SettingsScreen
import com.githubnext.app.ui.zip.ZipUploadScreen

private object Routes {
    const val AUTH = "auth"
    const val REPOS = "repos"
    const val QUEUE = "queue"
    const val SETTINGS = "settings"
    const val CREATE_REPO = "create_repo"
    const val IMPORT_REPO = "import_repo"
    const val EXPLORER = "explorer/{owner}/{repo}/{branch}"
    const val ZIP_UPLOAD = "zip_upload/{owner}/{repo}/{branch}?sub={sub}"
    const val EDITOR = "editor/{owner}/{repo}/{branch}?path={path}"
    const val BRANCHES = "branches/{owner}/{repo}/{branch}"
    const val COMMITS = "commits/{owner}/{repo}/{branch}"
    const val REPO_SETTINGS = "repo_settings/{owner}/{repo}"
}

@Composable
fun GitHubNextRoot(
    isSignedIn: Boolean,
) {
    val navController = rememberNavController()
    val startDest = if (isSignedIn) Routes.REPOS else Routes.AUTH
    val backStackEntry by navController.currentBackStackEntryAsState()
    val currentRoute = backStackEntry?.destination?.route

    val showBottomBar = currentRoute in setOf(Routes.REPOS, Routes.QUEUE, Routes.SETTINGS)

    Scaffold(
        bottomBar = {
            if (showBottomBar) {
                NavigationBar {
                    NavigationBarItem(
                        selected = currentRoute == Routes.REPOS,
                        onClick = {
                            navController.navigate(Routes.REPOS) {
                                popUpTo(Routes.REPOS) { inclusive = true }
                                launchSingleTop = true
                            }
                        },
                        icon = { Icon(Icons.Default.Folder, contentDescription = null) },
                        label = { Text("Repos") },
                    )
                    NavigationBarItem(
                        selected = currentRoute == Routes.QUEUE,
                        onClick = {
                            navController.navigate(Routes.QUEUE) {
                                launchSingleTop = true
                            }
                        },
                        icon = { Icon(Icons.Default.CloudUpload, contentDescription = null) },
                        label = { Text("Queue") },
                    )
                    NavigationBarItem(
                        selected = currentRoute == Routes.SETTINGS,
                        onClick = {
                            navController.navigate(Routes.SETTINGS) {
                                launchSingleTop = true
                            }
                        },
                        icon = { Icon(Icons.Default.Settings, contentDescription = null) },
                        label = { Text("Settings") },
                    )
                }
            }
        },
    ) { innerPadding ->
        NavHost(
            navController = navController,
            startDestination = startDest,
            modifier = Modifier.padding(innerPadding),
        ) {
            composable(Routes.AUTH) {
                AuthScreen(
                    onSignedIn = {
                        navController.navigate(Routes.REPOS) {
                            popUpTo(Routes.AUTH) { inclusive = true }
                        }
                    },
                )
            }

            composable(Routes.REPOS) {
                RepoDashboardScreen(
                    onOpenRepo = { owner, repo, branch ->
                        navController.navigate("explorer/$owner/$repo/${Uri.encode(branch)}")
                    },
                    onCreateRepo = { navController.navigate(Routes.CREATE_REPO) },
                    onImportRepo = { navController.navigate(Routes.IMPORT_REPO) },
                )
            }

            composable(Routes.CREATE_REPO) {
                CreateRepoScreen(
                    onBack = { navController.popBackStack() },
                    onCreated = { r ->
                        navController.popBackStack()
                        navController.navigate("explorer/${r.ownerLogin}/${r.name}/${Uri.encode(r.defaultBranch)}")
                    },
                )
            }

            composable(Routes.IMPORT_REPO) {
                ImportRepoScreen(
                    onBack = { navController.popBackStack() },
                    onImported = { r ->
                        navController.popBackStack()
                        navController.navigate("explorer/${r.ownerLogin}/${r.name}/${Uri.encode(r.defaultBranch)}")
                    },
                )
            }

            composable(
                route = Routes.EXPLORER,
                arguments = listOf(
                    navArgument("owner") { type = NavType.StringType },
                    navArgument("repo") { type = NavType.StringType },
                    navArgument("branch") { type = NavType.StringType },
                ),
            ) { entry ->
                val owner = entry.arguments?.getString("owner").orEmpty()
                val repo = entry.arguments?.getString("repo").orEmpty()
                val branch = Uri.decode(entry.arguments?.getString("branch").orEmpty())
                RepoExplorerScreen(
                    owner = owner,
                    repo = repo,
                    branch = branch,
                    onBack = { navController.popBackStack() },
                    onOpenFile = { path ->
                        navController.navigate("editor/$owner/$repo/${Uri.encode(branch)}?path=${Uri.encode(path)}")
                    },
                    onOpenZipUpload = { sub ->
                        navController.navigate("zip_upload/$owner/$repo/${Uri.encode(branch)}?sub=${Uri.encode(sub)}")
                    },
                    onOpenBranches = {
                        navController.navigate("branches/$owner/$repo/${Uri.encode(branch)}")
                    },
                    onOpenCommits = {
                        navController.navigate("commits/$owner/$repo/${Uri.encode(branch)}")
                    },
                    onOpenSettings = {
                        navController.navigate("repo_settings/$owner/$repo")
                    },
                )
            }

            composable(
                route = Routes.ZIP_UPLOAD,
                arguments = listOf(
                    navArgument("owner") { type = NavType.StringType },
                    navArgument("repo") { type = NavType.StringType },
                    navArgument("branch") { type = NavType.StringType },
                    navArgument("sub") { type = NavType.StringType; defaultValue = "" },
                ),
            ) { entry ->
                val owner = entry.arguments?.getString("owner").orEmpty()
                val repo = entry.arguments?.getString("repo").orEmpty()
                val branch = Uri.decode(entry.arguments?.getString("branch").orEmpty())
                val sub = Uri.decode(entry.arguments?.getString("sub").orEmpty())
                ZipUploadScreen(
                    owner = owner,
                    repo = repo,
                    branch = branch,
                    initialSubfolder = sub,
                    onBack = { navController.popBackStack() },
                    onQueuedNavigateToQueue = {
                        navController.navigate(Routes.QUEUE) {
                            popUpTo(Routes.REPOS) { inclusive = false }
                        }
                    },
                )
            }

            composable(
                route = Routes.EDITOR,
                arguments = listOf(
                    navArgument("owner") { type = NavType.StringType },
                    navArgument("repo") { type = NavType.StringType },
                    navArgument("branch") { type = NavType.StringType },
                    navArgument("path") { type = NavType.StringType; defaultValue = "" },
                ),
            ) { entry ->
                val owner = entry.arguments?.getString("owner").orEmpty()
                val repo = entry.arguments?.getString("repo").orEmpty()
                val branch = Uri.decode(entry.arguments?.getString("branch").orEmpty())
                val path = Uri.decode(entry.arguments?.getString("path").orEmpty())
                FileEditorScreen(
                    owner = owner,
                    repo = repo,
                    branch = branch,
                    path = path,
                    onBack = { navController.popBackStack() },
                )
            }

            composable(
                route = Routes.BRANCHES,
                arguments = listOf(
                    navArgument("owner") { type = NavType.StringType },
                    navArgument("repo") { type = NavType.StringType },
                    navArgument("branch") { type = NavType.StringType },
                ),
            ) { entry ->
                val owner = entry.arguments?.getString("owner").orEmpty()
                val repo = entry.arguments?.getString("repo").orEmpty()
                val branch = Uri.decode(entry.arguments?.getString("branch").orEmpty())
                BranchManagerScreen(
                    owner = owner,
                    repo = repo,
                    activeBranch = branch,
                    onBack = { navController.popBackStack() },
                    onSelectBranch = { selected ->
                        navController.navigate("explorer/$owner/$repo/${Uri.encode(selected)}") {
                            popUpTo(Routes.REPOS) { inclusive = false }
                        }
                    },
                )
            }

            composable(
                route = Routes.COMMITS,
                arguments = listOf(
                    navArgument("owner") { type = NavType.StringType },
                    navArgument("repo") { type = NavType.StringType },
                    navArgument("branch") { type = NavType.StringType },
                ),
            ) { entry ->
                val owner = entry.arguments?.getString("owner").orEmpty()
                val repo = entry.arguments?.getString("repo").orEmpty()
                val branch = Uri.decode(entry.arguments?.getString("branch").orEmpty())
                CommitHistoryScreen(
                    owner = owner,
                    repo = repo,
                    branch = branch,
                    onBack = { navController.popBackStack() },
                )
            }

            composable(
                route = Routes.REPO_SETTINGS,
                arguments = listOf(
                    navArgument("owner") { type = NavType.StringType },
                    navArgument("repo") { type = NavType.StringType },
                ),
            ) { entry ->
                val owner = entry.arguments?.getString("owner").orEmpty()
                val repo = entry.arguments?.getString("repo").orEmpty()
                RepoSettingsScreen(
                    owner = owner,
                    repo = repo,
                    onBack = { navController.popBackStack() },
                    onRepoDeleted = {
                        navController.navigate(Routes.REPOS) {
                            popUpTo(Routes.REPOS) { inclusive = true }
                        }
                    },
                )
            }

            composable(Routes.QUEUE) {
                UploadQueueScreen()
            }

            composable(Routes.SETTINGS) {
                SettingsScreen(
                    onSignedOut = {
                        navController.navigate(Routes.AUTH) {
                            popUpTo(0) { inclusive = true }
                        }
                    },
                )
            }
        }
    }
}
