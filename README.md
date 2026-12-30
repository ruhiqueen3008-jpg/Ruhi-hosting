# GitHubNext — Native Android GitHub Client

A native Kotlin + Jetpack Compose Android client built around the **GitHub Git Data API** (`Blobs -> Trees -> Commit -> Ref`), hardened **Zip4j 2.12.0** archive extraction, **Eclipse JGit** URL repository import, **Tink AES-256-GCM** encrypted token storage, and **WorkManager** background upload queues.

## Core Implemented Features
1. **Authentication & Security:** GitHub Device Flow OAuth + Fine-Grained/Classic PAT + GitHub Enterprise Server host support; Tink AEAD + Android Keystore encrypted token vault (`TokenVault`); BiometricPrompt gate for destructive actions.
2. **Repository Management:** Offline-cached Repository Dashboard (Room), Create Repository (with README, `.gitignore`, SPDX license), Import Repository from any HTTPS Git URL via Eclipse JGit, Metadata/Visibility/Archive editor, and Multi-Guard Safe Delete (typed `owner/repo` + Biometric confirmation).
3. **ZIP Upload, Auto-Extract & Single Atomic Commit Engine:**
   - Hardened Zip4j 2.12.0 pre-scan (Zip-Slip protection, symlink blocking, zip-bomb ratio check, storage buffer check, AES-256/ZipCrypto `char[]` password zeroing).
   - Smart top-folder flattening ("Strip top directory") and junk exclusion (`__MACOSX`, `.DS_Store`, `.git`, `node_modules`).
   - Empty-repository 409 auto-bootstrap via Contents API + backoff polling.
   - Local Git Blob SHA-1 deduplication against the remote recursive tree.
   - Zero-OOM streaming Base64 blob uploads (`StreamingBase64BlobRequestBody`) governed by a secondary-rate-limit-aware `TokenBucketPacer`.
   - Chunked 500-entry `POST /git/trees` assembly, single `POST /git/commits`, and `PATCH /git/refs` with 422 non-fast-forward replay.
   - Room-backed resumable upload queue executed by `BulkUploadWorker` (`@HiltWorker`).
4. **File Explorer & Bulk Operations:** Breadcrumb navigation, multi-select **Single-Commit Bulk File & Folder Deletion** (recursive leaf-blob `sha: null`), single/multi-file SAF uploads, New File creator, and full repository ZIP backup.
5. **Code Editor & Git Tools:** Monospace line-numbered editor with coding symbol accessory toolbar, Room auto-saved drafts, GraphQL `createCommitOnBranch` verified-commit fast-path, Branch Manager (switch/create/delete), and Commit History with verified badges.
6. **Material 3 Theme & Pro Mode:** Dark (GitHub Dark Dimmed), True AMOLED Black, Light, and Material You Dynamic Color; Beginner vs. Pro Mode toggle with live REST + GraphQL API Rate-Limit HUD.

## Building the APK

### Option A: Automated Build via GitHub Actions (Recommended)
1. Push this project to a GitHub repository.
2. Open the **Actions** tab and run **Build GitHubNext Debug & Release APK** (or push to `main`).
3. Download **GitHubNext-Debug-APK** from the workflow artifacts.
4. For signed release builds, add repository secrets: `ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASSWORD`, `SIGNING_KEY_ALIAS`, `SIGNING_KEY_PASSWORD`, and optionally `GITHUB_OAUTH_CLIENT_ID`.

### Option B: Local Build in Android Studio / CLI
- **Requirements:** JDK 21, Gradle 9.6.0, Android SDK Platform 37 (compileSdk 37, targetSdk 36, minSdk 26).
- Open the `GitHubNext` folder in Android Studio (2026.2+ / Rabbit) and let Gradle sync.
- Run from terminal:
  ```bash
  gradle testDebugUnitTest assembleDebug
  ```
- Output APK: `app/build/outputs/apk/debug/app-debug.apk`.
