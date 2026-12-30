package com.githubnext.app.ui.repos

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material3.Button
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.input.PasswordVisualTransformation
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.githubnext.app.domain.model.Repository

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun CreateRepoScreen(
    onBack: () -> Unit,
    onCreated: (Repository) -> Unit,
    viewModel: RepoManageViewModel = hiltViewModel(),
) {
    val state by viewModel.uiState.collectAsStateWithLifecycle()
    var name by remember { mutableStateOf("") }
    var description by remember { mutableStateOf("") }
    var isPrivate by remember { mutableStateOf(false) }
    var autoInit by remember { mutableStateOf(true) }
    var gitignore by remember { mutableStateOf("") }
    var license by remember { mutableStateOf("mit") }

    LaunchedEffect(state.createdRepo) {
        state.createdRepo?.let(onCreated)
    }

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Create Repository") },
                navigationIcon = {
                    IconButton(onClick = onBack) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Back")
                    }
                },
            )
        },
    ) { padding ->
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(padding)
                .verticalScroll(rememberScrollState())
                .padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            if (state.isWorking) LinearProgressIndicator(modifier = Modifier.fillMaxWidth())

            OutlinedTextField(
                value = name,
                onValueChange = { name = it },
                label = { Text("Repository Name *") },
                singleLine = true,
                modifier = Modifier.fillMaxWidth(),
            )
            OutlinedTextField(
                value = description,
                onValueChange = { description = it },
                label = { Text("Description") },
                modifier = Modifier.fillMaxWidth(),
            )
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Text("Private Repository")
                Switch(checked = isPrivate, onCheckedChange = { isPrivate = it })
            }
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Text("Initialize with README")
                Switch(checked = autoInit, onCheckedChange = { autoInit = it })
            }
            OutlinedTextField(
                value = gitignore,
                onValueChange = { gitignore = it },
                label = { Text(".gitignore Template (optional, e.g. Android, Node, Python)") },
                singleLine = true,
                modifier = Modifier.fillMaxWidth(),
            )
            OutlinedTextField(
                value = license,
                onValueChange = { license = it },
                label = { Text("License Template (optional, e.g. mit, apache-2.0)") },
                singleLine = true,
                modifier = Modifier.fillMaxWidth(),
            )

            state.error?.let {
                Text(it, color = MaterialTheme.colorScheme.error, style = MaterialTheme.typography.bodySmall)
            }

            Spacer(Modifier.height(8.dp))
            Button(
                onClick = { viewModel.createRepo(name, description, isPrivate, autoInit, gitignore, license) },
                enabled = !state.isWorking,
                modifier = Modifier.fillMaxWidth(),
            ) {
                Text("Create Repository")
            }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun ImportRepoScreen(
    onBack: () -> Unit,
    onImported: (Repository) -> Unit,
    viewModel: RepoManageViewModel = hiltViewModel(),
) {
    val state by viewModel.uiState.collectAsStateWithLifecycle()
    var sourceUrl by remember { mutableStateOf("") }
    var newRepoName by remember { mutableStateOf("") }
    var description by remember { mutableStateOf("") }
    var isPrivate by remember { mutableStateOf(true) }
    var sourceUser by remember { mutableStateOf("") }
    var sourcePass by remember { mutableStateOf("") }

    LaunchedEffect(state.createdRepo) {
        state.createdRepo?.let(onImported)
    }

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Import Repository (JGit)") },
                navigationIcon = {
                    IconButton(onClick = onBack) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Back")
                    }
                },
            )
        },
    ) { padding ->
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(padding)
                .verticalScroll(rememberScrollState())
                .padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            Text(
                text = "Clones any HTTPS Git URL locally via Eclipse JGit and pushes all branches and tags to a new GitHub repository.",
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
            if (state.isWorking) {
                LinearProgressIndicator(modifier = Modifier.fillMaxWidth())
                Text(state.statusMessage, style = MaterialTheme.typography.labelMedium)
            }

            OutlinedTextField(
                value = sourceUrl,
                onValueChange = {
                    sourceUrl = it
                    if (newRepoName.isBlank()) {
                        newRepoName = it.trimEnd('/').substringAfterLast('/').removeSuffix(".git")
                    }
                },
                label = { Text("Source Git HTTPS URL *") },
                singleLine = true,
                modifier = Modifier.fillMaxWidth(),
            )
            OutlinedTextField(
                value = newRepoName,
                onValueChange = { newRepoName = it },
                label = { Text("New GitHub Repository Name *") },
                singleLine = true,
                modifier = Modifier.fillMaxWidth(),
            )
            OutlinedTextField(
                value = description,
                onValueChange = { description = it },
                label = { Text("Description") },
                modifier = Modifier.fillMaxWidth(),
            )
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Text("Private Repository")
                Switch(checked = isPrivate, onCheckedChange = { isPrivate = it })
            }
            OutlinedTextField(
                value = sourceUser,
                onValueChange = { sourceUser = it },
                label = { Text("Source Username (only if private)") },
                singleLine = true,
                modifier = Modifier.fillMaxWidth(),
            )
            OutlinedTextField(
                value = sourcePass,
                onValueChange = { sourcePass = it },
                label = { Text("Source Password / Token (only if private)") },
                singleLine = true,
                visualTransformation = PasswordVisualTransformation(),
                modifier = Modifier.fillMaxWidth(),
            )

            state.error?.let {
                Text(it, color = MaterialTheme.colorScheme.error, style = MaterialTheme.typography.bodySmall)
            }

            Button(
                onClick = { viewModel.importRepo(sourceUrl, sourceUser, sourcePass, newRepoName, description, isPrivate) },
                enabled = !state.isWorking,
                modifier = Modifier.fillMaxWidth(),
            ) {
                Text("Clone & Push to GitHub")
            }
        }
    }
}
