package com.githubnext.app.ui.zip

import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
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
import androidx.compose.material.icons.filled.FolderZip
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FilterChip
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.input.PasswordVisualTransformation
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.githubnext.app.domain.model.CollisionStrategy

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun ZipUploadScreen(
    owner: String,
    repo: String,
    branch: String,
    initialSubfolder: String,
    onBack: () -> Unit,
    onQueuedNavigateToQueue: () -> Unit,
    viewModel: ZipUploadViewModel = hiltViewModel(),
) {
    val state by viewModel.uiState.collectAsStateWithLifecycle()

    LaunchedEffect(initialSubfolder) {
        viewModel.setInitialSubfolder(initialSubfolder)
    }

    LaunchedEffect(state.enqueuedJobId) {
        if (state.enqueuedJobId != null) {
            onQueuedNavigateToQueue()
        }
    }

    val zipPicker = rememberLauncherForActivityResult(
        contract = ActivityResultContracts.OpenDocument(),
    ) { uri ->
        if (uri != null) viewModel.onZipSelected(uri)
    }

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Upload & Auto-Extract ZIP") },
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
            verticalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            Text(
                text = "Target: $owner/$repo ($branch). All extracted files and nested folders are deduplicated by Git SHA-1 and pushed in a single atomic commit.",
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )

            OutlinedButton(
                onClick = { zipPicker.launch(arrayOf("application/zip", "application/x-zip-compressed", "application/octet-stream")) },
                modifier = Modifier.fillMaxWidth(),
            ) {
                Icon(Icons.Default.FolderZip, contentDescription = null)
                Spacer(Modifier.padding(4.dp))
                Text(if (state.preview == null) "Select .ZIP Archive" else "Choose Another .ZIP")
            }

            if (state.isInspecting || state.isEnqueuing) {
                LinearProgressIndicator(modifier = Modifier.fillMaxWidth())
            }

            state.preview?.let { preview ->
                Card(
                    modifier = Modifier.fillMaxWidth(),
                    colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface),
                ) {
                    Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                        Text(preview.fileName, style = MaterialTheme.typography.titleMedium)
                        Text(
                            text = "${preview.totalFiles} files • ${preview.totalUncompressedBytes / 1024} KB uncompressed",
                            style = MaterialTheme.typography.bodySmall,
                            color = MaterialTheme.colorScheme.secondary,
                        )
                        Text(
                            text = "Auto-excluded: __MACOSX, .DS_Store, .git, node_modules",
                            style = MaterialTheme.typography.labelSmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                        )
                    }
                }

                if (preview.commonTopFolder != null) {
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.SpaceBetween,
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        Column(modifier = Modifier.weight(1f)) {
                            Text("Strip top folder (${preview.commonTopFolder}/)")
                            Text(
                                text = "Extract directly into target directory without wrapper folder",
                                style = MaterialTheme.typography.labelSmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                            )
                        }
                        Switch(checked = state.stripTopFolder, onCheckedChange = viewModel::setStripTopFolder)
                    }
                }

                if (preview.isEncrypted) {
                    OutlinedTextField(
                        value = state.password,
                        onValueChange = viewModel::setPassword,
                        label = { Text("ZIP Password (AES-256 / ZipCrypto)") },
                        singleLine = true,
                        visualTransformation = PasswordVisualTransformation(),
                        modifier = Modifier.fillMaxWidth(),
                    )
                }

                OutlinedTextField(
                    value = state.targetSubfolder,
                    onValueChange = viewModel::setTargetSubfolder,
                    label = { Text("Target Subfolder (leave blank for repo root)") },
                    singleLine = true,
                    modifier = Modifier.fillMaxWidth(),
                )

                Text("Collision Strategy", style = MaterialTheme.typography.labelMedium)
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    CollisionStrategy.entries.forEach { strat ->
                        FilterChip(
                            selected = state.collisionStrategy == strat,
                            onClick = { viewModel.setCollisionStrategy(strat) },
                            label = {
                                Text(
                                    when (strat) {
                                        CollisionStrategy.OVERWRITE -> "Overwrite"
                                        CollisionStrategy.SKIP_EXISTING -> "Skip Existing"
                                        CollisionStrategy.MIRROR_SYNC -> "Mirror Sync"
                                    }
                                )
                            },
                        )
                    }
                }

                OutlinedTextField(
                    value = state.commitMessage,
                    onValueChange = viewModel::setCommitMessage,
                    label = { Text("Single Atomic Commit Message") },
                    modifier = Modifier.fillMaxWidth(),
                )

                Button(
                    onClick = { viewModel.startAtomicUpload(owner, repo, branch) },
                    enabled = !state.isEnqueuing,
                    modifier = Modifier.fillMaxWidth(),
                ) {
                    Text("Extract & Push in Background Queue")
                }
            }

            state.error?.let { err ->
                Text(err, color = MaterialTheme.colorScheme.error, style = MaterialTheme.typography.bodySmall)
            }
            Spacer(Modifier.height(16.dp))
        }
    }
}
