#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ═══════════════════════════════════════════════════════════════════════════════
# ██████╗ ██╗   ██╗██╗  ██╗██╗    ██╗  ██╗    ██╗  ██╗ ██████╗ ███████╗████████╗
# ██╔══██╗██║   ██║██║  ██║██║    ╚██╗██╔╝    ██║  ██║██╔═══██╗██╔════╝╚══██╔══╝
# ██████╔╝██║   ██║███████║██║     ╚███╔╝     ███████║██║   ██║███████╗   ██║
# ██╔══██╗██║   ██║██╔══██║██║     ██╔██╗     ██╔══██║██║   ██║╚════██║   ██║
# ██║  ██║╚██████╔╝██║  ██║██║    ██╔╝ ██╗    ██║  ██║╚██████╔╝███████║   ██║
# ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝    ╚═╝  ╚═╝    ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝
#
#                    R U H I   X   H O S T I N G   ·   v5.0.0
#                 GOD-TIER SINGLE-FILE TELEGRAM VPS HOSTING PANEL
# ═══════════════════════════════════════════════════════════════════════════════
#
# ┌─────────────────────────────────────────────────────────────────────────────┐
# │                         SECTION 01 — MASTER MANIFEST                        │
# │  THIS MANIFEST IS FROZEN. EVERY LATER SECTION MUST OBEY THESE EXACT NAMES.  │
# │  No renaming. No inventing. No duplicates. One source of truth.             │
# └─────────────────────────────────────────────────────────────────────────────┘
#
# ── M1. FILE LAYOUT (67 sections, one file, no local imports) ────────────────
#   01 Manifest + imports                 35 TerminalSession
#   02 Config block                       36 CodeEditor + DiffEngine
#   03 Feature/command registries         37 SearchEngine
#   04 Fonts / Emoji / UI                 38 AnalyticsEngine
#   05 esc + safe_* + Paginator           39 UptimeTracker
#   06 i18n tables + t()                  40 NotificationService
#   07 SecretVault                        41 Broadcaster
#   08 Logging setup + rotation           42 WebDashboard
#   09 DB schema DDL                      43 Decorators / error handler
#   10 DatabaseManager core               44 MenuBuilder + Keyboard
#   11 DB users & RBAC                    45 Main menu handlers
#   12 DB projects & shares               46 Deploy console
#   13 DB logs & audit                    47 Projects UI
#   14 DB notif/tasks/backups/quotas      48 File manager UI
#   15 Dataclasses & enums                49 Logs UI
#   16 PermissionEngine                   50 Terminal UI
#   17 RateLimiter                        51 Backup UI
#   18 CallbackRegistry                   52 Git UI
#   19 SystemMonitor                      53 Vault UI
#   20 MetricsRenderer                    54 Scheduler UI
#   21 FileManager                        55 Analytics UI
#   22 safe_extract + ArchiveTools        56 Settings UI
#   23 ProcessInfo                        57 Admin panel
#   24 ProcessManager                     58 Notifications UI
#   25 VenvManager                        59 Upload handlers
#   26 DependencyManager                  60 Confirm + pagination
#   27 AutoHealEngine                     61 Quick commands
#   28 PortManager                        62 THE single callback router
#   29 Watchdog + CircuitBreaker          63 JobQueue + post_init/shutdown
#   30 LiveLogStreamer                    64 Panic + SelfUpdater
#   31 BackupManager                      65 VpsToolkit
#   32 GitManager                         66 Preflight + build_application + main
#   33 TemplateGenerator                  67 Deployment notes
#   34 CronScheduler
#
# ── M2. DATABASE TABLES (exact names — never deviate) ────────────────────────
#   schema_version      users             user_prefs        projects
#   project_shares      deployment_logs   process_logs      file_operations
#   system_stats        notifications     scheduled_tasks   backups
#   audit_log           quotas            env_vault         uptime_events
#   git_repos           deploy_queue      health_probes     crash_reports
#   port_allocations    bot_config        rate_limit_hits   log_rotations
#
# ── M3. CORE CLASS NAMES (exact) ─────────────────────────────────────────────
#   Fonts  Emoji  UI  Paginator  I18n  SecretVault  DatabaseManager
#   ProjectStatus  ProjectType  Role  Perm  NotifType  TaskType  AuditAction
#   Project  UserRecord  QuotaSpec  CrashRecord  ProbeResult
#   PermissionEngine  RateLimiter  CallbackRegistry  SystemMonitor
#   MetricsRenderer  FileManager  ArchiveTools  ProcessInfo  ProcessManager
#   VenvManager  DependencyManager  AutoHealEngine  PortManager
#   CircuitBreaker  Watchdog  LiveLogStreamer  BackupManager  GitManager
#   TemplateGenerator  CronExpression  CronScheduler  TerminalSession
#   CodeEditor  DiffEngine  SearchEngine  AnalyticsEngine  UptimeTracker
#   NotificationService  Broadcaster  WebDashboard  MenuBuilder  Keyboard
#   SelfUpdater  VpsToolkit  BotState
#
# ── M4. GLOBAL SINGLETONS (exact) ────────────────────────────────────────────
#   log  cfg  db  vault  i18n  perms  limiter  cbreg  sysmon  metrics
#   files  archives  procs  venvs  deps  healer  ports  watchdog  streamer
#   backups  gitmgr  templates  cron  terminals  editor  differ  search
#   analytics  uptime  notifier  caster  dashboard  menu  keys  updater
#   vps  state
#
# ── M5. CALLBACK PREFIXES (class CB, "<prefix>:<token>" ≤64 bytes) ───────────
#   nav   menu navigation      prj   project actions     dep   deploy console
#   fil   file manager         log   logs viewer         trm   terminal
#   bak   backup manager       git   git manager         env   vault/env
#   sch   scheduler/cron       ana   analytics           set   settings
#   adm   admin panel          ntf   notifications       upl   upload flow
#   cnf   confirmations        pag   pagination          qta   quotas
#   shr   sharing/RBAC         tpl   templates           edt   code editor
#   sys   system/health        pnc   panic/maintenance   nop   no-op
#
# ── M6. COMMANDS (all registered in COMMAND_REGISTRY, Section 03) ────────────
#   /start /help /menu /health /vpsinfo /status /deploy /stop /restart
#   /logs /grep /files /upload /new /clone /pull /projects /delete
#   /env /setenv /delenv /exportenv /terminal /run /backup /restore
#   /schedule /tasks /analytics /uptime /search /notifications /settings
#   /lang /admin /adduser /deluser /ban /unban /users /broadcast /stats
#   /quota /share /unshare /audit /panic /unpanic /selfupdate /reloadconfig
#   /dashboard /cancel /id /ping
#
# ── M7. INVARIANTS ───────────────────────────────────────────────────────────
#   I1  Exactly ONE callback router: `callback_router` (Section 62).
#   I2  Exactly ONE `build_application()` and ONE `main()` (Section 66).
#   I3  Every blocking call is wrapped in `await asyncio.to_thread(...)`.
#   I4  Every interpolated value passes through `esc()`.
#   I5  Every outbound message goes through safe_send/safe_edit/safe_reply.
#   I6  Every callback_data payload > 40 bytes goes through `cbreg.put()`.
#   I7  No bare `except Exception: pass` — always log with context.
#   I8  Children are spawned with start_new_session=True and killed by pgid.
#   I9  Every destructive action requires a `cnf:` confirmation screen.
#   I10 No user-facing literal strings outside the I18n tables.
# ═══════════════════════════════════════════════════════════════════════════════

from __future__ import annotations

# ── Standard library ─────────────────────────────────────────────────────────
import ast
import asyncio
import base64
import csv
import difflib
import fnmatch
import functools
import gzip
import hashlib
import hmac
import html as _html
import io
import json
import logging
import logging.handlers
import math
import os
import platform
import re
import secrets
import shlex
import shutil
import signal
import socket
import sqlite3
import stat
import string
import subprocess
import sys
import tarfile
import tempfile
import textwrap
import threading
import time
import traceback
import uuid
import zipfile
from collections import defaultdict, deque, OrderedDict
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing, contextmanager, suppress
from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta, timezone
from enum import Enum, IntFlag, auto
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import (
    Any,
    Awaitable,
    Callable,
    Dict,
    Iterable,
    List,
    Optional,
    Sequence,
    Set,
    Tuple,
    Union,
)

# ── Hard dependency guard (fail loud, fail early, tell the user the fix) ─────
_MISSING: List[Tuple[str, str]] = []

try:
    import psutil  # type: ignore
except ImportError:  # pragma: no cover - environment guard
    psutil = None  # type: ignore
    _MISSING.append(("psutil", "pip install psutil"))

try:
    import telegram  # type: ignore
    from telegram import (
        BotCommand,
        BotCommandScopeChat,
        CallbackQuery,
        Document,
        InlineKeyboardButton,
        InlineKeyboardMarkup,
        InputFile,
        Message,
        Update,
        User,
    )
    from telegram.constants import ChatAction, ParseMode
    from telegram.error import (
        BadRequest,
        Forbidden,
        NetworkError,
        RetryAfter,
        TelegramError,
        TimedOut,
    )
    from telegram.ext import (
        AIORateLimiter,
        Application,
        ApplicationBuilder,
        CallbackQueryHandler,
        CommandHandler,
        ContextTypes,
        Defaults,
        JobQueue,
        MessageHandler,
        filters,
    )
except ImportError:  # pragma: no cover - environment guard
    telegram = None  # type: ignore
    _MISSING.append(("python-telegram-bot", 'pip install "python-telegram-bot[job-queue,rate-limiter]>=21.0"'))

# ── Soft dependency: real AES for the secret vault (fallback exists) ─────────
try:
    from cryptography.hazmat.primitives import hashes as _crypto_hashes  # type: ignore
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM  # type: ignore
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC  # type: ignore

    HAS_CRYPTOGRAPHY = True
except ImportError:  # pragma: no cover - optional
    AESGCM = None  # type: ignore
    PBKDF2HMAC = None  # type: ignore
    _crypto_hashes = None  # type: ignore
    HAS_CRYPTOGRAPHY = False


def _abort_missing_dependencies() -> None:
    """Print a human-readable install sheet and exit if a hard dep is absent."""
    if not _MISSING:
        return
    sys.stderr.write("\n" + "=" * 70 + "\n")
    sys.stderr.write(" RUHI X HOSTING — MISSING REQUIRED PACKAGES\n")
    sys.stderr.write("=" * 70 + "\n")
    for name, fix in _MISSING:
        sys.stderr.write(f"  [X] {name:<24} ->  {fix}\n")
    sys.stderr.write("-" * 70 + "\n")
    sys.stderr.write("  One-shot fix:\n")
    sys.stderr.write('    pip install --upgrade "python-telegram-bot[job-queue,'
                     'rate-limiter]>=21.0" psutil cryptography\n')
    sys.stderr.write("=" * 70 + "\n\n")
    sys.exit(1)


_abort_missing_dependencies()

if sys.version_info < (3, 10):  # pragma: no cover - environment guard
    sys.stderr.write(
        f"RUHI X HOSTING requires Python 3.10+. Detected {platform.python_version()}.\n"
    )
    sys.exit(1)

# ── Bootstrap logger. Section 08 reconfigures handlers/rotation properly. ────
logging.basicConfig(
    format="%(asctime)s │ %(name)-16s │ %(levelname)-8s │ %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    level=logging.INFO,
    stream=sys.stdout,
)
log: logging.Logger = logging.getLogger("RUHI")


# ┌─────────────────────────────────────────────────────────────────────────────┐
# │                    SECTION 02 — CONFIGURATION (EDIT HERE ONLY)              │
# └─────────────────────────────────────────────────────────────────────────────┘

# ═════════════════════════════════════════════════════════════════════════════
#  ★★★  THE ONLY BLOCK YOU EVER NEED TO EDIT  ★★★
#  Every value below can also be overridden by an environment variable of the
#  same name, or by a `ruhi_config.json` file placed next to this script.
#  Precedence:  ruhi_config.json  >  environment variable  >  literal below.
# ═════════════════════════════════════════════════════════════════════════════

# ── Identity ──────────────────────────────────────────────────────────────────
BOT_TOKEN = "8779843845:AAGZrFocG9TnZi2NLZurxXtL1TY77w94CLU"      # ← from @BotFather
OWNER_ID = 8128852482                                # ← your numeric Telegram user id
OWNER_USERNAME = "@RUHI_VIG_QNR"           # ← shown in UI footers only
BOT_NAME = "RUHI X HOSTING"
BOT_VERSION = "5.0.0"
BOT_BUILD = "GOD-TIER"
BOT_CODENAME = "obsidian"

# ── Filesystem layout ─────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).parent.resolve()
DATA_DIR = BASE_DIR / "ruhi_data"
PROJECTS_DIR = DATA_DIR / "projects"
UPLOADS_DIR = DATA_DIR / "uploads"
LOGS_DIR = DATA_DIR / "logs"
BACKUPS_DIR = DATA_DIR / "backups"
TEMP_DIR = DATA_DIR / "temp"
SNAPSHOT_DIR = DATA_DIR / "snapshots"
EXPORT_DIR = DATA_DIR / "exports"
DATABASE_PATH = DATA_DIR / "ruhi_hosting.db"
BOT_LOG_PATH = LOGS_DIR / "ruhi_bot.log"
CONFIG_JSON_PATH = BASE_DIR / "ruhi_config.json"
VAULT_KEY_PATH = DATA_DIR / ".vault_key"
PID_FILE_PATH = DATA_DIR / "ruhi.pid"

# ── Upload / project limits ───────────────────────────────────────────────────
MAX_UPLOAD_SIZE_MB = 50
MAX_PROJECTS_PER_USER = 25
MAX_PROJECTS_GLOBAL = 300
MAX_FILE_LIST = 40
MAX_LOG_LINES = 400
MAX_LOG_BUFFER = 800
MAX_READ_FILE_BYTES = 200 * 1024
MAX_EDIT_FILE_BYTES = 400 * 1024
MAX_ARCHIVE_MEMBERS = 8000
MAX_ARCHIVE_UNCOMPRESSED_MB = 400
MAX_ARCHIVE_RATIO = 120  # zip-bomb guard: uncompressed/compressed

# ── Timings (seconds) ─────────────────────────────────────────────────────────
PROCESS_START_GRACE = 3
PROCESS_STOP_GRACE = 10
PROCESS_KILL_GRACE = 5
HEALTH_SNAPSHOT_INTERVAL = 60
WATCHDOG_INTERVAL = 15
LOG_STREAM_INTERVAL = 3
LOG_FLUSH_INTERVAL = 2.0
LOG_FLUSH_BATCH = 40
CRON_TICK_INTERVAL = 20
PROBE_INTERVAL = 45
SESSION_TIMEOUT = 3600
CALLBACK_TOKEN_TTL = 6 * 3600
TERMINAL_TIMEOUT = 60
PIP_TIMEOUT = 600
GIT_TIMEOUT = 300
VENV_TIMEOUT = 300
JAVA_COMPILE_TIMEOUT = 180

# ── Watchdog / circuit breaker ────────────────────────────────────────────────
AUTO_RESTART_DEFAULT = True
MAX_RESTARTS_DEFAULT = 5
CRASH_WINDOW_SECONDS = 600
CRASH_THRESHOLD = 5
BACKOFF_BASE = 1.0
BACKOFF_MAX = 60.0
BREAKER_COOLDOWN = 900

# ── Quotas (defaults; per-user overrides live in the `quotas` table) ──────────
QUOTA_RAM_MB_DEFAULT = 512
QUOTA_CPU_PERCENT_DEFAULT = 90.0
QUOTA_DISK_MB_DEFAULT = 2048
QUOTA_PROCS_DEFAULT = 10
QUOTA_SOFT_WARN_RATIO = 0.85
QUOTA_ENFORCE = True

# ── Rate limiting / anti-flood ────────────────────────────────────────────────
RATE_LIMIT_ENABLED = True
RATE_MAX_ACTIONS = 20
RATE_WINDOW_SECONDS = 10
RATE_BURST_ALLOWANCE = 6
RATE_COOLDOWN_SECONDS = 25
RATE_EXEMPT_OWNER = True

# ── Deploy queue ──────────────────────────────────────────────────────────────
DEPLOY_MAX_CONCURRENT = 3
DEPLOY_QUEUE_MAX = 50

# ── Ports ─────────────────────────────────────────────────────────────────────
PORT_RANGE_START = 20000
PORT_RANGE_END = 20500

# ── Web dashboard ─────────────────────────────────────────────────────────────
DASHBOARD_ENABLED = False
DASHBOARD_HOST = "127.0.0.1"
DASHBOARD_PORT = 8787
DASHBOARD_TOKEN = ""          # blank -> auto-generated at first boot
DASHBOARD_REFRESH_SECONDS = 10

# ── Backups ───────────────────────────────────────────────────────────────────
BACKUP_KEEP_PER_PROJECT = 8
BACKUP_AUTO_ENABLED = True
BACKUP_AUTO_HOUR = 4          # local hour for the nightly job
BACKUP_COMPRESSION = "gz"     # "gz" | "bz2" | "none"

# ── Log rotation ──────────────────────────────────────────────────────────────
LOG_ROTATE_MB = 10
LOG_ROTATE_KEEP = 5
LOG_RETENTION_DAYS = 14
BOT_LOG_ROTATE_MB = 8
BOT_LOG_KEEP = 4

# ── Behaviour toggles ─────────────────────────────────────────────────────────
DEFAULT_LANGUAGE = "en"       # "en" | "hi" (Hinglish)
USE_VENV = True
AUTO_INSTALL_DEPS = True
AUTO_HEAL_ENABLED = True
TERMINAL_ENABLED = True
TERMINAL_OWNER_ONLY = True
GIT_ENABLED = True
SELF_UPDATE_ENABLED = True
ALLOW_LOOSE_FILE_UPLOAD = True
NOTIFY_DIGEST_DEFAULT = False
QUIET_HOURS_DEFAULT = ""      # e.g. "23:00-07:00"
TIMEZONE_OFFSET_MINUTES = 330  # IST by default; used for display formatting

# ── Command hard-blocklist for the terminal executor ──────────────────────────
TERMINAL_BLOCKED_PATTERNS = (
    r"\brm\s+-rf\s+/(?:\s|$)",
    r"\bmkfs(\.|\s)",
    r"\bdd\s+if=.*of=/dev/",
    r":\(\)\s*\{.*\};\s*:",     # fork bomb
    r"\bshutdown\b",
    r"\breboot\b",
    r"\bhalt\b",
    r"\binit\s+0\b",
    r">\s*/dev/sd[a-z]",
    r"\bchmod\s+-R\s+000\s+/",
    r"\buserdel\b",
    r"\bpasswd\b",
)

# ── Supported runtimes ────────────────────────────────────────────────────────
SUPPORTED_MAIN_FILES: Dict[str, List[str]] = {
    "python": [
        "main.py", "bot.py", "app.py", "run.py", "server.py", "index.py",
        "start.py", "launch.py", "manage.py", "hosting.py", "__main__.py",
    ],
    "nodejs": [
        "index.js", "app.js", "server.js", "main.js", "bot.js", "start.js",
        "run.js", "index.mjs", "index.cjs",
    ],
    "java": ["Main.java", "App.java", "Server.java", "Application.java", "Bot.java"],
    "go": ["main.go"],
    "php": ["index.php", "app.php"],
    "ruby": ["main.rb", "app.rb", "bot.rb"],
    "bash": ["start.sh", "run.sh", "main.sh", "entrypoint.sh"],
}

RUNTIME_COMMANDS: Dict[str, str] = {
    "python": "python3",
    "nodejs": "node",
    "java": "java",
    "go": "go",
    "php": "php",
    "ruby": "ruby",
    "bash": "bash",
}

RUNTIME_VERSION_FLAGS: Dict[str, List[str]] = {
    "python": ["--version"],
    "nodejs": ["--version"],
    "java": ["-version"],
    "go": ["version"],
    "php": ["--version"],
    "ruby": ["--version"],
    "bash": ["--version"],
}

SUPPORTED_ARCHIVES: Tuple[str, ...] = (
    ".zip", ".tar", ".tar.gz", ".tgz", ".tar.bz2", ".tbz2", ".tar.xz", ".txz",
)

LOOSE_UPLOAD_EXTENSIONS: Tuple[str, ...] = (
    ".py", ".js", ".mjs", ".cjs", ".json", ".txt", ".env", ".yml", ".yaml",
    ".toml", ".ini", ".cfg", ".md", ".sh", ".sql", ".html", ".css", ".ts",
    ".java", ".go", ".rb", ".php", ".xml", ".csv",
)

BLOCKED_UPLOAD_EXTENSIONS: Tuple[str, ...] = (
    ".exe", ".dll", ".so.bak", ".msi", ".bat", ".cmd", ".scr", ".com",
)


# ── Missing config constants (auto-patched) ───────────────────────────────────

# Cache TTLs
USER_CACHE_TTL:            int   = 300        # seconds
PREF_CACHE_TTL:            int   = 600
INTERPRETER_CACHE_TTL:     int   = 900
QUOTA_STORAGE_CACHE_TTL:   int   = 120

# Project caps per role
MAX_PROJECTS_OWNER:   int = 999
MAX_PROJECTS_ADMIN:   int = 100
MAX_PROJECTS_PREMIUM: int = 50

# Quota defaults (per user, per day / per run)
QUOTA_STORAGE_MB:     int   = 2048
QUOTA_RUNTIME_MIN:    int   = 1440
QUOTA_DEPLOYS_DAY:    int   = 50
QUOTA_PROCESSES:      int   = 10

# Directories skipped during project storage scans
STORAGE_SKIP_DIRS: frozenset = frozenset({
    ".git", "__pycache__", "node_modules", ".venv", "venv",
    "env", ".env", ".mypy_cache", ".pytest_cache", ".ruff_cache",
    "dist", "build", ".eggs", "*.egg-info",
})

# Notification queue / pacing
NOTIF_QUEUE_SIZE:     int   = 256
NOTIF_SEND_INTERVAL:  float = 1.5   # seconds between sends
DEPLOY_WORKERS:       int   = 3     # number of concurrent deploy worker coroutines

# Auto-ban
AUTO_BAN_WARN_THRESHOLD: int = 3

# Rate-limiting knobs
RATE_BLOCK_SECONDS:          int   = 60
RATE_BLOCK_MAX_MULTIPLIER:   int   = 8
RATE_CALLBACKS_PER_MIN:      int   = 60
RATE_COMMANDS_PER_MIN:       int   = 30
RATE_DEPLOYS_PER_MIN:        int   = 5
RATE_HEAVY_PER_MIN:          int   = 10
RATE_MESSAGES_PER_MIN:       int   = 40
RATE_TERMINAL_PER_MIN:       int   = 20
RATE_UPLOADS_PER_HOUR:       int   = 30
RATE_WARN_THRESHOLD:         float = 0.8
RATE_IDLE_EVICT_SECONDS:     int   = 3600
RATE_GLOBAL_PER_SEC:         float = 20.0
RATE_EXEMPT_USERS:           set   = set()   # type: ignore[type-arg]

# Process lifecycle
STOP_TIMEOUT:                    float = 10.0
KILL_TIMEOUT:                    float = 5.0
STARTUP_GRACE:                   float = 3.0
VERIFY_DELAY:                    float = 2.0
RESTART_BACKOFF_BASE:            float = 1.0
RESTART_BACKOFF_MAX:             float = 60.0
RESTART_SETTLE_DELAY:            float = 3.0
RESTART_COUNTER_RESET_SECONDS:   int   = 600
RESTART_ORPHANS_ON_BOOT:         bool  = True
WATCHDOG_ENABLED:                bool  = True

# Resource monitoring / hard-kill
RESOURCE_KILL_ENABLED:    bool  = False
MEM_KILL_MB:              int   = 1024
RESOURCE_SAMPLE_INTERVAL: float = 30.0
RESOURCE_ALERT_COOLDOWN:  float = 300.0
CPU_ALERT_PERCENT:        float = 90.0
DISK_ALERT_PERCENT:       float = 90.0

# File-manager limits
MAX_DOWNLOAD_BYTES:  int = 20 * 1024 * 1024
MAX_EDIT_SIZE_BYTES: int = 400 * 1024
HASH_MAX_BYTES:      int = 50 * 1024 * 1024
MAX_FILENAME_LENGTH: int = 255
FILE_LIST_HARD_LIMIT: int = 200
PROTECTED_PATHS:     tuple = ("ruhi_data",)
PROTECTED_FILENAMES: tuple = ("ruhi_hosting.db", ".vault_key", ".ruhi_edits")
BLOCKED_EXTENSIONS:  tuple = (
    ".exe", ".dll", ".so.bak", ".msi", ".bat", ".cmd", ".scr", ".com",
)
EDIT_HISTORY_DIRNAME:  str = ".ruhi_edits"
EDIT_HISTORY_KEEP_DAYS: int = 7

# Archive / extraction safety
ARCHIVE_MAX_MEMBERS:       int = 8000
ARCHIVE_MAX_MEMBER_BYTES:  int = 100 * 1024 * 1024
ARCHIVE_MAX_UNPACKED_BYTES: int = 400 * 1024 * 1024
ARCHIVE_CHUNK_BYTES:       int = 256 * 1024

# Dependency installer
INSTALL_TIMEOUT:          float = 600.0
INSTALL_MAX_OUTPUT_BYTES: int   = 256 * 1024
DEPS_MAX_FILE_BYTES:      int   = 1_048_576
DEPS_MAX_SCAN_FILES:      int   = 50
PIP_INDEX_URL:            str   = ""   # blank → system default

# Runtime auto-detection
DETECT_MAX_FILES:             int   = 200
DETECT_MAX_DEPTH:             int   = 4
DETECT_CONTENT_SCAN_LIMIT:    int   = 20
DETECT_CONTENT_MAX_BYTES:     int   = 8192
DETECT_CONFIDENCE_THRESHOLD:  float = 0.6

# AutoHeal engine
AUTO_HEAL_MAX_ATTEMPTS: int   = 3
HEAL_TICK_INTERVAL:     float = 30.0
HEAL_WAIT_DELAY:        float = 5.0
HEAL_LOG_LINES:         int   = 50

# Venv manager
VENV_DIRNAME:               str  = ".venv"
VENV_AUTO_CREATE:           bool = True
VENV_CREATE_TIMEOUT:        float = 300.0
VENV_SYSTEM_SITE_PACKAGES:  bool = False

# Log streaming
LOG_RING_LINES:         int   = 800
LOG_STREAM_QUEUE:       int   = 50
LOG_TAIL_MAX_BYTES:     int   = 65_536
LOG_LINE_MAX_BYTES:     int   = 4096
LOG_DB_QUEUE_MAX:       int   = 200
LOG_DB_FLUSH_INTERVAL:  float = 2.0
LOG_FSYNC_EVERY_BYTES:  int   = 1_048_576
PROJECT_LOG_MAX_BYTES:  int   = 10 * 1024 * 1024

# Backup extended config
BACKUP_DIR = BACKUPS_DIR    # alias so cfg.BACKUP_DIR works
MAX_BACKUPS_PER_PROJECT: int   = 8
MAX_BACKUP_BYTES:        int   = 500 * 1024 * 1024
BACKUP_INCLUDE_VENV:     bool  = False
BACKUP_RETENTION_DAYS:   int   = 30
AUTO_BACKUP_ENABLED:     bool  = True
AUTO_BACKUP_DEFAULT:     bool  = False
AUTO_BACKUP_INTERVAL:    int   = 86_400
AUTO_BACKUP_MIN_AGE:     int   = 3_600
AUTO_BACKUP_MAX_PROJECTS: int  = 50
AUTO_BACKUP_STAGGER:     int   = 30
ALLOW_CROSS_RESTORE:     bool  = False

# Scheduler
SCHEDULER_ENABLED:        bool  = True
SCHEDULE_TICK_INTERVAL:   float = 20.0
SCHEDULE_BATCH_LIMIT:     int   = 10
SCHEDULE_FAIL_DISABLE:    bool  = True
CRON_SEARCH_LIMIT_MINUTES: int  = 525_600

# Maintenance
MAINTENANCE_INTERVAL:      float = 3600.0
MAINTENANCE_STARTUP_DELAY: float = 60.0
ALLOWLIST_ONLY:            bool  = False

# Ports
PORT_BLACKLIST:    tuple = (22, 80, 443, 3306, 5432, 6379, 8787)
PORT_WAIT_TIMEOUT: float = 5.0

# Health probes
HEALTH_CHECK_ENABLED:     bool  = True
HEALTH_CHECK_INTERVAL:    float = 45.0
HEALTH_CONCURRENCY:       int   = 4
HEALTH_FAIL_THRESHOLD:    int   = 3
HEALTH_RESTART_THRESHOLD: int   = 5
HEALTH_AUTO_RESTART:      bool  = True
HEALTH_HTTP_TIMEOUT:      float = 8.0
HEALTH_TCP_TIMEOUT:       float = 5.0
HEALTH_BODY_MAX_BYTES:    int   = 4096
HEALTH_ALERT_COOLDOWN:    float = 300.0
HEALTH_URL_ALLOWLIST:     tuple = ()

# Audit log
AUDIT_RETENTION_DAYS: int = 90

# DB maintenance
VACUUM_THRESHOLD_BYTES: int = 10 * 1024 * 1024
TEMP_RETENTION_DAYS:    int = 3

# Search engine
SEARCH_MAX_FILES:      int = 500
SEARCH_MAX_FILE_BYTES: int = 524_288

# Env vault
ENV_BLOCKLIST: tuple = ("PATH", "HOME", "USER", "SHELL", "LANG", "TERM")

# Version / self-update
VERSION:              str   = BOT_VERSION
VERSION_PROBE_TIMEOUT: float = 15.0

# ─────────────────────────────────────────────────────────────────────────────
# ── Seed allow-list (owner is always allowed regardless) ──────────────────────
ALLOWED_USERS: Set[int] = set()

# ═════════════════════════════════════════════════════════════════════════════
#  END OF USER-EDITABLE BLOCK — do not edit below unless you know why.
# ═════════════════════════════════════════════════════════════════════════════

#: Names that may be overridden from env / ruhi_config.json, with their caster.
_OVERRIDABLE: Dict[str, Callable[[str], Any]] = {
    "BOT_TOKEN": str,
    "OWNER_ID": int,
    "OWNER_USERNAME": str,
    "BOT_NAME": str,
    "DEFAULT_LANGUAGE": str,
    "MAX_UPLOAD_SIZE_MB": int,
    "MAX_PROJECTS_PER_USER": int,
    "MAX_PROJECTS_GLOBAL": int,
    "DASHBOARD_ENABLED": lambda v: str(v).strip().lower() in ("1", "true", "yes", "on"),
    "DASHBOARD_HOST": str,
    "DASHBOARD_PORT": int,
    "DASHBOARD_TOKEN": str,
    "USE_VENV": lambda v: str(v).strip().lower() in ("1", "true", "yes", "on"),
    "AUTO_INSTALL_DEPS": lambda v: str(v).strip().lower() in ("1", "true", "yes", "on"),
    "AUTO_HEAL_ENABLED": lambda v: str(v).strip().lower() in ("1", "true", "yes", "on"),
    "TERMINAL_ENABLED": lambda v: str(v).strip().lower() in ("1", "true", "yes", "on"),
    "GIT_ENABLED": lambda v: str(v).strip().lower() in ("1", "true", "yes", "on"),
    "SELF_UPDATE_ENABLED": lambda v: str(v).strip().lower() in ("1", "true", "yes", "on"),
    "RATE_LIMIT_ENABLED": lambda v: str(v).strip().lower() in ("1", "true", "yes", "on"),
    "QUOTA_ENFORCE": lambda v: str(v).strip().lower() in ("1", "true", "yes", "on"),
    "TIMEZONE_OFFSET_MINUTES": int,
    "BACKUP_AUTO_ENABLED": lambda v: str(v).strip().lower() in ("1", "true", "yes", "on"),
    "BACKUP_AUTO_HOUR": int,
    "LOG_RETENTION_DAYS": int,
    "DEPLOY_MAX_CONCURRENT": int,
    "PORT_RANGE_START": int,
    "PORT_RANGE_END": int,
}


class BotState:
    """
    Mutable runtime state shared by every subsystem.

    Anything that can change while the bot is running lives here, never in a
    module-level global that handlers mutate ad hoc. One object, one truth.
    """

    __slots__ = (
        "started_at",
        "maintenance",
        "maintenance_reason",
        "shutting_down",
        "restart_requested",
        "updates_handled",
        "callbacks_handled",
        "commands_handled",
        "errors_seen",
        "deploys_total",
        "last_error",
        "last_error_at",
        "boot_warnings",
        "dashboard_token",
        "application",
        "loop",
    )

    def __init__(self) -> None:
        self.started_at: float = time.time()
        self.maintenance: bool = False
        self.maintenance_reason: str = ""
        self.shutting_down: bool = False
        self.restart_requested: bool = False
        self.updates_handled: int = 0
        self.callbacks_handled: int = 0
        self.commands_handled: int = 0
        self.errors_seen: int = 0
        self.deploys_total: int = 0
        self.last_error: str = ""
        self.last_error_at: float = 0.0
        self.boot_warnings: List[str] = []
        self.dashboard_token: str = ""
        self.application: Optional["Application"] = None
        self.loop: Optional[asyncio.AbstractEventLoop] = None

    @property
    def uptime(self) -> float:
        """Seconds since the bot process started."""
        return time.time() - self.started_at

    def note_warning(self, message: str) -> None:
        """Record a non-fatal boot/runtime warning shown in the admin panel."""
        if message not in self.boot_warnings:
            self.boot_warnings.append(message)
            log.warning("BOOT WARNING: %s", message)

    def note_error(self, message: str) -> None:
        """Record the most recent error for the admin diagnostics screen."""
        self.errors_seen += 1
        self.last_error = message[:1000]
        self.last_error_at = time.time()

    def snapshot(self) -> Dict[str, Any]:
        """Return a JSON-safe view of runtime counters."""
        return {
            "uptime": self.uptime,
            "maintenance": self.maintenance,
            "maintenance_reason": self.maintenance_reason,
            "updates_handled": self.updates_handled,
            "callbacks_handled": self.callbacks_handled,
            "commands_handled": self.commands_handled,
            "errors_seen": self.errors_seen,
            "deploys_total": self.deploys_total,
            "last_error": self.last_error,
            "warnings": list(self.boot_warnings),
        }


state = BotState()


class _Config:
    """
    Thin accessor over the module-level configuration constants.

    Values are resolved once at import time (literal -> env -> json) and then
    exposed as attributes, so the rest of the file reads `cfg.MAX_UPLOAD_SIZE_MB`
    instead of touching globals. `reload()` re-reads the JSON file at runtime,
    which is what `/reloadconfig` calls.
    """

    def __init__(self) -> None:
        self._values: Dict[str, Any] = {}
        self._load()

    # -- internal ------------------------------------------------------------
    def _collect_literals(self) -> Dict[str, Any]:
        """Grab every UPPER_CASE module constant as the base layer."""
        module_globals = globals()
        out: Dict[str, Any] = {}
        for key, value in module_globals.items():
            if key.startswith("_"):
                continue
            if not key.isupper():
                continue
            if isinstance(value, (str, int, float, bool, Path, tuple, list, dict, set)):
                out[key] = value
        return out

    def _apply_env(self, target: Dict[str, Any]) -> None:
        """Overlay environment variables for whitelisted keys."""
        for key, caster in _OVERRIDABLE.items():
            raw = os.environ.get(key)
            if raw is None or raw == "":
                continue
            try:
                target[key] = caster(raw)
            except (TypeError, ValueError) as exc:
                log.warning("Ignoring bad env override %s=%r (%s)", key, raw, exc)

    def _apply_json(self, target: Dict[str, Any]) -> None:
        """Overlay ruhi_config.json for whitelisted keys."""
        if not CONFIG_JSON_PATH.exists():
            return
        try:
            data = json.loads(CONFIG_JSON_PATH.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            log.error("Could not read %s: %s", CONFIG_JSON_PATH, exc)
            state.note_warning(f"ruhi_config.json unreadable: {exc}")
            return
        if not isinstance(data, dict):
            state.note_warning("ruhi_config.json must contain a JSON object")
            return
        for key, value in data.items():
            caster = _OVERRIDABLE.get(key)
            if caster is None:
                log.debug("Ignoring non-overridable config key %s", key)
                continue
            try:
                target[key] = caster(value) if not isinstance(value, bool) else value
            except (TypeError, ValueError) as exc:
                log.warning("Ignoring bad json override %s=%r (%s)", key, value, exc)

    def _load(self) -> None:
        values = self._collect_literals()
        self._apply_env(values)
        self._apply_json(values)
        self._values = values

    # -- public --------------------------------------------------------------
    def reload(self) -> List[str]:
        """Re-read overrides at runtime. Returns the list of changed keys."""
        before = dict(self._values)
        self._load()
        changed = [
            key for key in self._values
            if before.get(key) != self._values.get(key)
        ]
        if changed:
            log.info("Config reloaded, changed keys: %s", ", ".join(sorted(changed)))
        return sorted(changed)

    def as_dict(self, redact: bool = True) -> Dict[str, Any]:
        """Export config as a JSON-safe dict, secrets redacted by default."""
        secret_keys = {"BOT_TOKEN", "DASHBOARD_TOKEN"}
        out: Dict[str, Any] = {}
        for key, value in sorted(self._values.items()):
            if redact and key in secret_keys:
                out[key] = "***REDACTED***"
                continue
            if isinstance(value, Path):
                out[key] = str(value)
            elif isinstance(value, (set, tuple)):
                out[key] = list(value)
            else:
                out[key] = value
        return out

    def __getattr__(self, item: str) -> Any:
        try:
            return self._values[item]
        except KeyError as exc:  # pragma: no cover - programming error
            raise AttributeError(f"Unknown config key: {item}") from exc

    def __contains__(self, item: str) -> bool:
        return item in self._values


cfg = _Config()


def ensure_directories() -> None:
    """Create the full data tree with owner-only permissions where sensible."""
    for directory in (
        DATA_DIR, PROJECTS_DIR, UPLOADS_DIR, LOGS_DIR,
        BACKUPS_DIR, TEMP_DIR, SNAPSHOT_DIR, EXPORT_DIR,
    ):
        try:
            directory.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            sys.stderr.write(f"FATAL: cannot create {directory}: {exc}\n")
            sys.exit(1)
    # Data dir holds the DB and the vault key: keep it private.
    with suppress(OSError):
        os.chmod(DATA_DIR, stat.S_IRWXU)


ensure_directories()


# ┌─────────────────────────────────────────────────────────────────────────────┐
# │            SECTION 03 — REGISTRIES (declared BEFORE any use)                │
# └─────────────────────────────────────────────────────────────────────────────┘
#
# Everything here is a plain constant table. Nothing in this section may call a
# function defined later. This is what kills the old `NameError` in main().

#: (key, emoji, english label) — rendered on the /about and admin screens.
FEATURE_LIST: Tuple[Tuple[str, str, str], ...] = (
    ("venv", "🧪", "Per-project virtualenv isolation"),
    ("autoheal", "🩺", "Auto-heal missing imports and reinstall"),
    ("git", "🐙", "Git clone / pull / branch deploy"),
    ("vault", "🔐", "Encrypted environment secret vault"),
    ("cron", "⏰", "Cron scheduler with real expression parser"),
    ("quota", "📏", "Per-user and per-project resource quotas"),
    ("breaker", "🚦", "Crash circuit breaker with reports"),
    ("uptime", "📶", "Uptime / SLA / MTTR tracking"),
    ("editor", "✏️", "In-chat code editor with syntax check"),
    ("diff", "🔬", "Unified diff against last snapshot"),
    ("loose", "📎", "Loose single-file uploads"),
    ("template", "🧩", "Project template generator"),
    ("queue", "🧵", "Bounded concurrent deploy queue"),
    ("grep", "🔎", "Log grep, level filter and rotation"),
    ("charts", "📈", "Sparkline metric charts"),
    ("rbac", "👥", "Project sharing with role-based access"),
    ("audit", "🧾", "Immutable audit trail with CSV export"),
    ("dashboard", "🌐", "Token-protected web dashboard"),
    ("probe", "❤️‍🩹", "HTTP health probes for web projects"),
    ("i18n", "🌍", "English + Hinglish interface"),
    ("panic", "🛑", "Panic / maintenance mode"),
    ("selfupdate", "🔄", "Self-update and hot config reload"),
    ("vps", "🖧", "VPS toolkit and systemd unit generator"),
    ("smartnotif", "🔔", "Digest, quiet hours, event subscriptions"),
    ("fullbackup", "💽", "Full bot backup and verified restore"),
)

#: Command registry: (command, handler_name, scope, i18n_key, owner_only)
#: scope ∈ {"core", "project", "files", "ops", "admin"}
COMMAND_REGISTRY: Tuple[Tuple[str, str, str, str, bool], ...] = (
    ("start",          "cmd_start",          "core",    "cmd.start",         False),
    ("help",           "cmd_help",           "core",    "cmd.help",          False),
    ("menu",           "cmd_menu",           "core",    "cmd.menu",          False),
    ("ping",           "cmd_ping",           "core",    "cmd.ping",          False),
    ("id",             "cmd_id",             "core",    "cmd.id",            False),
    ("cancel",         "cmd_cancel",         "core",    "cmd.cancel",        False),
    ("lang",           "cmd_lang",           "core",    "cmd.lang",          False),
    ("settings",       "cmd_settings",       "core",    "cmd.settings",      False),
    ("health",         "cmd_health",         "ops",     "cmd.health",        False),
    ("vpsinfo",        "cmd_vpsinfo",        "ops",     "cmd.vpsinfo",       False),
    ("status",         "cmd_status",         "ops",     "cmd.status",        False),
    ("analytics",      "cmd_analytics",      "ops",     "cmd.analytics",     False),
    ("uptime",         "cmd_uptime",         "ops",     "cmd.uptime",        False),
    ("dashboard",      "cmd_dashboard",      "ops",     "cmd.dashboard",     True),
    ("projects",       "cmd_projects",       "project", "cmd.projects",      False),
    ("deploy",         "cmd_deploy",         "project", "cmd.deploy",        False),
    ("stop",           "cmd_stop",           "project", "cmd.stop",          False),
    ("restart",        "cmd_restart",        "project", "cmd.restart",       False),
    ("delete",         "cmd_delete",         "project", "cmd.delete",        False),
    ("new",            "cmd_new",            "project", "cmd.new",           False),
    ("clone",          "cmd_clone",          "project", "cmd.clone",         False),
    ("pull",           "cmd_pull",           "project", "cmd.pull",          False),
    ("share",          "cmd_share",          "project", "cmd.share",         False),
    ("unshare",        "cmd_unshare",        "project", "cmd.unshare",       False),
    ("logs",           "cmd_logs",           "files",   "cmd.logs",          False),
    ("grep",           "cmd_grep",           "files",   "cmd.grep",          False),
    ("files",          "cmd_files",          "files",   "cmd.files",         False),
    ("upload",         "cmd_upload",         "files",   "cmd.upload",        False),
    ("search",         "cmd_search",         "files",   "cmd.search",        False),
    ("backup",         "cmd_backup",         "files",   "cmd.backup",        False),
    ("restore",        "cmd_restore",        "files",   "cmd.restore",       False),
    ("env",            "cmd_env",            "ops",     "cmd.env",           False),
    ("setenv",         "cmd_setenv",         "ops",     "cmd.setenv",        False),
    ("delenv",         "cmd_delenv",         "ops",     "cmd.delenv",        False),
    ("exportenv",      "cmd_exportenv",      "ops",     "cmd.exportenv",     False),
    ("schedule",       "cmd_schedule",       "ops",     "cmd.schedule",      False),
    ("tasks",          "cmd_tasks",          "ops",     "cmd.tasks",         False),
    ("notifications",  "cmd_notifications",  "core",    "cmd.notifications", False),
    ("terminal",       "cmd_terminal",       "admin",   "cmd.terminal",      True),
    ("run",            "cmd_run",            "admin",   "cmd.run",           True),
    ("admin",          "cmd_admin",          "admin",   "cmd.admin",         True),
    ("adduser",        "cmd_adduser",        "admin",   "cmd.adduser",       True),
    ("deluser",        "cmd_deluser",        "admin",   "cmd.deluser",       True),
    ("ban",            "cmd_ban",            "admin",   "cmd.ban",           True),
    ("unban",          "cmd_unban",          "admin",   "cmd.unban",         True),
    ("users",          "cmd_users",          "admin",   "cmd.users",         True),
    ("quota",          "cmd_quota",          "admin",   "cmd.quota",         True),
    ("broadcast",      "cmd_broadcast",      "admin",   "cmd.broadcast",     True),
    ("stats",          "cmd_stats",          "admin",   "cmd.stats",         True),
    ("audit",          "cmd_audit",          "admin",   "cmd.audit",         True),
    ("panic",          "cmd_panic",          "admin",   "cmd.panic",         True),
    ("unpanic",        "cmd_unpanic",        "admin",   "cmd.unpanic",       True),
    ("selfupdate",     "cmd_selfupdate",     "admin",   "cmd.selfupdate",    True),
    ("reloadconfig",   "cmd_reloadconfig",   "admin",   "cmd.reloadconfig",  True),
)

#: Quick aliases: (alias, target handler name)
QUICK_COMMANDS: Tuple[Tuple[str, str], ...] = (
    ("qd", "cmd_quick_deploy"),
    ("qs", "cmd_quick_stop"),
    ("qr", "cmd_quick_restart"),
    ("ql", "cmd_quick_logs"),
)

#: Commands visible in the Telegram command menu for ordinary users.
PUBLIC_COMMAND_SCOPES: Tuple[str, ...] = ("core", "project", "files", "ops")


class CB:
    """
    Frozen callback-data prefixes (manifest M5).

    Layout is always ``"<prefix>:<verb>:<token>"`` where *token* is either a
    short literal or a 6-char CallbackRegistry key. Total length is asserted
    below to stay under Telegram's 64-byte limit.
    """

    NAV = "nav"
    PRJ = "prj"
    DEP = "dep"
    FIL = "fil"
    LOG = "log"
    TRM = "trm"
    BAK = "bak"
    GIT = "git"
    ENV = "env"
    SCH = "sch"
    ANA = "ana"
    SET = "set"
    ADM = "adm"
    NTF = "ntf"
    UPL = "upl"
    CNF = "cnf"
    PAG = "pag"
    QTA = "qta"
    SHR = "shr"
    TPL = "tpl"
    EDT = "edt"
    SYS = "sys"
    PNC = "pnc"
    NOP = "nop"

    #: Every prefix the router must handle. Section 62 asserts full coverage.
    ALL: Tuple[str, ...] = (
        NAV, PRJ, DEP, FIL, LOG, TRM, BAK, GIT, ENV, SCH, ANA, SET,
        ADM, NTF, UPL, CNF, PAG, QTA, SHR, TPL, EDT, SYS, PNC, NOP,
    )

    @staticmethod
    def make(prefix: str, verb: str, token: str = "") -> str:
        """Build a callback_data string and guarantee it fits in 64 bytes."""
        raw = f"{prefix}:{verb}" if not token else f"{prefix}:{verb}:{token}"
        encoded = raw.encode("utf-8")
        if len(encoded) > 64:
            raise ValueError(
                f"callback_data too long ({len(encoded)}B): {raw!r} — use cbreg.put()"
            )
        return raw

    @staticmethod
    def parse(data: str) -> Tuple[str, str, str]:
        """Split callback_data into (prefix, verb, token); missing parts = ''."""
        parts = (data or "").split(":", 2)
        while len(parts) < 3:
            parts.append("")
        return parts[0], parts[1], parts[2]


#: Navigation menu ids used by MenuBuilder and the router.
MENU_IDS: Tuple[str, ...] = (
    "main", "deploy", "projects", "files", "logs", "terminal", "backup",
    "git", "env", "scheduler", "analytics", "settings", "admin",
    "notifications", "upload", "health", "about", "help", "templates",
    "quotas", "sharing", "vps", "database",
)

#: File-extension -> icon. Used by `file_icon()` (module-level, fixes B1).
FILE_ICONS: Dict[str, str] = {
    ".py": "🐍", ".pyc": "🐍", ".ipynb": "📓",
    ".js": "🟨", ".mjs": "🟨", ".cjs": "🟨", ".ts": "🔷", ".jsx": "⚛️", ".tsx": "⚛️",
    ".java": "☕", ".class": "☕", ".jar": "🫙",
    ".go": "🐹", ".rs": "🦀", ".rb": "💎", ".php": "🐘", ".c": "🇨", ".cpp": "🇨",
    ".h": "📐", ".cs": "🎯", ".swift": "🕊️", ".kt": "🟪",
    ".json": "🧾", ".yml": "⚙️", ".yaml": "⚙️", ".toml": "⚙️", ".ini": "⚙️",
    ".cfg": "⚙️", ".conf": "⚙️", ".env": "🔐",
    ".txt": "📄", ".md": "📝", ".rst": "📝", ".log": "📋", ".csv": "📊",
    ".html": "🌐", ".htm": "🌐", ".css": "🎨", ".scss": "🎨", ".xml": "📰",
    ".zip": "🗜️", ".tar": "🗜️", ".gz": "🗜️", ".bz2": "🗜️", ".xz": "🗜️", ".7z": "🗜️",
    ".png": "🖼️", ".jpg": "🖼️", ".jpeg": "🖼️", ".gif": "🖼️", ".svg": "🖼️",
    ".ico": "🖼️", ".webp": "🖼️",
    ".mp3": "🎵", ".wav": "🎵", ".ogg": "🎵", ".mp4": "🎬", ".mkv": "🎬",
    ".pdf": "📕", ".doc": "📘", ".docx": "📘", ".xls": "📗", ".xlsx": "📗",
    ".db": "🗄️", ".sqlite": "🗄️", ".sqlite3": "🗄️", ".sql": "🗄️",
    ".sh": "🐚", ".bash": "🐚", ".service": "🛠️", ".lock": "🔒",
    ".gitignore": "🙈", ".dockerignore": "🐳", ".dockerfile": "🐳",
}

#: Project status -> (emoji, i18n key).
STATUS_BADGES: Dict[str, Tuple[str, str]] = {
    "running":   ("🟢", "status.running"),
    "stopped":   ("⚪", "status.stopped"),
    "crashed":   ("🔴", "status.crashed"),
    "starting":  ("🟡", "status.starting"),
    "stopping":  ("🟠", "status.stopping"),
    "queued":    ("🔵", "status.queued"),
    "building":  ("🟣", "status.building"),
    "unhealthy": ("🟤", "status.unhealthy"),
    "breaker":   ("🚦", "status.breaker"),
    "unknown":   ("⚫", "status.unknown"),
}

#: Project-type -> (emoji, display name).
TYPE_BADGES: Dict[str, Tuple[str, str]] = {
    "python": ("🐍", "Python"),
    "nodejs": ("🟨", "Node.js"),
    "java":   ("☕", "Java"),
    "go":     ("🐹", "Go"),
    "php":    ("🐘", "PHP"),
    "ruby":   ("💎", "Ruby"),
    "bash":   ("🐚", "Shell"),
    "unknown": ("❔", "Unknown"),
}

#: Templates offered by TemplateGenerator (Section 33).
TEMPLATE_IDS: Tuple[Tuple[str, str, str], ...] = (
    ("tg_bot",    "🤖", "Telegram Bot (python-telegram-bot)"),
    ("flask_api", "🌶️", "Flask REST API"),
    ("fastapi",   "⚡", "FastAPI service"),
    ("discord",   "🎮", "Discord Bot (discord.py)"),
    ("worker",    "⚙️", "Background worker loop"),
    ("node_bot",  "🟨", "Node.js Telegram bot"),
    ("express",   "🚂", "Express web server"),
    ("blank",     "📄", "Blank project"),
)

#: Notification event keys — dict so code can do NOTIF_EVENTS["DEPLOY"].
NOTIF_EVENTS: Dict[str, str] = {
    "CRASH":    "notif.event.crash",
    "DEPLOY":   "notif.event.deploy",
    "STOP":     "notif.event.stop",
    "QUOTA":    "notif.event.quota",
    "BACKUP":   "notif.event.backup",
    "PROBE":    "notif.event.probe",
    "SYSTEM":   "notif.event.system",
    "SHARE":    "notif.event.share",
    "HEAL":     "notif.event.heal",
    "RESOURCE": "notif.event.resource",
    "DIGEST":   "notif.event.digest",
    "PREMIUM":  "notif.event.premium",
    "HEALTH":   "notif.event.health",
    "SCHEDULE": "notif.event.schedule",
}

#: Audit action keys — dict so code can do AUDIT_ACTIONS["DEPLOY_SUCCESS"].
AUDIT_ACTIONS: Dict[str, str] = {
    "LOGIN":              "login",
    "DEPLOY_SUCCESS":     "deploy",
    "DEPLOY_FAIL":        "deploy_fail",
    "DEPLOY_START":       "deploy_start",
    "STOP":               "stop",
    "RESTART":            "restart",
    "DELETE":             "delete",
    "PROJECT_CREATE":     "create",
    "PROJECT_RENAME":     "rename",
    "PROJECT_DELETE":     "project_delete",
    "PROJECT_CRASH":      "crash",
    "UPLOAD":             "upload",
    "DOWNLOAD":           "download",
    "EDIT":               "edit",
    "EXTRACT":            "extract",
    "BACKUP":             "backup",
    "BACKUP_CREATE":      "backup_create",
    "BACKUP_RESTORE":     "backup_restore",
    "BACKUP_DELETE":      "backup_delete",
    "RESTORE":            "restore",
    "ENV_SET":            "env_set",
    "ENV_DEL":            "env_del",
    "TERMINAL":           "terminal",
    "CLONE":              "clone",
    "PULL":               "pull",
    "SHARE_GRANT":        "share",
    "SHARE_REVOKE":       "unshare",
    "USER_BAN":           "ban",
    "USER_UNBAN":         "unban",
    "USER_WARN":          "warn",
    "ADD_USER":           "add_user",
    "USER_DELETE":        "del_user",
    "QUOTA_SET":          "quota_set",
    "PANIC":              "panic",
    "UNPANIC":            "unpanic",
    "SELFUPDATE":         "selfupdate",
    "CONFIG_RELOAD":      "config_reload",
    "BROADCAST":          "broadcast",
    "SCHEDULE_ADD":       "schedule_add",
    "SCHEDULE_DEL":       "schedule_del",
    "SCHEDULE_CREATE":    "schedule_create",
    "SCHEDULE_DELETE":    "schedule_delete",
    "SCHEDULE_RUN":       "schedule_run",
    "ROLE_CHANGE":        "role_change",
    "PREMIUM_GRANT":      "premium_grant",
    "PREMIUM_REVOKE":     "premium_revoke",
    "VENV_CREATE":        "venv_create",
    "DEPS_INSTALL":       "deps_install",
    "PROCESS_STOP":       "process_stop",
    "PROCESS_RESTART":    "process_restart",
    "AUTO_HEAL":          "auto_heal",
    "WATCHDOG_SUSPEND":   "watchdog_suspend",
    "HEALTH_RESTART":     "health_restart",
    "DB_INTEGRITY":       "db_integrity",
}

#: Which pip package to try when an import name is missing (AutoHealEngine).
IMPORT_TO_PACKAGE: Dict[str, str] = {
    "telegram": "python-telegram-bot",
    "cv2": "opencv-python",
    "PIL": "Pillow",
    "bs4": "beautifulsoup4",
    "yaml": "PyYAML",
    "dotenv": "python-dotenv",
    "sklearn": "scikit-learn",
    "skimage": "scikit-image",
    "Crypto": "pycryptodome",
    "OpenSSL": "pyOpenSSL",
    "dateutil": "python-dateutil",
    "serial": "pyserial",
    "psycopg2": "psycopg2-binary",
    "MySQLdb": "mysqlclient",
    "google": "google-api-python-client",
    "jwt": "PyJWT",
    "redis": "redis",
    "attr": "attrs",
    "usb": "pyusb",
    "win32api": "pywin32",
    "zoneinfo": "backports.zoneinfo",
    "magic": "python-magic",
    "docx": "python-docx",
    "pptx": "python-pptx",
    "fitz": "PyMuPDF",
}

#: Regexes the AutoHealEngine uses to recognise a fixable crash.
HEALABLE_PATTERNS: Tuple[Tuple[str, str], ...] = (
    (r"ModuleNotFoundError: No module named ['\"]([\w\.]+)['\"]", "missing_module"),
    (r"ImportError: cannot import name .* from ['\"]?([\w\.]+)", "import_error"),
    (r"ImportError: No module named ([\w\.]+)", "missing_module"),
    (r"Error: Cannot find module '([^']+)'", "missing_node_module"),
)

#: Log level colouring for the log viewer.
LOG_LEVEL_ICONS: Dict[str, str] = {
    "CRITICAL": "🟥", "FATAL": "🟥", "ERROR": "🔴", "WARNING": "🟡",
    "WARN": "🟡", "INFO": "🔵", "DEBUG": "⚪", "TRACE": "⚫", "SYSTEM": "⭐",
}

#: Human sizes for UI.format_bytes.
BYTE_UNITS: Tuple[str, ...] = ("B", "KB", "MB", "GB", "TB", "PB")


def _validate_registries() -> None:
    """Fail fast on duplicated commands or oversized callback prefixes."""
    seen_cmd: Set[str] = set()
    for command, handler, scope, key, owner in COMMAND_REGISTRY:
        if command in seen_cmd:
            raise RuntimeError(f"Duplicate command in COMMAND_REGISTRY: /{command}")
        seen_cmd.add(command)
        if scope not in ("core", "project", "files", "ops", "admin"):
            raise RuntimeError(f"Unknown scope {scope!r} for /{command}")
    seen_alias: Set[str] = set()
    for alias, handler in QUICK_COMMANDS:
        if alias in seen_cmd or alias in seen_alias:
            raise RuntimeError(f"Quick alias collides with a command: /{alias}")
        seen_alias.add(alias)
    if len(set(CB.ALL)) != len(CB.ALL):
        raise RuntimeError("Duplicate callback prefix in CB.ALL")
    for prefix in CB.ALL:
        if len(prefix) != 3:
            raise RuntimeError(f"Callback prefix must be 3 chars: {prefix!r}")


_validate_registries()

TOTAL_COMMANDS: int = len(COMMAND_REGISTRY) + len(QUICK_COMMANDS)
TOTAL_FEATURES: int = len(FEATURE_LIST)


# ┌─────────────────────────────────────────────────────────────────────────────┐
# │                 SECTION 04 — FONTS · EMOJI · UI PRIMITIVES                  │
# └─────────────────────────────────────────────────────────────────────────────┘

class Fonts:
    """Unicode typography helpers used across every screen."""

    SMALL_CAPS_MAP: Dict[str, str] = {
        "a": "ᴀ", "b": "ʙ", "c": "ᴄ", "d": "ᴅ", "e": "ᴇ", "f": "ғ", "g": "ɢ",
        "h": "ʜ", "i": "ɪ", "j": "ᴊ", "k": "ᴋ", "l": "ʟ", "m": "ᴍ", "n": "ɴ",
        "o": "ᴏ", "p": "ᴘ", "q": "ǫ", "r": "ʀ", "s": "s", "t": "ᴛ", "u": "ᴜ",
        "v": "ᴠ", "w": "ᴡ", "x": "x", "y": "ʏ", "z": "ᴢ",
    }

    BOLD_MAP: Dict[str, str] = {
        "A": "𝗔", "B": "𝗕", "C": "𝗖", "D": "𝗗", "E": "𝗘", "F": "𝗙", "G": "𝗚",
        "H": "𝗛", "I": "𝗜", "J": "𝗝", "K": "𝗞", "L": "𝗟", "M": "𝗠", "N": "𝗡",
        "O": "𝗢", "P": "𝗣", "Q": "𝗤", "R": "𝗥", "S": "𝗦", "T": "𝗧", "U": "𝗨",
        "V": "𝗩", "W": "𝗪", "X": "𝗫", "Y": "𝗬", "Z": "𝗭",
        "a": "𝗮", "b": "𝗯", "c": "𝗰", "d": "𝗱", "e": "𝗲", "f": "𝗳", "g": "𝗴",
        "h": "𝗵", "i": "𝗶", "j": "𝗷", "k": "𝗸", "l": "𝗹", "m": "𝗺", "n": "𝗻",
        "o": "𝗼", "p": "𝗽", "q": "𝗾", "r": "𝗿", "s": "𝘀", "t": "𝘁", "u": "𝘂",
        "v": "𝘃", "w": "𝘄", "x": "𝘅", "y": "𝘆", "z": "𝘇",
        "0": "𝟬", "1": "𝟭", "2": "𝟮", "3": "𝟯", "4": "𝟰", "5": "𝟱",
        "6": "𝟲", "7": "𝟳", "8": "𝟴", "9": "𝟵",
    }

    ITALIC_MAP: Dict[str, str] = {
        "A": "𝘈", "B": "𝘉", "C": "𝘊", "D": "𝘋", "E": "𝘌", "F": "𝘍", "G": "𝘎",
        "H": "𝘏", "I": "𝘐", "J": "𝘑", "K": "𝘒", "L": "𝘓", "M": "𝘔", "N": "𝘕",
        "O": "𝘖", "P": "𝘗", "Q": "𝘘", "R": "𝘙", "S": "𝘚", "T": "𝘛", "U": "𝘜",
        "V": "𝘝", "W": "𝘞", "X": "𝘟", "Y": "𝘠", "Z": "𝘡",
        "a": "𝘢", "b": "𝘣", "c": "𝘤", "d": "𝘥", "e": "𝘦", "f": "𝘧", "g": "𝘨",
        "h": "𝘩", "i": "𝘪", "j": "𝘫", "k": "𝘬", "l": "𝘭", "m": "𝘮", "n": "𝘯",
        "o": "𝘰", "p": "𝘱", "q": "𝘲", "r": "𝘳", "s": "𝘴", "t": "𝘵", "u": "𝘶",
        "v": "𝘷", "w": "𝘸", "x": "𝘹", "y": "𝘺", "z": "𝘻",
    }

    MONO_MAP: Dict[str, str] = {
        "A": "𝙰", "B": "𝙱", "C": "𝙲", "D": "𝙳", "E": "𝙴", "F": "𝙵", "G": "𝙶",
        "H": "𝙷", "I": "𝙸", "J": "𝙹", "K": "𝙺", "L": "𝙻", "M": "𝙼", "N": "𝙽",
        "O": "𝙾", "P": "𝙿", "Q": "𝚀", "R": "𝚁", "S": "𝚂", "T": "𝚃", "U": "𝚄",
        "V": "𝚅", "W": "𝚆", "X": "𝚇", "Y": "𝚈", "Z": "𝚉",
        "a": "𝚊", "b": "𝚋", "c": "𝚌", "d": "𝚍", "e": "𝚎", "f": "𝚏", "g": "𝚐",
        "h": "𝚑", "i": "𝚒", "j": "𝚓", "k": "𝚔", "l": "𝚕", "m": "𝚖", "n": "𝚗",
        "o": "𝚘", "p": "𝚙", "q": "𝚚", "r": "𝚛", "s": "𝚜", "t": "𝚝", "u": "𝚞",
        "v": "𝚟", "w": "𝚠", "x": "𝚡", "y": "𝚢", "z": "𝚣",
        "0": "𝟶", "1": "𝟷", "2": "𝟸", "3": "𝟹", "4": "𝟺", "5": "𝟻",
        "6": "𝟼", "7": "𝟽", "8": "𝟾", "9": "𝟿",
    }

    SUPERSCRIPT_MAP: Dict[str, str] = {
        "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴",
        "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹",
    }

    @classmethod
    def small_caps(cls, text: str) -> str:
        """Render lowercase small-capital text (safe for any input)."""
        return "".join(cls.SMALL_CAPS_MAP.get(ch, ch) for ch in str(text).lower())

    @classmethod
    def bold(cls, text: str) -> str:
        """Render mathematical sans-serif bold text."""
        return "".join(cls.BOLD_MAP.get(ch, ch) for ch in str(text))

    @classmethod
    def italic(cls, text: str) -> str:
        """Render mathematical sans-serif italic text."""
        return "".join(cls.ITALIC_MAP.get(ch, ch) for ch in str(text))

    @classmethod
    def mono(cls, text: str) -> str:
        """Render monospace-styled unicode text (visual only, not <code>)."""
        return "".join(cls.MONO_MAP.get(ch, ch) for ch in str(text))

    @classmethod
    def sup(cls, text: str) -> str:
        """Render superscript digits."""
        return "".join(cls.SUPERSCRIPT_MAP.get(ch, ch) for ch in str(text))

    @classmethod
    def style(cls, text: str, kind: str = "plain") -> str:
        """Dispatch to a named style; unknown styles return the input as-is."""
        table: Dict[str, Callable[[str], str]] = {
            "sc": cls.small_caps,
            "small_caps": cls.small_caps,
            "bold": cls.bold,
            "italic": cls.italic,
            "mono": cls.mono,
            "plain": lambda value: value,
        }
        return table.get(kind, lambda value: value)(str(text))


class Emoji:
    """Every icon the interface uses, in one place, so themes stay consistent."""

    # -- status ---------------------------------------------------------------
    ONLINE = "🟢"; OFFLINE = "🔴"; WARNING = "🟡"; IDLE = "⚪"; BUSY = "🟠"
    LOADING = "⏳"; SUCCESS = "✅"; ERROR = "❌"; INFO = "ℹ️"; QUESTION = "❓"
    BLOCKED = "⛔"; PENDING = "🔵"; DEGRADED = "🟤"

    # -- system ---------------------------------------------------------------
    CPU = "🖥️"; RAM = "🧠"; DISK = "💾"; NETWORK = "🌐"; UPTIME = "⏱️"
    TEMPERATURE = "🌡️"; SWAP = "♻️"; LOAD = "🏋️"; KERNEL = "🐧"; SERVER = "🖧"

    # -- actions --------------------------------------------------------------
    DEPLOY = "🚀"; STOP = "⏹️"; RESTART = "🔄"; DELETE = "🗑️"; UPLOAD = "📤"
    DOWNLOAD = "📥"; EDIT = "✏️"; SEARCH = "🔍"; SETTINGS = "⚙️"; BACK = "◀️"
    FORWARD = "▶️"; HOME = "🏠"; REFRESH = "🔃"; SAVE = "💾"; COPY = "📋"
    MOVE = "📦"; RENAME = "🏷️"; CANCEL = "✖️"; CONFIRM = "☑️"; PLAY = "▶️"
    PAUSE = "⏸️"; SKIP = "⏭️"; REWIND = "⏮️"

    # -- files ----------------------------------------------------------------
    FOLDER = "📁"; FOLDER_OPEN = "📂"; FILE = "📄"; CODE = "💻"; ZIP = "🗜️"
    LOG = "📋"; DATABASE = "🗄️"; SNAPSHOT = "📸"; DIFF = "🔬"; TREE = "🌳"

    # -- features -------------------------------------------------------------
    VENV = "🧪"; HEAL = "🩺"; GIT = "🐙"; VAULT = "🔐"; CRON = "⏰"
    QUOTA = "📏"; BREAKER = "🚦"; SLA = "📶"; QUEUE = "🧵"; TEMPLATE = "🧩"
    PROBE = "❤️‍🩹"; AUDIT = "🧾"; DASH = "🌐"; PANIC = "🛑"; UPDATE = "🔄"

    # -- decoration -----------------------------------------------------------
    STAR = "⭐"; DIAMOND = "💎"; FIRE = "🔥"; BOLT = "⚡"; SHIELD = "🛡️"
    KEY = "🔑"; CROWN = "👑"; ROCKET = "🚀"; HEART = "❤️"; GEAR = "⚙️"
    PIN = "📌"; BELL = "🔔"; BELL_OFF = "🔕"; LOCK = "🔒"; UNLOCK = "🔓"
    CHART = "📊"; GRAPH = "📈"; CLOCK = "🕐"; SPARKLE = "✨"; GLOBE = "🌍"
    TERMINAL = "🖳"; PACKAGE = "📦"; WRENCH = "🔧"; HAMMER = "🔨"; MAGIC = "🪄"
    WAVE = "👋"; USER = "👤"; USERS = "👥"; LINK = "🔗"; BUG = "🐛"; ROBOT = "🤖"
    TROPHY = "🏆"; TARGET = "🎯"; LABEL = "🏷️"; MEMO = "📝"; INBOX = "📥"


class UI:
    """Layout primitives: dividers, boxes, bars, and human formatters."""

    # -- dividers -------------------------------------------------------------
    DIV_THIN = "•── ⋅ ⋅ ⋅ ────── ⋅ ⋅ ────── ⋅ ⋅ ⋅ ──•"
    DIV_THICK = "═════════════════════════════════"
    DIV_STAR = "★ ═══════════════════════ ★"
    DIV_DIAMOND = "◇━━━━━━━━━━━━━━━━━━━━━━━◇"
    DIV_DOT = "• • • • • • • • • • • • • • • •"
    DIV_ARROW = "▸▸▸▸▸▸▸▸▸▸▸▸▸▸▸▸▸▸▸▸▸▸▸▸"
    DIV_BLOCK = "▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓"
    DIV_WAVE = "〰️〰️〰️〰️〰️〰️〰️〰️〰️〰️〰️"

    # -- glyphs ---------------------------------------------------------------
    BULLET = "๏"; DOT = "•"; ARROW = "➤"; ARROW2 = "➜"; TRIANGLE = "▸"
    CIRCLE = "◉"; SQUARE = "▪"; CHECK = "✓"; CROSS = "✗"; DASH = "—"
    TREE_MID = "├─"; TREE_END = "└─"; TREE_PIPE = "│ "; TREE_GAP = "  "

    # -- box drawing ----------------------------------------------------------
    BOX_TL = "┌"; BOX_TR = "┐"; BOX_BL = "└"; BOX_BR = "┘"
    BOX_H = "─"; BOX_V = "│"; BOX_ML = "├"; BOX_MR = "┤"

    # -- bar / chart characters ----------------------------------------------
    BAR_FULL = "█"; BAR_EMPTY = "░"; BAR_HALF = "▌"
    SPARK_CHARS = "▁▂▃▄▅▆▇█"
    SPINNER_FRAMES = ("⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏")

    #: Rule / horizontal divider used by notification formatter and deploy log.
    RULE = "•── ⋅ ⋅ ⋅ ────── ⋅ ⋅ ────── ⋅ ⋅ ⋅ ──•"

    # -- constructors ---------------------------------------------------------
    @staticmethod
    def box(title: str, content: str, width: int = 34) -> str:
        """Draw a titled unicode box. Lines longer than *width* are clipped."""
        lines = str(content).split("\n") or [""]
        top = f"┌{'─' * (width + 2)}┐"
        head = f"│ {str(title)[:width]:^{width}} │"
        sep = f"├{'─' * (width + 2)}┤"
        body = "\n".join(f"│ {line[:width]:<{width}} │" for line in lines)
        bottom = f"└{'─' * (width + 2)}┘"
        return f"{top}\n{head}\n{sep}\n{body}\n{bottom}"

    @staticmethod
    def header(title: str, emoji: str = "") -> str:
        """Standard two-line screen header used by every menu."""
        badge = f"{emoji} " if emoji else ""
        return f"{badge}{Fonts.bold(str(title).upper())}\n{UI.DIV_STAR}"

    @staticmethod
    def footer() -> str:
        """Standard footer with version and owner handle."""
        return (
            f"{UI.DIV_STAR}\n"
            f"{Emoji.ROBOT} {Fonts.small_caps('v')}{cfg.BOT_VERSION} "
            f"{UI.DOT} {Fonts.small_caps('by')} {cfg.OWNER_USERNAME}"
        )

    @staticmethod
    def progress_bar(current: float, total: float = 100.0, length: int = 16,
                     show_pct: bool = True) -> str:
        """Render `[████░░░░] 52.0%`. Safe against zero/negative totals."""
        try:
            ratio = 0.0 if total <= 0 else max(0.0, min(float(current) / float(total), 1.0))
        except (TypeError, ValueError, ZeroDivisionError):
            ratio = 0.0
        filled = int(round(length * ratio))
        bar = UI.BAR_FULL * filled + UI.BAR_EMPTY * (length - filled)
        return f"[{bar}] {ratio * 100:.1f}%" if show_pct else f"[{bar}]"

    @staticmethod
    def sparkline(values: Sequence[float], width: int = 24) -> str:
        """Render a compact block sparkline from a numeric series."""
        cleaned = [float(v) for v in values if isinstance(v, (int, float))]
        if not cleaned:
            return UI.BAR_EMPTY * width
        if len(cleaned) > width:
            bucket = len(cleaned) / float(width)
            resampled: List[float] = []
            for index in range(width):
                start = int(index * bucket)
                end = max(start + 1, int((index + 1) * bucket))
                chunk = cleaned[start:end] or [cleaned[min(start, len(cleaned) - 1)]]
                resampled.append(sum(chunk) / len(chunk))
            cleaned = resampled
        low, high = min(cleaned), max(cleaned)
        span = (high - low) or 1.0
        steps = len(UI.SPARK_CHARS) - 1
        return "".join(
            UI.SPARK_CHARS[int(round((value - low) / span * steps))] for value in cleaned
        )

    @staticmethod
    def status_dot(active: bool) -> str:
        """Green when active, red when not."""
        return Emoji.ONLINE if active else Emoji.OFFLINE

    @staticmethod
    def status_badge(status: str) -> str:
        """Map a project status string to its icon (never raises)."""
        return STATUS_BADGES.get(str(status).lower(), STATUS_BADGES["unknown"])[0]

    @staticmethod
    def type_badge(project_type: str) -> str:
        """Map a project type to `<emoji> <Name>`."""
        emoji, name = TYPE_BADGES.get(str(project_type).lower(), TYPE_BADGES["unknown"])
        return f"{emoji} {name}"

    @staticmethod
    def kv(label: str, value: Any, indent: int = 2) -> str:
        """Render one aligned `▸ label: value` row."""
        pad = " " * indent
        return f"{pad}{UI.TRIANGLE} {Fonts.small_caps(str(label))}: {value}"

    @staticmethod
    def bullet_line(text: str) -> str:
        """Render a `๏ text` row."""
        return f"{UI.BULLET} {text}"

    # -- formatters -----------------------------------------------------------
    @staticmethod
    def format_bytes(num: Union[int, float, None]) -> str:
        """Human-readable byte size with two decimals."""
        try:
            value = float(num or 0)
        except (TypeError, ValueError):
            return "0 B"
        if value < 0:
            value = 0.0
        for unit in BYTE_UNITS:
            if abs(value) < 1024.0 or unit == BYTE_UNITS[-1]:
                return f"{value:.2f} {unit}" if unit != "B" else f"{int(value)} B"
            value /= 1024.0
        return f"{value:.2f} PB"

    @staticmethod
    def format_uptime(seconds: Union[int, float, None]) -> str:
        """Turn a duration in seconds into `3d 4h 12m 9s`."""
        try:
            total = int(max(0, float(seconds or 0)))
        except (TypeError, ValueError):
            return "0s"
        days, rem = divmod(total, 86400)
        hours, rem = divmod(rem, 3600)
        minutes, secs = divmod(rem, 60)
        parts: List[str] = []
        if days:
            parts.append(f"{days}d")
        if hours:
            parts.append(f"{hours}h")
        if minutes:
            parts.append(f"{minutes}m")
        parts.append(f"{secs}s")
        return " ".join(parts)

    @staticmethod
    def format_short_duration(seconds: Union[int, float, None]) -> str:
        """Compact duration for tables: `4h 12m` or `9s`."""
        full = UI.format_uptime(seconds).split(" ")
        return " ".join(full[:2])

    @staticmethod
    def format_number(num: Union[int, float, None]) -> str:
        """Thousands-separated integer, or `1.2K` / `3.4M` for big values."""
        try:
            value = float(num or 0)
        except (TypeError, ValueError):
            return "0"
        if abs(value) >= 1_000_000_000:
            return f"{value / 1_000_000_000:.1f}B"
        if abs(value) >= 1_000_000:
            return f"{value / 1_000_000:.1f}M"
        if abs(value) >= 10_000:
            return f"{value / 1000:.1f}K"
        return f"{int(value):,}"

    @staticmethod
    def now_local() -> datetime:
        """Current wall-clock time shifted by TIMEZONE_OFFSET_MINUTES."""
        return datetime.now(timezone.utc) + timedelta(minutes=cfg.TIMEZONE_OFFSET_MINUTES)

    @staticmethod
    def format_timestamp(value: Union[str, float, datetime, None],
                         with_seconds: bool = True) -> str:
        """Format any timestamp shape into `YYYY-MM-DD HH:MM[:SS]` local time."""
        moment = UI.parse_timestamp(value)
        if moment is None:
            return "—"
        shifted = moment + timedelta(minutes=cfg.TIMEZONE_OFFSET_MINUTES)
        pattern = "%Y-%m-%d %H:%M:%S" if with_seconds else "%Y-%m-%d %H:%M"
        return shifted.strftime(pattern)

    @staticmethod
    def parse_timestamp(value: Union[str, float, int, datetime, None]) -> Optional[datetime]:
        """Best-effort parse of ISO strings, epochs and datetimes into naive UTC."""
        if value is None or value == "":
            return None
        if isinstance(value, datetime):
            return value.replace(tzinfo=None)
        if isinstance(value, (int, float)):
            try:
                return datetime.utcfromtimestamp(float(value))
            except (OverflowError, OSError, ValueError):
                return None
        text = str(value).strip().replace("T", " ").replace("Z", "")
        for pattern in ("%Y-%m-%d %H:%M:%S.%f", "%Y-%m-%d %H:%M:%S",
                        "%Y-%m-%d %H:%M", "%Y-%m-%d"):
            try:
                return datetime.strptime(text, pattern)
            except ValueError:
                continue
        return None

    @staticmethod
    def time_ago(value: Union[str, float, datetime, None]) -> str:
        """Render `4m ago`, `2d ago`, or `just now`."""
        moment = UI.parse_timestamp(value)
        if moment is None:
            return "—"
        delta = (datetime.utcnow() - moment).total_seconds()
        if delta < 0:
            return "in the future"
        if delta < 45:
            return "just now"
        if delta < 3600:
            return f"{int(delta // 60)}m ago"
        if delta < 86400:
            return f"{int(delta // 3600)}h ago"
        if delta < 2592000:
            return f"{int(delta // 86400)}d ago"
        return f"{int(delta // 2592000)}mo ago"

    @staticmethod
    def truncate(text: str, max_len: int = 48, ellipsis: str = "…") -> str:
        """Shorten text to *max_len* characters, appending an ellipsis."""
        value = str(text)
        if len(value) <= max_len:
            return value
        return value[: max(1, max_len - len(ellipsis))] + ellipsis

    @staticmethod
    def middle_truncate(text: str, max_len: int = 40) -> str:
        """Shorten a path keeping both ends readable: `abc…xyz.py`."""
        value = str(text)
        if len(value) <= max_len:
            return value
        keep = (max_len - 1) // 2
        return f"{value[:keep]}…{value[-keep:]}"

    @staticmethod
    def pluralize(count: int, singular: str, plural: Optional[str] = None) -> str:
        """`1 file` / `3 files`."""
        word = singular if count == 1 else (plural or f"{singular}s")
        return f"{count} {word}"

    @staticmethod
    def percent(part: float, whole: float) -> float:
        """Safe percentage helper."""
        try:
            return 0.0 if whole <= 0 else (float(part) / float(whole)) * 100.0
        except (TypeError, ValueError, ZeroDivisionError):
            return 0.0

    @staticmethod
    def health_icon(value: float, warn: float = 80.0, crit: float = 95.0) -> str:
        """Green / yellow / red based on a percentage threshold."""
        try:
            level = float(value)
        except (TypeError, ValueError):
            return Emoji.IDLE
        if level >= crit:
            return Emoji.OFFLINE
        if level >= warn:
            return Emoji.WARNING
        return Emoji.ONLINE

    @staticmethod
    def spinner(tick: int) -> str:
        """Frame of the braille spinner for animated 'working…' messages."""
        return UI.SPINNER_FRAMES[tick % len(UI.SPINNER_FRAMES)]

    # -- missing helpers added by patch (fixes crash B-UI) --------------------

    @staticmethod
    def bar(ratio: float, width: int = 16) -> str:
        """
        Render a filled block bar from a 0.0–1.0 ratio.

        Used by quota screens, uptime reports, and the metrics renderer.
        Unlike :meth:`progress_bar`, this returns only the bar string with no
        percentage suffix — the caller decides what to append.
        """
        try:
            clamped = max(0.0, min(float(ratio or 0), 1.0))
        except (TypeError, ValueError):
            clamped = 0.0
        filled = int(round(width * clamped))
        return UI.BAR_FULL * filled + UI.BAR_EMPTY * (width - filled)

    @staticmethod
    def fmt_mb(mb: Union[int, float, None]) -> str:
        """
        Format a megabyte value as a human-readable size string.

        Examples: ``256 MB``, ``1.50 GB``, ``0 B``.
        Internally converts to bytes and delegates to :meth:`format_bytes`.
        """
        try:
            value = float(mb or 0) * 1_048_576
        except (TypeError, ValueError):
            value = 0.0
        return UI.format_bytes(value)

    @staticmethod
    def fmt_duration(seconds: Union[int, float, None]) -> str:
        """
        Alias of :meth:`format_uptime` for sections that use this shorter name.

        Turns a raw second count into a compact human string such as
        ``3d 4h 12m 9s``.  All the safety guarantees of ``format_uptime``
        apply.
        """
        return UI.format_uptime(seconds)

    @staticmethod
    def pct(ratio: float, decimals: int = 1) -> str:
        """
        Render a 0.0–1.0 ratio as a percentage string.

        ``UI.pct(0.734)`` → ``'73.4%'``.
        Safe against non-numeric inputs; returns ``'0.0%'`` on error.
        """
        try:
            return f"{float(ratio or 0) * 100:.{decimals}f}%"
        except (TypeError, ValueError):
            return f"{'0':.{decimals}f}%".replace("0", "0.0", 1)[:4 + decimals] + "%"

    @staticmethod
    def toggle(active: bool) -> str:
        """
        On / Off toggle indicator used by settings and feature-flag screens.

        Returns ``'🟢 On'`` for truthy values and ``'⚪ Off'`` for falsy ones.
        """
        return "🟢 On" if bool(active) else "⚪ Off"

    @staticmethod
    def muted(text: str) -> str:
        """
        Wrap *text* in an HTML ``<i>`` tag so Telegram renders it as
        secondary / dimmed prose.

        The value is HTML-escaped before wrapping (invariant I4).
        """
        return f"<i>{_html.escape(str(text), quote=False)}</i>" 


def file_icon(name: Union[str, Path]) -> str:
    """
    Return an icon for a filename or path. Module-level on purpose.

    Fixes legacy bug B1: the old build called `self._get_file_icon(...)` from a
    plain function, which raised AttributeError. There is exactly one icon
    resolver in this file and it is this function.
    """
    path = Path(str(name))
    if str(name).endswith("/") or (path.exists() and path.is_dir()):
        return Emoji.FOLDER
    lowered = path.name.lower()
    special = {
        "dockerfile": "🐳", "makefile": "🛠️", "procfile": "🚂",
        "requirements.txt": "📌", "package.json": "📦", "package-lock.json": "🔒",
        "yarn.lock": "🔒", "pipfile": "📌", "pyproject.toml": "📌",
        ".env": "🔐", ".gitignore": "🙈", "readme.md": "📖", "license": "⚖️",
    }
    if lowered in special:
        return special[lowered]
    suffixes = "".join(path.suffixes).lower()
    if suffixes in FILE_ICONS:
        return FILE_ICONS[suffixes]
    return FILE_ICONS.get(path.suffix.lower(), Emoji.FILE)


def short_id(length: int = 6) -> str:
    """Generate a URL-safe short identifier (used for tokens and ids)."""
    alphabet = string.ascii_lowercase + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(length))


def new_project_id() -> str:
    """Generate a project id: `p_` + 10 chars, short enough for filesystems."""
    return f"p_{uuid.uuid4().hex[:10]}"


def slugify(text: str, max_len: int = 40, fallback: str = "project") -> str:
    """Turn arbitrary text into a safe directory-friendly slug."""
    cleaned = re.sub(r"[^\w\-. ]+", "", str(text), flags=re.UNICODE).strip()
    cleaned = re.sub(r"[\s]+", "_", cleaned)
    cleaned = cleaned.strip("._-")
    cleaned = cleaned[:max_len]
    return cleaned or fallback


def sha256_file(path: Path, chunk_size: int = 1024 * 256) -> str:
    """Stream a file through SHA-256 and return the hex digest ('' on error)."""
    digest = hashlib.sha256()
    try:
        with open(path, "rb") as handle:
            for chunk in iter(lambda: handle.read(chunk_size), b""):
                digest.update(chunk)
    except OSError as exc:
        log.error("sha256_file failed for %s: %s", path, exc)
        return ""
    return digest.hexdigest()


def sha256_text(text: str) -> str:
    """SHA-256 of a unicode string."""
    return hashlib.sha256(str(text).encode("utf-8", errors="replace")).hexdigest()


def utc_now_iso() -> str:
    """Canonical timestamp string written to every DB row."""
    return datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")


def clamp(value: float, low: float, high: float) -> float:
    """Constrain a number to an inclusive range."""
    return max(low, min(high, value))


def human_bool(value: Any) -> str:
    """Render a truthy value as a check/cross icon."""
    return Emoji.SUCCESS if bool(value) else Emoji.ERROR


# ┌─────────────────────────────────────────────────────────────────────────────┐
# │        SECTION 05 — HTML ESCAPING · SAFE TELEGRAM I/O · PAGINATOR           │
# └─────────────────────────────────────────────────────────────────────────────┘
#
# Invariants I4 and I5 live here. Nothing else in this file may call
# `message.reply_text` or `query.edit_message_text` directly.

TELEGRAM_MAX_TEXT = 4096
TELEGRAM_MAX_CAPTION = 1024
TELEGRAM_SAFE_CHUNK = 3900          # leave headroom for wrappers/footers
TELEGRAM_MAX_ALERT = 190
_NOT_MODIFIED = "message is not modified"
_RETRY_ATTEMPTS = 4


def esc(value: Any) -> str:
    """
    HTML-escape any value for ParseMode.HTML.

    Every single interpolated value in this bot passes through here. This is the
    fix for legacy bug B10, where raw filenames and log lines containing `<`,
    `&` or a stray `<b>` crashed Telegram's entity parser.
    """
    if value is None:
        return ""
    return _html.escape(str(value), quote=False)


def esc_attr(value: Any) -> str:
    """HTML-escape a value destined for an attribute (quotes included)."""
    if value is None:
        return ""
    return _html.escape(str(value), quote=True)


def code(value: Any) -> str:
    """Wrap a value in an inline <code> span, escaped."""
    return f"<code>{esc(value)}</code>"


def pre_block(text: str, language: str = "") -> str:
    """Wrap text in a <pre> block, escaped, with an optional language class."""
    body = esc(text)
    if language:
        return f'<pre><code class="language-{esc_attr(language)}">{body}</code></pre>'
    return f"<pre>{body}</pre>"


def bold_html(value: Any) -> str:
    """Real HTML bold (as opposed to the unicode pseudo-bold in Fonts)."""
    return f"<b>{esc(value)}</b>"


def italic_html(value: Any) -> str:
    """Real HTML italic."""
    return f"<i>{esc(value)}</i>"


def strip_html(text: str) -> str:
    """Remove HTML tags — used when measuring visible length before splitting."""
    return re.sub(r"<[^>]+>", "", str(text))


def split_text(text: str, limit: int = TELEGRAM_SAFE_CHUNK) -> List[str]:
    """
    Split a long message into Telegram-sized chunks without breaking markup.

    Preference order for a break point: blank line, single newline, sentence
    end, then a hard cut. Open ``<pre>`` blocks are closed and reopened so no
    chunk contains unbalanced tags.
    """
    source = str(text or "")
    if len(source) <= limit:
        return [source] if source else [""]

    chunks: List[str] = []
    remaining = source
    while remaining:
        if len(remaining) <= limit:
            chunks.append(remaining)
            break
        window = remaining[:limit]
        cut = window.rfind("\n\n")
        if cut < limit // 3:
            cut = window.rfind("\n")
        if cut < limit // 3:
            cut = window.rfind(". ")
            cut = cut + 1 if cut != -1 else -1
        if cut < limit // 3:
            cut = limit
        piece = remaining[:cut].rstrip()
        remaining = remaining[cut:].lstrip("\n")

        # Balance <pre> blocks across the boundary.
        opens = piece.count("<pre>")
        closes = piece.count("</pre>")
        if opens > closes:
            piece += "</pre>"
            remaining = "<pre>" + remaining
        chunks.append(piece)
    return [chunk for chunk in chunks if chunk.strip()] or [""]


async def _tg_call(coro_factory: Callable[[], Awaitable[Any]],
                   description: str) -> Optional[Any]:
    """
    Execute a Telegram API coroutine with retry/backoff and precise logging.

    Returns the API result, or ``None`` when the call ultimately failed. Only
    the harmless "message is not modified" BadRequest is swallowed silently —
    everything else is logged with context (invariant I7).
    """
    delay = 1.0
    for attempt in range(1, _RETRY_ATTEMPTS + 1):
        try:
            return await coro_factory()
        except RetryAfter as exc:
            wait_for = float(getattr(exc, "retry_after", delay)) + 0.5
            log.warning("[%s] flood control, sleeping %.1fs (try %d/%d)",
                        description, wait_for, attempt, _RETRY_ATTEMPTS)
            await asyncio.sleep(min(wait_for, 60.0))
        except (TimedOut, NetworkError) as exc:
            log.warning("[%s] network issue: %s (try %d/%d)",
                        description, exc, attempt, _RETRY_ATTEMPTS)
            await asyncio.sleep(delay)
            delay = min(delay * 2, 8.0)
        except BadRequest as exc:
            if _NOT_MODIFIED in str(exc).lower():
                log.debug("[%s] ignored: content unchanged", description)
                return None
            log.error("[%s] BadRequest: %s", description, exc)
            state.note_error(f"{description}: {exc}")
            return None
        except Forbidden as exc:
            log.warning("[%s] forbidden (user blocked the bot?): %s", description, exc)
            return None
        except TelegramError as exc:
            log.error("[%s] TelegramError: %s", description, exc)
            state.note_error(f"{description}: {exc}")
            return None
    log.error("[%s] gave up after %d attempts", description, _RETRY_ATTEMPTS)
    return None


async def safe_send(bot: Any, chat_id: int, text: str,
                    reply_markup: Optional[Any] = None,
                    parse_mode: Optional[str] = ParseMode.HTML,
                    disable_preview: bool = True,
                    silent: bool = False) -> Optional[Message]:
    """
    Send a message of any length to *chat_id*.

    Long text is split; the keyboard is attached to the final chunk only, so the
    buttons always sit at the bottom of the conversation.
    """
    pieces = split_text(text)
    last: Optional[Message] = None
    for index, piece in enumerate(pieces):
        is_last = index == len(pieces) - 1
        markup = reply_markup if is_last else None
        last = await _tg_call(
            lambda p=piece, m=markup: bot.send_message(
                chat_id=chat_id,
                text=p,
                reply_markup=m,
                parse_mode=parse_mode,
                disable_web_page_preview=disable_preview,
                disable_notification=silent,
            ),
            f"safe_send chat={chat_id} part={index + 1}/{len(pieces)}",
        )
        if len(pieces) > 1 and not is_last:
            await asyncio.sleep(0.35)
    return last


async def safe_reply(update: Update, text: str,
                     reply_markup: Optional[Any] = None,
                     parse_mode: Optional[str] = ParseMode.HTML,
                     quote: bool = False) -> Optional[Message]:
    """Reply to whatever triggered *update* (message or callback)."""
    message = update.effective_message
    chat = update.effective_chat
    if message is None or chat is None:
        log.debug("safe_reply called with no message/chat in update")
        return None
    pieces = split_text(text)
    last: Optional[Message] = None
    for index, piece in enumerate(pieces):
        is_last = index == len(pieces) - 1
        markup = reply_markup if is_last else None
        last = await _tg_call(
            lambda p=piece, m=markup: message.reply_text(
                text=p,
                reply_markup=m,
                parse_mode=parse_mode,
                disable_web_page_preview=True,
                do_quote=quote if index == 0 else False,
            ),
            f"safe_reply chat={chat.id} part={index + 1}/{len(pieces)}",
        )
        if len(pieces) > 1 and not is_last:
            await asyncio.sleep(0.35)
    return last


async def safe_edit(query_or_message: Union[CallbackQuery, Message], text: str,
                    reply_markup: Optional[Any] = None,
                    parse_mode: Optional[str] = ParseMode.HTML) -> Optional[Message]:
    """
    Edit an existing message in place.

    If the new text exceeds one Telegram message, the first chunk replaces the
    original and the remainder is sent as follow-up messages.
    """
    pieces = split_text(text)
    head, tail = pieces[0], pieces[1:]

    if isinstance(query_or_message, Message):
        target_message: Optional[Message] = query_or_message
        edit_callable = query_or_message.edit_text
        chat_id = query_or_message.chat_id
        bot = query_or_message.get_bot()
    else:
        target_message = query_or_message.message
        edit_callable = query_or_message.edit_message_text
        chat_id = target_message.chat_id if target_message else 0
        bot = query_or_message.get_bot()

    result = await _tg_call(
        lambda: edit_callable(
            text=head,
            reply_markup=reply_markup if not tail else None,
            parse_mode=parse_mode,
            disable_web_page_preview=True,
        ),
        f"safe_edit chat={chat_id}",
    )

    for index, piece in enumerate(tail):
        is_last = index == len(tail) - 1
        await asyncio.sleep(0.3)
        result = await safe_send(
            bot, chat_id, piece,
            reply_markup=reply_markup if is_last else None,
            parse_mode=parse_mode,
        )
    return result if isinstance(result, Message) else target_message


async def safe_edit_or_send(update: Update, text: str,
                            reply_markup: Optional[Any] = None,
                            parse_mode: Optional[str] = ParseMode.HTML) -> Optional[Message]:
    """Edit when the update came from a button, otherwise send a fresh message."""
    if update.callback_query is not None:
        return await safe_edit(update.callback_query, text, reply_markup, parse_mode)
    return await safe_reply(update, text, reply_markup, parse_mode)


async def safe_answer(query: Optional[CallbackQuery], text: str = "",
                      alert: bool = False) -> None:
    """
    Acknowledge a callback query so the client stops showing the spinner.

    Every callback path must call this exactly once (invariant: quality bar).
    """
    if query is None:
        return
    trimmed = UI.truncate(strip_html(text), TELEGRAM_MAX_ALERT) if text else ""
    await _tg_call(
        lambda: query.answer(text=trimmed, show_alert=alert),
        f"safe_answer id={getattr(query, 'id', '?')}",
    )


async def safe_delete(message: Optional[Message]) -> bool:
    """Delete a message, returning True on success."""
    if message is None:
        return False
    result = await _tg_call(message.delete, f"safe_delete id={message.message_id}")
    return result is True


async def safe_send_document(bot: Any, chat_id: int, data: Union[bytes, Path],
                             filename: str, caption: str = "",
                             parse_mode: Optional[str] = ParseMode.HTML) -> Optional[Message]:
    """Send a document from bytes or a path, with a length-clamped caption."""
    if isinstance(data, Path):
        if not data.exists():
            log.error("safe_send_document: %s does not exist", data)
            return None
        payload: Any = data.open("rb")
    else:
        payload = io.BytesIO(data)
        payload.name = filename

    trimmed_caption = caption
    if len(trimmed_caption) > TELEGRAM_MAX_CAPTION:
        trimmed_caption = trimmed_caption[: TELEGRAM_MAX_CAPTION - 2] + "…"

    try:
        return await _tg_call(
            lambda: bot.send_document(
                chat_id=chat_id,
                document=InputFile(payload, filename=filename),
                caption=trimmed_caption or None,
                parse_mode=parse_mode if trimmed_caption else None,
            ),
            f"safe_send_document chat={chat_id} name={filename}",
        )
    finally:
        with suppress(Exception):
            if hasattr(payload, "close"):
                payload.close()


async def safe_send_text_file(bot: Any, chat_id: int, content: str,
                              filename: str, caption: str = "") -> Optional[Message]:
    """Convenience wrapper: ship a long string as a .txt/.log attachment."""
    return await safe_send_document(
        bot, chat_id, content.encode("utf-8", errors="replace"), filename, caption
    )


async def safe_typing(bot: Any, chat_id: int,
                      action: str = ChatAction.TYPING) -> None:
    """Show a chat action; failures here are cosmetic and only logged at debug."""
    try:
        await bot.send_chat_action(chat_id=chat_id, action=action)
    except TelegramError as exc:
        log.debug("chat action failed for %s: %s", chat_id, exc)


class Paginator:
    """
    Generic slicing helper behind every `pag:` callback.

    It knows nothing about rendering: it hands out page slices and the metadata
    that MenuBuilder needs to draw the navigation row.
    """

    def __init__(self, items: Sequence[Any], per_page: int = 8,
                 title: str = "") -> None:
        self.items: List[Any] = list(items)
        self.per_page: int = max(1, int(per_page))
        self.title: str = title

    @property
    def total(self) -> int:
        """Number of items being paginated."""
        return len(self.items)

    @property
    def page_count(self) -> int:
        """Total number of pages (never less than 1)."""
        return max(1, math.ceil(self.total / self.per_page))

    def clamp_page(self, page: int) -> int:
        """Force a requested page number into the valid range."""
        try:
            requested = int(page)
        except (TypeError, ValueError):
            requested = 1
        return int(clamp(requested, 1, self.page_count))

    def slice(self, page: int) -> List[Any]:
        """Return the items belonging to *page* (1-based)."""
        current = self.clamp_page(page)
        start = (current - 1) * self.per_page
        return self.items[start:start + self.per_page]

    def meta(self, page: int) -> Dict[str, Any]:
        """Return navigation metadata for the given page."""
        current = self.clamp_page(page)
        start = (current - 1) * self.per_page
        end = min(start + self.per_page, self.total)
        return {
            "page": current,
            "pages": self.page_count,
            "total": self.total,
            "first_index": start + 1 if self.total else 0,
            "last_index": end,
            "has_prev": current > 1,
            "has_next": current < self.page_count,
            "prev": max(1, current - 1),
            "next": min(self.page_count, current + 1),
        }

    def header_line(self, page: int) -> str:
        """Render the `showing 1-8 of 23` line used above every list."""
        info = self.meta(page)
        if not info["total"]:
            return f"{Emoji.INFO} {Fonts.small_caps('nothing to show')}"
        return (
            f"{Emoji.PIN} {Fonts.small_caps('showing')} "
            f"{info['first_index']}–{info['last_index']} "
            f"{Fonts.small_caps('of')} {info['total']} "
            f"{UI.DOT} {Fonts.small_caps('page')} {info['page']}/{info['pages']}"
        )


def chunk_list(items: Sequence[Any], size: int) -> List[List[Any]]:
    """Split a sequence into fixed-size lists (used for keyboard rows)."""
    step = max(1, int(size))
    return [list(items[i:i + step]) for i in range(0, len(items), step)]


def render_lines(lines: Iterable[str], separator: str = "\n") -> str:
    """Join pre-escaped lines, dropping Nones, into one message body."""
    return separator.join(line for line in lines if line is not None)


def render_log_lines(lines: Sequence[str], limit: int = 60,
                     highlight: str = "") -> str:
    """
    Format raw process-log lines into a <pre> block.

    Level icons are prepended and an optional *highlight* term is wrapped in
    <b>…</b> after escaping, so the pattern itself can never inject markup.
    """
    selected = list(lines)[-limit:]
    if not selected:
        return pre_block("(no output yet)")
    rendered: List[str] = []
    for raw in selected:
        text = str(raw).rstrip()
        icon = ""
        upper = text.upper()
        for level, symbol in LOG_LEVEL_ICONS.items():
            if level in upper:
                icon = f"{symbol} "
                break
        rendered.append(f"{icon}{text}")
    body = esc("\n".join(rendered))
    if highlight:
        needle = esc(highlight)
        with suppress(re.error):
            body = re.sub(
                f"({re.escape(needle)})", r"<b>\1</b>", body, flags=re.IGNORECASE
            )
    return f"<pre>{body}</pre>"


def build_error_text(title: str, detail: str, hint: str = "") -> str:
    """Uniform error card used by handlers and the global error handler."""
    lines = [
        f"{Emoji.ERROR} {Fonts.bold(title.upper())}",
        UI.DIV_THIN,
        "",
        f"{UI.BULLET} {esc(UI.truncate(detail, 600))}",
    ]
    if hint:
        lines += ["", f"{Emoji.INFO} {esc(hint)}"]
    lines += ["", UI.DIV_THIN, f"{Emoji.ROBOT} {esc(cfg.OWNER_USERNAME)}"]
    return render_lines(lines)


def build_success_text(title: str, detail: str = "") -> str:
    """Uniform success card."""
    lines = [
        f"{Emoji.SUCCESS} {Fonts.bold(title.upper())}",
        UI.DIV_THIN,
    ]
    if detail:
        lines += ["", f"{UI.BULLET} {esc(detail)}"]
    return render_lines(lines)


# ══ END OF CHUNK 1 ══ NEXT: SECTION 06 — i18n string tables & t() ══
# ══ CHUNK 2 ══
# ┌─────────────────────────────────────────────────────────────────────────────┐
# │              SECTION 06 — INTERNATIONALISATION (EN + HINGLISH)              │
# └─────────────────────────────────────────────────────────────────────────────┘
#
# Invariant I10: no user-facing literal strings outside these tables.
# Lookup order:  requested lang -> English -> the key itself (never crashes).
# Placeholders use str.format style: "{name}", "{count}", "{path}".


class I18n:
    """
    Two-language string catalogue with safe formatting.

    ``EN`` is the canonical table; ``HI`` (Hinglish, Latin script) may be
    partial — anything missing silently falls back to English so the interface
    never shows a raw key to the user in normal operation.
    """

    LANGUAGES: Dict[str, str] = {"en": "🇬🇧 English", "hi": "🇮🇳 Hinglish"}

    EN: Dict[str, str] = {
        # ── generic / shared ────────────────────────────────────────────────
        "app.tagline": "Advanced Telegram VPS hosting control panel",
        "app.footer_by": "by",
        "generic.yes": "Yes",
        "generic.no": "No",
        "generic.on": "On",
        "generic.off": "Off",
        "generic.enabled": "Enabled",
        "generic.disabled": "Disabled",
        "generic.none": "None",
        "generic.unknown": "Unknown",
        "generic.never": "Never",
        "generic.loading": "Working…",
        "generic.done": "Done",
        "generic.cancelled": "Cancelled",
        "generic.back": "Back",
        "generic.home": "Main menu",
        "generic.refresh": "Refresh",
        "generic.next": "Next",
        "generic.prev": "Previous",
        "generic.page": "Page",
        "generic.close": "Close",
        "generic.confirm": "Confirm",
        "generic.cancel": "Cancel",
        "generic.delete": "Delete",
        "generic.save": "Save",
        "generic.total": "Total",
        "generic.name": "Name",
        "generic.size": "Size",
        "generic.type": "Type",
        "generic.status": "Status",
        "generic.created": "Created",
        "generic.updated": "Updated",
        "generic.owner": "Owner",
        "generic.user": "User",
        "generic.admin": "Admin",
        "generic.role": "Role",
        "generic.uptime": "Uptime",
        "generic.version": "Version",
        "generic.nothing_here": "Nothing here yet.",
        "generic.select_option": "Select an option below.",
        "generic.try_again": "Please try again.",

        # ── errors ──────────────────────────────────────────────────────────
        "err.generic": "Something went wrong",
        "err.unauthorized": "Access denied",
        "err.unauthorized_body": "You are not authorised to use this bot. "
                                 "Contact {owner} for access.",
        "err.banned": "You are banned",
        "err.banned_body": "Your access has been revoked. Contact {owner}.",
        "err.owner_only": "Owner only",
        "err.owner_only_body": "This feature is restricted to the bot owner.",
        "err.no_permission": "You do not have permission for this action.",
        "err.maintenance": "Maintenance mode",
        "err.maintenance_body": "The panel is locked for maintenance.\nReason: {reason}",
        "err.rate_limited": "Slow down — try again in {seconds}s.",
        "err.not_found": "Not found",
        "err.project_not_found": "That project no longer exists.",
        "err.file_not_found": "File not found: {path}",
        "err.expired_button": "This button expired. Open the menu again.",
        "err.bad_usage": "Usage: {usage}",
        "err.too_large": "Too large — limit is {limit}.",
        "err.quota_exceeded": "Quota exceeded: {detail}",
        "err.runtime_missing": "Runtime '{runtime}' is not installed on this VPS.",
        "err.already_running": "That project is already running.",
        "err.not_running": "That project is not running.",
        "err.disabled_feature": "This feature is disabled in the config.",
        "err.invalid_input": "That input is not valid: {detail}",
        "err.timeout": "Timed out after {seconds}s.",

        # ── status badges ───────────────────────────────────────────────────
        "status.running": "Running",
        "status.stopped": "Stopped",
        "status.crashed": "Crashed",
        "status.starting": "Starting",
        "status.stopping": "Stopping",
        "status.queued": "Queued",
        "status.building": "Building",
        "status.unhealthy": "Unhealthy",
        "status.breaker": "Breaker open",
        "status.unknown": "Unknown",

        # ── main menu ───────────────────────────────────────────────────────
        "menu.main.title": "Control panel",
        "menu.main.welcome": "Welcome back, {name}!",
        "menu.main.quick_stats": "Quick stats",
        "menu.main.projects": "Projects",
        "menu.main.running": "Running",
        "menu.btn.deploy": "Deploy",
        "menu.btn.projects": "My projects",
        "menu.btn.files": "File manager",
        "menu.btn.logs": "Live logs",
        "menu.btn.health": "System health",
        "menu.btn.upload": "Upload",
        "menu.btn.terminal": "Terminal",
        "menu.btn.backup": "Backups",
        "menu.btn.git": "Git",
        "menu.btn.env": "Secrets",
        "menu.btn.scheduler": "Scheduler",
        "menu.btn.analytics": "Analytics",
        "menu.btn.templates": "Templates",
        "menu.btn.notifications": "Notifications",
        "menu.btn.settings": "Settings",
        "menu.btn.admin": "Admin panel",
        "menu.btn.database": "Database",
        "menu.btn.vps": "VPS toolkit",
        "menu.btn.about": "About",
        "menu.btn.help": "Help",

        # ── commands (help text, one line each) ─────────────────────────────
        "cmd.start": "Open the main menu",
        "cmd.help": "Show the command reference",
        "cmd.menu": "Open the main menu",
        "cmd.ping": "Check bot responsiveness",
        "cmd.id": "Show your Telegram id",
        "cmd.cancel": "Cancel the current flow",
        "cmd.lang": "Switch interface language",
        "cmd.settings": "Open personal settings",
        "cmd.health": "Full system health report",
        "cmd.vpsinfo": "VPS hardware and runtime info",
        "cmd.status": "List running processes",
        "cmd.analytics": "Usage analytics and charts",
        "cmd.uptime": "Uptime / SLA per project",
        "cmd.dashboard": "Web dashboard link and token",
        "cmd.projects": "List your projects",
        "cmd.deploy": "Open the deploy console",
        "cmd.stop": "Stop a running project",
        "cmd.restart": "Restart a project",
        "cmd.delete": "Delete a project permanently",
        "cmd.new": "Create a project from a template",
        "cmd.clone": "Clone a git repository",
        "cmd.pull": "Pull latest commits for a project",
        "cmd.share": "Share a project with a user",
        "cmd.unshare": "Revoke a project share",
        "cmd.logs": "View live process logs",
        "cmd.grep": "Search inside project logs",
        "cmd.files": "Browse project files",
        "cmd.upload": "Upload an archive or a single file",
        "cmd.search": "Search across projects and files",
        "cmd.backup": "Create a project backup",
        "cmd.restore": "Restore a project from backup",
        "cmd.env": "View environment variables",
        "cmd.setenv": "Set an environment variable",
        "cmd.delenv": "Delete an environment variable",
        "cmd.exportenv": "Export variables as a .env file",
        "cmd.schedule": "Create a scheduled task",
        "cmd.tasks": "List scheduled tasks",
        "cmd.notifications": "Open your notification inbox",
        "cmd.terminal": "Open the shell executor",
        "cmd.run": "Run one shell command",
        "cmd.admin": "Open the admin panel",
        "cmd.adduser": "Authorise a user",
        "cmd.deluser": "Remove a user's access",
        "cmd.ban": "Ban a user",
        "cmd.unban": "Unban a user",
        "cmd.users": "List registered users",
        "cmd.quota": "View or set resource quotas",
        "cmd.broadcast": "Message every authorised user",
        "cmd.stats": "Global bot statistics",
        "cmd.audit": "Export the audit trail",
        "cmd.panic": "Stop everything and lock the panel",
        "cmd.unpanic": "Leave maintenance mode",
        "cmd.selfupdate": "Update the bot from git and restart",
        "cmd.reloadconfig": "Reload ruhi_config.json at runtime",
        "cmd.qd": "Quick deploy the last project",
        "cmd.qs": "Quick stop the last project",
        "cmd.qr": "Quick restart the last project",
        "cmd.ql": "Quick logs for the last project",

        # ── deploy ──────────────────────────────────────────────────────────
        "deploy.title": "Deploy console",
        "deploy.pick_project": "Pick a project to deploy.",
        "deploy.starting": "Starting {name}…",
        "deploy.started": "{name} is now running (PID {pid}).",
        "deploy.failed": "Could not start {name}: {reason}",
        "deploy.stopping": "Stopping {name}…",
        "deploy.stopped": "{name} stopped after {runtime}.",
        "deploy.restarting": "Restarting {name}…",
        "deploy.queued": "Queued at position {position}.",
        "deploy.queue_full": "Deploy queue is full — try again shortly.",
        "deploy.building_venv": "Creating virtualenv…",
        "deploy.installing_deps": "Installing dependencies…",
        "deploy.compiling": "Compiling sources…",
        "deploy.compile_failed": "Compilation failed:\n{detail}",
        "deploy.no_main_file": "No entry point detected. Pick one manually.",

        # ── projects ────────────────────────────────────────────────────────
        "project.title": "My projects",
        "project.none": "You have no projects yet. Upload a .zip or use /new.",
        "project.detail_title": "Project details",
        "project.entry_point": "Entry point",
        "project.directory": "Directory",
        "project.deploys": "Deploys",
        "project.crashes": "Crashes",
        "project.restarts": "Restarts",
        "project.total_runtime": "Total runtime",
        "project.last_deploy": "Last deploy",
        "project.auto_restart": "Auto restart",
        "project.deleted": "Project '{name}' deleted permanently.",
        "project.created": "Project '{name}' created.",
        "project.limit_reached": "Project limit reached ({limit}).",
        "project.confirm_delete": "Delete '{name}' and every file inside it?",

        # ── files ───────────────────────────────────────────────────────────
        "files.title": "File manager",
        "files.empty_dir": "This folder is empty.",
        "files.item_count": "{files} files, {dirs} folders",
        "files.deleted": "Deleted {path}",
        "files.saved": "Saved {path} ({size}).",
        "files.binary": "Binary file — download it instead.",
        "files.confirm_delete": "Delete {path}?",
        "files.syntax_ok": "Syntax check passed.",
        "files.syntax_fail": "Syntax error, nothing was written:\n{detail}",

        # ── logs ────────────────────────────────────────────────────────────
        "logs.title": "Live logs",
        "logs.empty": "No output captured yet.",
        "logs.streaming_on": "Live streaming enabled — refreshing every {seconds}s.",
        "logs.streaming_off": "Live streaming stopped.",
        "logs.cleared": "Logs cleared for {name}.",
        "logs.grep_no_match": "No lines matched '{pattern}'.",
        "logs.grep_matches": "{count} matching lines for '{pattern}'.",

        # ── upload ──────────────────────────────────────────────────────────
        "upload.title": "Upload",
        "upload.instructions": "Send a .zip / .tar.gz archive, or a single "
                               "source file, and it will be installed here.",
        "upload.receiving": "Downloading {name} ({size})…",
        "upload.extracting": "Extracting archive…",
        "upload.extracted": "Extracted {count} files.",
        "upload.detected": "Detected {type} project, entry point {main}.",
        "upload.unsafe": "Refused: the archive contains an unsafe path ({path}).",
        "upload.bad_extension": "That file type is not accepted.",

        # ── terminal ────────────────────────────────────────────────────────
        "terminal.title": "Shell executor",
        "terminal.blocked": "That command is blocked by policy.",
        "terminal.running": "Executing…",
        "terminal.exit_code": "Exit code {code} in {seconds}s.",
        "terminal.cwd": "Working directory",

        # ── backups ─────────────────────────────────────────────────────────
        "backup.title": "Backups",
        "backup.creating": "Creating backup of {name}…",
        "backup.created": "Backup created: {file} ({size}).",
        "backup.none": "No backups stored for this project.",
        "backup.restoring": "Restoring {file}…",
        "backup.restored": "Restored {count} files from {file}.",
        "backup.confirm_restore": "Restoring will overwrite current files. Continue?",
        "backup.integrity_ok": "Integrity verified (sha256 match).",
        "backup.integrity_fail": "Integrity check FAILED — archive may be corrupt.",

        # ── git ─────────────────────────────────────────────────────────────
        "git.title": "Git manager",
        "git.cloning": "Cloning {url}…",
        "git.cloned": "Cloned into '{name}' ({commits} commits).",
        "git.pulling": "Pulling latest changes…",
        "git.pulled": "Updated to {commit}.",
        "git.up_to_date": "Already up to date.",
        "git.not_a_repo": "This project is not a git repository.",
        "git.failed": "Git operation failed:\n{detail}",

        # ── vault / env ─────────────────────────────────────────────────────
        "env.title": "Secret vault",
        "env.none": "No variables stored for this project.",
        "env.set": "Saved {key}.",
        "env.deleted": "Removed {key}.",
        "env.masked_note": "Values are encrypted at rest and masked here.",
        "env.exported": "Exported {count} variables.",

        # ── scheduler ───────────────────────────────────────────────────────
        "sched.title": "Scheduler",
        "sched.none": "No scheduled tasks.",
        "sched.created": "Task '{name}' scheduled — next run {when}.",
        "sched.deleted": "Task removed.",
        "sched.bad_cron": "Invalid cron expression: {detail}",
        "sched.next_run": "Next run",

        # ── analytics / uptime ──────────────────────────────────────────────
        "ana.title": "Analytics",
        "ana.window": "Window",
        "ana.deploys": "Deployments",
        "ana.crashes": "Crashes",
        "ana.busiest": "Busiest project",
        "uptime.title": "Uptime & SLA",
        "uptime.availability": "Availability",
        "uptime.mttr": "Mean time to recover",
        "uptime.longest_streak": "Longest streak",
        "uptime.downtime": "Total downtime",

        # ── notifications ───────────────────────────────────────────────────
        "notif.title": "Notifications",
        "notif.empty": "Your inbox is empty.",
        "notif.marked_read": "Marked {count} as read.",
        "notif.event.crash": "Project crashed",
        "notif.event.deploy": "Deployment finished",
        "notif.event.stop": "Project stopped",
        "notif.event.quota": "Quota warning",
        "notif.event.backup": "Backup completed",
        "notif.event.probe": "Health probe failed",
        "notif.event.system": "System alert",
        "notif.event.share": "Project shared with you",
        "notif.quiet_hours": "Quiet hours",
        "notif.digest": "Digest mode",

        # ── settings ────────────────────────────────────────────────────────
        "set.title": "Settings",
        "set.language": "Language",
        "set.language_changed": "Language set to {lang}.",
        "set.notifications": "Notifications",
        "set.auto_restart": "Auto restart",
        "set.venv": "Use virtualenv",
        "set.autoheal": "Auto-heal imports",
        "set.timezone": "Timezone offset",
        "set.saved": "Preference saved.",

        # ── admin ───────────────────────────────────────────────────────────
        "adm.title": "Admin panel",
        "adm.users": "Users",
        "adm.user_added": "User {uid} authorised.",
        "adm.user_removed": "User {uid} access removed.",
        "adm.user_banned": "User {uid} banned.",
        "adm.user_unbanned": "User {uid} unbanned.",
        "adm.broadcast_sent": "Broadcast delivered to {ok}/{total} users.",
        "adm.quota_set": "Quota updated for {target}.",
        "adm.panic_on": "PANIC MODE ENGAGED — {count} processes stopped.",
        "adm.panic_off": "Maintenance mode lifted. Panel unlocked.",
        "adm.config_reloaded": "Config reloaded. Changed keys: {keys}",
        "adm.no_changes": "Nothing changed.",

        # ── sharing / RBAC ──────────────────────────────────────────────────
        "shr.title": "Project sharing",
        "shr.granted": "{name} shared with {uid} as {role}.",
        "shr.revoked": "Access for {uid} revoked.",
        "shr.none": "This project is not shared with anyone.",
        "shr.role.owner": "Owner",
        "shr.role.admin": "Admin",
        "shr.role.developer": "Developer",
        "shr.role.viewer": "Viewer",

        # ── watchdog / auto-heal ────────────────────────────────────────────
        "wd.restarted": "{name} crashed and was restarted (attempt {attempt}).",
        "wd.breaker_open": "{name} crashed {count} times — auto-restart disabled.",
        "wd.healed": "Auto-heal installed '{package}' and restarted {name}.",
        "wd.heal_failed": "Auto-heal could not fix {name}: {detail}",
        "wd.quota_kill": "{name} exceeded its {resource} quota and was stopped.",
        "wd.probe_failed": "Health probe for {name} failed {count} times.",
    }

    HI: Dict[str, str] = {
        "app.tagline": "Advanced Telegram VPS hosting control panel",
        "generic.yes": "Haan",
        "generic.no": "Nahi",
        "generic.on": "Chalu",
        "generic.off": "Band",
        "generic.enabled": "Chalu",
        "generic.disabled": "Band",
        "generic.none": "Kuch nahi",
        "generic.unknown": "Pata nahi",
        "generic.never": "Kabhi nahi",
        "generic.loading": "Ho raha hai…",
        "generic.done": "Ho gaya",
        "generic.cancelled": "Cancel kar diya",
        "generic.back": "Wapas",
        "generic.home": "Main menu",
        "generic.refresh": "Refresh",
        "generic.next": "Aage",
        "generic.prev": "Peeche",
        "generic.page": "Page",
        "generic.close": "Band karo",
        "generic.confirm": "Confirm",
        "generic.cancel": "Cancel",
        "generic.delete": "Delete",
        "generic.save": "Save",
        "generic.nothing_here": "Abhi yahan kuch nahi hai.",
        "generic.select_option": "Neeche se ek option chuno.",
        "generic.try_again": "Dobara try karo.",

        "err.generic": "Kuch galat ho gaya",
        "err.unauthorized": "Access nahi hai",
        "err.unauthorized_body": "Aap is bot ko use nahi kar sakte. "
                                 "Access ke liye {owner} se baat karo.",
        "err.banned": "Aap ban ho chuke ho",
        "err.banned_body": "Aapka access hata diya gaya hai. {owner} se sampark karo.",
        "err.owner_only": "Sirf owner ke liye",
        "err.owner_only_body": "Ye feature sirf bot owner ke liye hai.",
        "err.no_permission": "Is kaam ki permission aapke paas nahi hai.",
        "err.maintenance": "Maintenance mode",
        "err.maintenance_body": "Panel maintenance ke liye band hai.\nWajah: {reason}",
        "err.rate_limited": "Thoda dheere — {seconds}s baad try karo.",
        "err.project_not_found": "Ye project ab exist nahi karta.",
        "err.file_not_found": "File nahi mili: {path}",
        "err.expired_button": "Ye button expire ho gaya. Menu dobara kholo.",
        "err.bad_usage": "Tarika: {usage}",
        "err.too_large": "Bahut bada hai — limit {limit} hai.",
        "err.quota_exceeded": "Quota khatam: {detail}",
        "err.runtime_missing": "Runtime '{runtime}' is VPS par install nahi hai.",
        "err.already_running": "Ye project pehle se chal raha hai.",
        "err.not_running": "Ye project chal hi nahi raha.",
        "err.disabled_feature": "Ye feature config me band hai.",

        "status.running": "Chal raha hai",
        "status.stopped": "Band hai",
        "status.crashed": "Crash ho gaya",
        "status.starting": "Shuru ho raha hai",
        "status.stopping": "Band ho raha hai",
        "status.queued": "Queue me hai",
        "status.building": "Ban raha hai",
        "status.unhealthy": "Theek nahi hai",
        "status.breaker": "Breaker khula hai",
        "status.unknown": "Pata nahi",

        "menu.main.welcome": "Wapas swagat hai, {name}!",
        "menu.main.quick_stats": "Turant jankari",
        "menu.main.projects": "Projects",
        "menu.main.running": "Chal rahe",
        "menu.btn.deploy": "Deploy",
        "menu.btn.projects": "Mere projects",
        "menu.btn.files": "File manager",
        "menu.btn.logs": "Live logs",
        "menu.btn.health": "System health",
        "menu.btn.upload": "Upload",
        "menu.btn.terminal": "Terminal",
        "menu.btn.backup": "Backup",
        "menu.btn.settings": "Settings",
        "menu.btn.admin": "Admin panel",
        "menu.btn.about": "Jankari",

        "deploy.starting": "{name} shuru ho raha hai…",
        "deploy.started": "{name} ab chal raha hai (PID {pid}).",
        "deploy.failed": "{name} start nahi hua: {reason}",
        "deploy.stopped": "{name} band ho gaya, {runtime} chala tha.",
        "deploy.installing_deps": "Dependencies install ho rahi hain…",

        "project.none": "Abhi koi project nahi hai. .zip bhejo ya /new use karo.",
        "project.deleted": "Project '{name}' hamesha ke liye delete ho gaya.",
        "project.confirm_delete": "'{name}' aur uski saari files delete kar dein?",

        "files.empty_dir": "Ye folder khali hai.",
        "files.deleted": "{path} delete ho gaya",
        "files.saved": "{path} save ho gaya ({size}).",

        "logs.empty": "Abhi koi output nahi aaya.",
        "logs.cleared": "{name} ke logs saaf kar diye.",

        "upload.instructions": "Ek .zip / .tar.gz bhejo, ya seedha ek code file — "
                               "yahin install ho jayegi.",
        "upload.extracted": "{count} files nikal li gayin.",
        "upload.detected": "{type} project mila, entry point {main}.",

        "backup.created": "Backup ban gaya: {file} ({size}).",
        "backup.none": "Is project ka koi backup nahi hai.",

        "wd.restarted": "{name} crash hua tha, dobara chala diya (koshish {attempt}).",
        "wd.breaker_open": "{name} {count} baar crash hua — auto-restart band.",
        "wd.healed": "Auto-heal ne '{package}' install karke {name} chala diya.",
    }

    def __init__(self, default: str = "en") -> None:
        self.default: str = default if default in self.LANGUAGES else "en"
        self.tables: Dict[str, Dict[str, str]] = {"en": self.EN, "hi": self.HI}
        self._missing_seen: Set[str] = set()

    def has(self, key: str) -> bool:
        """True when the key exists in the English (canonical) table."""
        return key in self.EN

    def raw(self, key: str, lang: Optional[str] = None) -> str:
        """Fetch the unformatted template for *key*."""
        language = lang if lang in self.tables else self.default
        table = self.tables.get(language, self.EN)
        if key in table:
            return table[key]
        if key in self.EN:
            return self.EN[key]
        if key not in self._missing_seen:
            self._missing_seen.add(key)
            log.warning("i18n: missing key %r", key)
        return key

    def get(self, key: str, lang: Optional[str] = None, **kwargs: Any) -> str:
        """Fetch and format a string; unknown placeholders never raise."""
        template = self.raw(key, lang)
        if not kwargs:
            return template
        try:
            return template.format(**kwargs)
        except (KeyError, IndexError, ValueError) as exc:
            log.warning("i18n: bad format for %r (%s)", key, exc)
            return template

    def coverage(self) -> Dict[str, Any]:
        """Report translation completeness, shown on the admin diagnostics."""
        total = len(self.EN)
        translated = sum(1 for key in self.EN if key in self.HI)
        return {
            "total_keys": total,
            "hi_translated": translated,
            "hi_percent": UI.percent(translated, total),
            "missing_lookups": sorted(self._missing_seen),
        }


i18n = I18n(default=DEFAULT_LANGUAGE)


def t(key: str, lang: Optional[str] = None, **kwargs: Any) -> str:
    """Shorthand used everywhere: ``t("menu.btn.deploy", lang)``."""
    return i18n.get(key, lang, **kwargs)


def te(key: str, lang: Optional[str] = None, **kwargs: Any) -> str:
    """Translate **and** HTML-escape — for strings interpolated into markup."""
    return esc(i18n.get(key, lang, **kwargs))


def status_text(status: str, lang: Optional[str] = None) -> str:
    """Render `🟢 Running` for any status value."""
    emoji, key = STATUS_BADGES.get(str(status).lower(), STATUS_BADGES["unknown"])
    return f"{emoji} {t(key, lang)}"


def yes_no(value: Any, lang: Optional[str] = None) -> str:
    """Localised on/off pill for settings rows."""
    return t("generic.on", lang) if value else t("generic.off", lang)


# ┌─────────────────────────────────────────────────────────────────────────────┐
# │                     SECTION 07 — ENCRYPTED SECRET VAULT                     │
# └─────────────────────────────────────────────────────────────────────────────┘


class SecretVault:
    """
    Encrypts environment variables before they touch the database.

    Primary mode uses PBKDF2-HMAC-SHA256 (390k iterations) to derive a key and
    AES-256-GCM for authenticated encryption. When ``cryptography`` is absent
    the vault degrades to a stdlib construction: HKDF-ish key expansion with
    ``hashlib.pbkdf2_hmac`` + a keystream XOR + HMAC-SHA256 authentication tag.
    The fallback is genuinely authenticated (encrypt-then-MAC), not decorative,
    but AES-GCM is preferred and the panel warns when the fallback is active.

    Ciphertext format (both modes), base64 over::

        b"RXV1" | mode(1) | salt(16) | nonce(12) | tag(32|16) | body
    """

    MAGIC = b"RXV1"
    MODE_AESGCM = 1
    MODE_FALLBACK = 2
    SALT_LEN = 16
    NONCE_LEN = 12
    PBKDF2_ROUNDS = 390_000
    KEY_LEN = 32

    def __init__(self, key_path: Path = VAULT_KEY_PATH) -> None:
        self.key_path: Path = key_path
        self.master_key: bytes = self._load_or_create_master_key()
        self.backend: str = "aes-256-gcm" if HAS_CRYPTOGRAPHY else "xor-hmac-fallback"
        if not HAS_CRYPTOGRAPHY:
            state.note_warning(
                "cryptography is not installed — the secret vault is using the "
                "stdlib fallback cipher. Run: pip install cryptography"
            )

    # -- key management ------------------------------------------------------
    def _load_or_create_master_key(self) -> bytes:
        """Read the 64-byte master key, creating it with 0600 perms if absent."""
        try:
            if self.key_path.exists():
                raw = self.key_path.read_bytes().strip()
                if len(raw) >= 32:
                    return raw
                log.warning("Vault key at %s was too short — regenerating",
                            self.key_path)
        except OSError as exc:
            log.error("Cannot read vault key %s: %s", self.key_path, exc)

        generated = secrets.token_bytes(64)
        try:
            self.key_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.key_path, "wb") as handle:
                handle.write(generated)
            os.chmod(self.key_path, stat.S_IRUSR | stat.S_IWUSR)
            log.info("Generated a new vault master key at %s", self.key_path)
        except OSError as exc:
            log.error("Could not persist vault key (%s) — using an ephemeral key; "
                      "stored secrets will not survive a restart", exc)
            state.note_warning("Vault key is ephemeral: secrets reset on restart")
        return generated

    def _derive(self, salt: bytes) -> bytes:
        """Derive a 32-byte encryption key from the master key and a salt."""
        if HAS_CRYPTOGRAPHY:
            kdf = PBKDF2HMAC(
                algorithm=_crypto_hashes.SHA256(),
                length=self.KEY_LEN,
                salt=salt,
                iterations=self.PBKDF2_ROUNDS,
            )
            return kdf.derive(self.master_key)
        return hashlib.pbkdf2_hmac(
            "sha256", self.master_key, salt, self.PBKDF2_ROUNDS, dklen=self.KEY_LEN
        )

    @staticmethod
    def _keystream(key: bytes, nonce: bytes, length: int) -> bytes:
        """Counter-mode keystream built from SHA-256 (fallback cipher only)."""
        blocks: List[bytes] = []
        produced = 0
        counter = 0
        while produced < length:
            block = hashlib.sha256(
                key + nonce + counter.to_bytes(8, "big")
            ).digest()
            blocks.append(block)
            produced += len(block)
            counter += 1
        return b"".join(blocks)[:length]

    # -- public API ----------------------------------------------------------
    def encrypt(self, plaintext: str) -> str:
        """Encrypt a unicode string, returning base64 ciphertext."""
        data = str(plaintext).encode("utf-8")
        salt = secrets.token_bytes(self.SALT_LEN)
        nonce = secrets.token_bytes(self.NONCE_LEN)
        key = self._derive(salt)

        if HAS_CRYPTOGRAPHY:
            sealed = AESGCM(key).encrypt(nonce, data, self.MAGIC)
            header = self.MAGIC + bytes([self.MODE_AESGCM]) + salt + nonce
            return base64.b64encode(header + sealed).decode("ascii")

        body = bytes(
            a ^ b for a, b in zip(data, self._keystream(key, nonce, len(data)))
        )
        tag = hmac.new(key, nonce + body, hashlib.sha256).digest()
        header = self.MAGIC + bytes([self.MODE_FALLBACK]) + salt + nonce
        return base64.b64encode(header + tag + body).decode("ascii")

    def decrypt(self, ciphertext: str) -> Optional[str]:
        """Decrypt base64 ciphertext; returns None when tampered or unreadable."""
        try:
            blob = base64.b64decode(str(ciphertext).encode("ascii"), validate=True)
        except (ValueError, UnicodeEncodeError) as exc:
            log.error("Vault decrypt: not valid base64 (%s)", exc)
            return None

        offset = len(self.MAGIC)
        if len(blob) < offset + 1 + self.SALT_LEN + self.NONCE_LEN:
            log.error("Vault decrypt: ciphertext truncated")
            return None
        if blob[:offset] != self.MAGIC:
            log.error("Vault decrypt: bad magic header")
            return None

        mode = blob[offset]
        cursor = offset + 1
        salt = blob[cursor:cursor + self.SALT_LEN]
        cursor += self.SALT_LEN
        nonce = blob[cursor:cursor + self.NONCE_LEN]
        cursor += self.NONCE_LEN
        rest = blob[cursor:]
        key = self._derive(salt)

        if mode == self.MODE_AESGCM:
            if not HAS_CRYPTOGRAPHY:
                log.error("Vault holds AES-GCM data but cryptography is missing")
                return None
            try:
                return AESGCM(key).decrypt(nonce, rest, self.MAGIC).decode("utf-8")
            except Exception as exc:  # AESGCM raises InvalidTag (not an OSError)
                log.error("Vault decrypt: authentication failed (%s)", exc)
                return None

        if mode == self.MODE_FALLBACK:
            if len(rest) < 32:
                log.error("Vault decrypt: fallback blob too short")
                return None
            tag, body = rest[:32], rest[32:]
            expected = hmac.new(key, nonce + body, hashlib.sha256).digest()
            if not hmac.compare_digest(tag, expected):
                log.error("Vault decrypt: HMAC mismatch — data was tampered with")
                return None
            plain = bytes(
                a ^ b for a, b in zip(body, self._keystream(key, nonce, len(body)))
            )
            return plain.decode("utf-8", errors="replace")

        log.error("Vault decrypt: unknown mode byte %s", mode)
        return None

    @staticmethod
    def mask(value: str, keep: int = 3) -> str:
        """Render `sk_l…••••…9f2` for on-screen display of a secret."""
        text = str(value)
        if not text:
            return "—"
        if len(text) <= keep * 2:
            return "•" * len(text)
        return f"{text[:keep]}{'•' * 6}{text[-keep:]}"

    @staticmethod
    def parse_dotenv(content: str) -> Dict[str, str]:
        """Parse .env text into a dict, tolerating quotes, comments and CRLF."""
        result: Dict[str, str] = {}
        for raw_line in str(content).splitlines():
            line = raw_line.strip().lstrip("\ufeff")
            if not line or line.startswith("#"):
                continue
            if line.lower().startswith("export "):
                line = line[7:].strip()
            if "=" not in line:
                continue
            key, _, value = line.partition("=")
            key = key.strip()
            if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key):
                log.debug("Skipping invalid env key %r", key)
                continue
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            result[key] = value
        return result

    @staticmethod
    def render_dotenv(variables: Dict[str, str]) -> str:
        """Serialise a dict back into .env text, quoting when necessary."""
        lines = [
            f"# Exported by {BOT_NAME} v{BOT_VERSION} at {utc_now_iso()} UTC",
            "",
        ]
        for key in sorted(variables):
            value = str(variables[key])
            needs_quotes = bool(re.search(r"[\s#'\"]", value)) or value == ""
            rendered = '"' + value.replace('"', '\\"') + '"' if needs_quotes else value
            lines.append(f"{key}={rendered}")
        return "\n".join(lines) + "\n"


vault = SecretVault()


# ┌─────────────────────────────────────────────────────────────────────────────┐
# │                  SECTION 08 — LOGGING, ROTATION, RETENTION                  │
# └─────────────────────────────────────────────────────────────────────────────┘


class _ColourFormatter(logging.Formatter):
    """Adds ANSI colour to console output when the stream is a real TTY."""

    COLOURS: Dict[int, str] = {
        logging.DEBUG: "\033[37m",
        logging.INFO: "\033[36m",
        logging.WARNING: "\033[33m",
        logging.ERROR: "\033[31m",
        logging.CRITICAL: "\033[41;97m",
    }
    RESET = "\033[0m"

    def __init__(self, fmt: str, datefmt: str, use_colour: bool) -> None:
        super().__init__(fmt=fmt, datefmt=datefmt)
        self.use_colour = use_colour

    def format(self, record: logging.LogRecord) -> str:
        rendered = super().format(record)
        if not self.use_colour:
            return rendered
        colour = self.COLOURS.get(record.levelno, "")
        return f"{colour}{rendered}{self.RESET}" if colour else rendered


def setup_logging() -> logging.Logger:
    """
    Install the real logging stack: colourised console + rotating file.

    Replaces the bootstrap `basicConfig` from Section 01 and silences the
    noisy third-party loggers that otherwise flood the VPS log with httpx
    request lines on every getUpdates poll.
    """
    root = logging.getLogger()
    for handler in list(root.handlers):
        root.removeHandler(handler)
        with suppress(Exception):
            handler.close()

    fmt = "%(asctime)s │ %(name)-16s │ %(levelname)-8s │ %(message)s"
    datefmt = "%Y-%m-%d %H:%M:%S"
    is_tty = bool(getattr(sys.stdout, "isatty", lambda: False)())

    console = logging.StreamHandler(sys.stdout)
    console.setFormatter(_ColourFormatter(fmt, datefmt, is_tty))
    console.setLevel(logging.INFO)
    root.addHandler(console)

    try:
        LOGS_DIR.mkdir(parents=True, exist_ok=True)
        file_handler = logging.handlers.RotatingFileHandler(
            filename=str(BOT_LOG_PATH),
            maxBytes=int(cfg.BOT_LOG_ROTATE_MB) * 1024 * 1024,
            backupCount=int(cfg.BOT_LOG_KEEP),
            encoding="utf-8",
        )
        file_handler.setFormatter(logging.Formatter(fmt=fmt, datefmt=datefmt))
        file_handler.setLevel(logging.DEBUG)
        root.addHandler(file_handler)
    except OSError as exc:
        console.handle(
            logging.LogRecord(
                "RUHI", logging.ERROR, __file__, 0,
                "Could not open log file %s: %s", (BOT_LOG_PATH, exc), None,
            )
        )

    root.setLevel(logging.DEBUG)
    for noisy in ("httpx", "httpcore", "telegram.vendor", "apscheduler",
                  "telegram.ext.Updater", "asyncio"):
        logging.getLogger(noisy).setLevel(logging.WARNING)

    logger = logging.getLogger("RUHI")
    logger.info("Logging initialised → console + %s", BOT_LOG_PATH)
    return logger


log = setup_logging()


def rotate_project_log(log_path: Path,
                       max_mb: Optional[int] = None,
                       keep: Optional[int] = None) -> Optional[Path]:
    """
    Gzip-rotate a project log once it exceeds the size limit.

    Returns the path of the archive that was created, or ``None`` when no
    rotation was necessary. Blocking on purpose — always call it from a worker
    thread via ``asyncio.to_thread`` (invariant I3).
    """
    limit_mb = int(max_mb if max_mb is not None else cfg.LOG_ROTATE_MB)
    keep_count = int(keep if keep is not None else cfg.LOG_ROTATE_KEEP)
    try:
        if not log_path.exists() or log_path.stat().st_size < limit_mb * 1024 * 1024:
            return None
    except OSError as exc:
        log.error("rotate_project_log: cannot stat %s: %s", log_path, exc)
        return None

    stamp = datetime.utcnow().strftime("%Y%m%d-%H%M%S")
    archive = log_path.with_name(f"{log_path.stem}.{stamp}.log.gz")
    try:
        with open(log_path, "rb") as source, gzip.open(archive, "wb") as target:
            shutil.copyfileobj(source, target, length=1024 * 512)
        with open(log_path, "w", encoding="utf-8") as truncated:
            truncated.write(
                f"[{utc_now_iso()}] --- rotated into {archive.name} ---\n"
            )
        log.info("Rotated %s → %s", log_path.name, archive.name)
    except OSError as exc:
        log.error("rotate_project_log failed for %s: %s", log_path, exc)
        return None

    pattern = f"{log_path.stem}.*.log.gz"
    archives = sorted(
        log_path.parent.glob(pattern),
        key=lambda item: item.stat().st_mtime if item.exists() else 0.0,
        reverse=True,
    )
    for stale in archives[keep_count:]:
        try:
            stale.unlink()
            log.debug("Pruned old log archive %s", stale.name)
        except OSError as exc:
            log.warning("Could not delete old archive %s: %s", stale, exc)
    return archive


def purge_old_files(directory: Path, days: int, pattern: str = "*") -> int:
    """Delete files older than *days* under *directory*; returns the count."""
    if days <= 0 or not directory.exists():
        return 0
    cutoff = time.time() - (days * 86400)
    removed = 0
    for item in directory.glob(pattern):
        try:
            if item.is_file() and item.stat().st_mtime < cutoff:
                item.unlink()
                removed += 1
        except OSError as exc:
            log.warning("purge_old_files: %s (%s)", item, exc)
    if removed:
        log.info("Purged %d stale files from %s", removed, directory)
    return removed


# ┌─────────────────────────────────────────────────────────────────────────────┐
# │                       SECTION 09 — DATABASE SCHEMA DDL                      │
# └─────────────────────────────────────────────────────────────────────────────┘
#
# Table names are frozen by manifest M2. Twenty-four tables, every foreign key
# declared, every hot query backed by an index.

SCHEMA_VERSION = 5

SCHEMA_DDL = """
-- ═══════════════════════ schema_version ═══════════════════════
CREATE TABLE IF NOT EXISTS schema_version (
    id              INTEGER PRIMARY KEY CHECK (id = 1),
    version         INTEGER NOT NULL DEFAULT 1,
    applied_at      TEXT    NOT NULL DEFAULT (datetime('now')),
    bot_version     TEXT    DEFAULT ''
);

-- ═══════════════════════ users ═══════════════════════
CREATE TABLE IF NOT EXISTS users (
    user_id         INTEGER PRIMARY KEY,
    username        TEXT,
    first_name      TEXT,
    last_name       TEXT,
    is_owner        INTEGER NOT NULL DEFAULT 0,
    is_admin        INTEGER NOT NULL DEFAULT 0,
    is_banned       INTEGER NOT NULL DEFAULT 0,
    ban_reason      TEXT    DEFAULT '',
    max_projects    INTEGER NOT NULL DEFAULT 10,
    total_deploys   INTEGER NOT NULL DEFAULT 0,
    total_commands  INTEGER NOT NULL DEFAULT 0,
    joined_at       TEXT    NOT NULL DEFAULT (datetime('now')),
    last_active     TEXT    NOT NULL DEFAULT (datetime('now')),
    last_project    TEXT    DEFAULT NULL
);

-- ═══════════════════════ user_prefs ═══════════════════════
CREATE TABLE IF NOT EXISTS user_prefs (
    user_id         INTEGER PRIMARY KEY,
    language        TEXT    NOT NULL DEFAULT 'en',
    theme           TEXT    NOT NULL DEFAULT 'default',
    notifications   INTEGER NOT NULL DEFAULT 1,
    digest_mode     INTEGER NOT NULL DEFAULT 0,
    quiet_hours     TEXT    NOT NULL DEFAULT '',
    subscriptions   TEXT    NOT NULL DEFAULT '',
    tz_offset       INTEGER NOT NULL DEFAULT 330,
    page_size       INTEGER NOT NULL DEFAULT 8,
    compact_ui      INTEGER NOT NULL DEFAULT 0,
    extra_json      TEXT    NOT NULL DEFAULT '{}',
    updated_at      TEXT    NOT NULL DEFAULT (datetime('now')),
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- ═══════════════════════ projects ═══════════════════════
CREATE TABLE IF NOT EXISTS projects (
    project_id      TEXT    PRIMARY KEY,
    user_id         INTEGER NOT NULL,
    project_name    TEXT    NOT NULL,
    project_type    TEXT    NOT NULL DEFAULT 'python',
    main_file       TEXT    DEFAULT NULL,
    directory       TEXT    NOT NULL,
    description     TEXT    NOT NULL DEFAULT '',
    status          TEXT    NOT NULL DEFAULT 'stopped',
    pid             INTEGER DEFAULT NULL,
    pgid            INTEGER DEFAULT NULL,
    port            INTEGER DEFAULT NULL,
    venv_path       TEXT    DEFAULT NULL,
    auto_restart    INTEGER NOT NULL DEFAULT 1,
    auto_heal       INTEGER NOT NULL DEFAULT 1,
    restart_count   INTEGER NOT NULL DEFAULT 0,
    max_restarts    INTEGER NOT NULL DEFAULT 5,
    breaker_open    INTEGER NOT NULL DEFAULT 0,
    breaker_until   TEXT    DEFAULT NULL,
    deps_installed  INTEGER NOT NULL DEFAULT 0,
    run_args        TEXT    NOT NULL DEFAULT '',
    health_url      TEXT    NOT NULL DEFAULT '',
    probe_enabled   INTEGER NOT NULL DEFAULT 0,
    probe_fails     INTEGER NOT NULL DEFAULT 0,
    total_runtime   REAL    NOT NULL DEFAULT 0,
    deploy_count    INTEGER NOT NULL DEFAULT 0,
    crash_count     INTEGER NOT NULL DEFAULT 0,
    size_bytes      INTEGER NOT NULL DEFAULT 0,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now')),
    updated_at      TEXT    NOT NULL DEFAULT (datetime('now')),
    last_deployed   TEXT    DEFAULT NULL,
    last_stopped    TEXT    DEFAULT NULL,
    config_json     TEXT    NOT NULL DEFAULT '{}',
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- ═══════════════════════ project_shares ═══════════════════════
CREATE TABLE IF NOT EXISTS project_shares (
    share_id        TEXT    PRIMARY KEY,
    project_id      TEXT    NOT NULL,
    owner_id        INTEGER NOT NULL,
    grantee_id      INTEGER NOT NULL,
    role            TEXT    NOT NULL DEFAULT 'viewer',
    perm_mask       INTEGER NOT NULL DEFAULT 1,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now')),
    expires_at      TEXT    DEFAULT NULL,
    UNIQUE (project_id, grantee_id),
    FOREIGN KEY (project_id) REFERENCES projects(project_id) ON DELETE CASCADE
);

-- ═══════════════════════ deployment_logs ═══════════════════════
CREATE TABLE IF NOT EXISTS deployment_logs (
    log_id          INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id      TEXT    NOT NULL,
    user_id         INTEGER NOT NULL DEFAULT 0,
    action          TEXT    NOT NULL,
    status          TEXT    NOT NULL,
    message         TEXT    NOT NULL DEFAULT '',
    pid             INTEGER DEFAULT NULL,
    duration        REAL    NOT NULL DEFAULT 0,
    exit_code       INTEGER DEFAULT NULL,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ process_logs ═══════════════════════
CREATE TABLE IF NOT EXISTS process_logs (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id      TEXT    NOT NULL,
    log_type        TEXT    NOT NULL DEFAULT 'stdout',
    level           TEXT    NOT NULL DEFAULT 'INFO',
    content         TEXT    NOT NULL,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ file_operations ═══════════════════════
CREATE TABLE IF NOT EXISTS file_operations (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id         INTEGER NOT NULL,
    project_id      TEXT    DEFAULT NULL,
    operation       TEXT    NOT NULL,
    file_path       TEXT    NOT NULL,
    file_size       INTEGER NOT NULL DEFAULT 0,
    status          TEXT    NOT NULL DEFAULT 'success',
    details         TEXT    NOT NULL DEFAULT '',
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ system_stats ═══════════════════════
CREATE TABLE IF NOT EXISTS system_stats (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    cpu_percent     REAL    NOT NULL DEFAULT 0,
    ram_total       INTEGER NOT NULL DEFAULT 0,
    ram_used        INTEGER NOT NULL DEFAULT 0,
    ram_percent     REAL    NOT NULL DEFAULT 0,
    swap_percent    REAL    NOT NULL DEFAULT 0,
    disk_total      INTEGER NOT NULL DEFAULT 0,
    disk_used       INTEGER NOT NULL DEFAULT 0,
    disk_percent    REAL    NOT NULL DEFAULT 0,
    net_sent        INTEGER NOT NULL DEFAULT 0,
    net_recv        INTEGER NOT NULL DEFAULT 0,
    active_procs    INTEGER NOT NULL DEFAULT 0,
    load_avg        TEXT    NOT NULL DEFAULT '',
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ notifications ═══════════════════════
CREATE TABLE IF NOT EXISTS notifications (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id         INTEGER NOT NULL,
    title           TEXT    NOT NULL,
    message         TEXT    NOT NULL,
    notif_type      TEXT    NOT NULL DEFAULT 'info',
    event_key       TEXT    NOT NULL DEFAULT 'system',
    project_id      TEXT    DEFAULT NULL,
    is_read         INTEGER NOT NULL DEFAULT 0,
    delivered       INTEGER NOT NULL DEFAULT 0,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ scheduled_tasks ═══════════════════════
CREATE TABLE IF NOT EXISTS scheduled_tasks (
    task_id         TEXT    PRIMARY KEY,
    project_id      TEXT    DEFAULT NULL,
    user_id         INTEGER NOT NULL,
    task_name       TEXT    NOT NULL,
    task_type       TEXT    NOT NULL DEFAULT 'restart',
    cron_expr       TEXT    NOT NULL DEFAULT '',
    interval_sec    INTEGER NOT NULL DEFAULT 0,
    payload         TEXT    NOT NULL DEFAULT '',
    is_active       INTEGER NOT NULL DEFAULT 1,
    last_run        TEXT    DEFAULT NULL,
    next_run        TEXT    DEFAULT NULL,
    last_result     TEXT    NOT NULL DEFAULT '',
    run_count       INTEGER NOT NULL DEFAULT 0,
    fail_count      INTEGER NOT NULL DEFAULT 0,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ backups ═══════════════════════
CREATE TABLE IF NOT EXISTS backups (
    backup_id       TEXT    PRIMARY KEY,
    project_id      TEXT    DEFAULT NULL,
    user_id         INTEGER NOT NULL,
    file_path       TEXT    NOT NULL,
    file_name       TEXT    NOT NULL,
    size_bytes      INTEGER NOT NULL DEFAULT 0,
    file_count      INTEGER NOT NULL DEFAULT 0,
    sha256          TEXT    NOT NULL DEFAULT '',
    kind            TEXT    NOT NULL DEFAULT 'project',
    note            TEXT    NOT NULL DEFAULT '',
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ audit_log ═══════════════════════
CREATE TABLE IF NOT EXISTS audit_log (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id         INTEGER NOT NULL DEFAULT 0,
    username        TEXT    NOT NULL DEFAULT '',
    action          TEXT    NOT NULL,
    target          TEXT    NOT NULL DEFAULT '',
    detail          TEXT    NOT NULL DEFAULT '',
    success         INTEGER NOT NULL DEFAULT 1,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ quotas ═══════════════════════
CREATE TABLE IF NOT EXISTS quotas (
    scope           TEXT    NOT NULL,
    scope_id        TEXT    NOT NULL,
    ram_mb          INTEGER NOT NULL DEFAULT 512,
    cpu_percent     REAL    NOT NULL DEFAULT 90,
    disk_mb         INTEGER NOT NULL DEFAULT 2048,
    max_procs       INTEGER NOT NULL DEFAULT 10,
    max_projects    INTEGER NOT NULL DEFAULT 10,
    enforced        INTEGER NOT NULL DEFAULT 1,
    updated_at      TEXT    NOT NULL DEFAULT (datetime('now')),
    PRIMARY KEY (scope, scope_id)
);

-- ═══════════════════════ env_vault ═══════════════════════
CREATE TABLE IF NOT EXISTS env_vault (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id      TEXT    NOT NULL,
    key_name        TEXT    NOT NULL,
    value_enc       TEXT    NOT NULL,
    is_secret       INTEGER NOT NULL DEFAULT 1,
    updated_by      INTEGER NOT NULL DEFAULT 0,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now')),
    updated_at      TEXT    NOT NULL DEFAULT (datetime('now')),
    UNIQUE (project_id, key_name),
    FOREIGN KEY (project_id) REFERENCES projects(project_id) ON DELETE CASCADE
);

-- ═══════════════════════ uptime_events ═══════════════════════
CREATE TABLE IF NOT EXISTS uptime_events (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id      TEXT    NOT NULL,
    event           TEXT    NOT NULL,
    detail          TEXT    NOT NULL DEFAULT '',
    duration        REAL    NOT NULL DEFAULT 0,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ git_repos ═══════════════════════
CREATE TABLE IF NOT EXISTS git_repos (
    project_id      TEXT    PRIMARY KEY,
    remote_url      TEXT    NOT NULL,
    branch          TEXT    NOT NULL DEFAULT 'main',
    token_enc       TEXT    NOT NULL DEFAULT '',
    last_commit     TEXT    NOT NULL DEFAULT '',
    last_message    TEXT    NOT NULL DEFAULT '',
    auto_pull       INTEGER NOT NULL DEFAULT 0,
    last_pull       TEXT    DEFAULT NULL,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now')),
    FOREIGN KEY (project_id) REFERENCES projects(project_id) ON DELETE CASCADE
);

-- ═══════════════════════ deploy_queue ═══════════════════════
CREATE TABLE IF NOT EXISTS deploy_queue (
    queue_id        TEXT    PRIMARY KEY,
    project_id      TEXT    NOT NULL,
    user_id         INTEGER NOT NULL,
    priority        INTEGER NOT NULL DEFAULT 5,
    state           TEXT    NOT NULL DEFAULT 'waiting',
    attempts        INTEGER NOT NULL DEFAULT 0,
    message         TEXT    NOT NULL DEFAULT '',
    enqueued_at     TEXT    NOT NULL DEFAULT (datetime('now')),
    started_at      TEXT    DEFAULT NULL,
    finished_at     TEXT    DEFAULT NULL
);

-- ═══════════════════════ health_probes ═══════════════════════
CREATE TABLE IF NOT EXISTS health_probes (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id      TEXT    NOT NULL,
    url             TEXT    NOT NULL,
    status_code     INTEGER NOT NULL DEFAULT 0,
    latency_ms      REAL    NOT NULL DEFAULT 0,
    healthy         INTEGER NOT NULL DEFAULT 0,
    error           TEXT    NOT NULL DEFAULT '',
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ crash_reports ═══════════════════════
CREATE TABLE IF NOT EXISTS crash_reports (
    report_id       TEXT    PRIMARY KEY,
    project_id      TEXT    NOT NULL,
    user_id         INTEGER NOT NULL DEFAULT 0,
    exit_code       INTEGER DEFAULT NULL,
    signal_name     TEXT    NOT NULL DEFAULT '',
    runtime_sec     REAL    NOT NULL DEFAULT 0,
    tail_log        TEXT    NOT NULL DEFAULT '',
    diagnosis       TEXT    NOT NULL DEFAULT '',
    healed          INTEGER NOT NULL DEFAULT 0,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ port_allocations ═══════════════════════
CREATE TABLE IF NOT EXISTS port_allocations (
    port            INTEGER PRIMARY KEY,
    project_id      TEXT    NOT NULL,
    allocated_at    TEXT    NOT NULL DEFAULT (datetime('now')),
    released_at     TEXT    DEFAULT NULL,
    active          INTEGER NOT NULL DEFAULT 1
);

-- ═══════════════════════ bot_config ═══════════════════════
CREATE TABLE IF NOT EXISTS bot_config (
    key             TEXT    PRIMARY KEY,
    value           TEXT    NOT NULL DEFAULT '',
    value_type      TEXT    NOT NULL DEFAULT 'str',
    updated_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ rate_limit_hits ═══════════════════════
CREATE TABLE IF NOT EXISTS rate_limit_hits (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id         INTEGER NOT NULL,
    action          TEXT    NOT NULL DEFAULT '',
    hits            INTEGER NOT NULL DEFAULT 1,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ log_rotations ═══════════════════════
CREATE TABLE IF NOT EXISTS log_rotations (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id      TEXT    NOT NULL DEFAULT '',
    archive_path    TEXT    NOT NULL,
    size_bytes      INTEGER NOT NULL DEFAULT 0,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ═══════════════════════ indexes ═══════════════════════
CREATE INDEX IF NOT EXISTS idx_users_active      ON users(last_active DESC);
CREATE INDEX IF NOT EXISTS idx_projects_user     ON projects(user_id);
CREATE INDEX IF NOT EXISTS idx_projects_status   ON projects(status);
CREATE INDEX IF NOT EXISTS idx_projects_name     ON projects(project_name);
CREATE INDEX IF NOT EXISTS idx_shares_grantee    ON project_shares(grantee_id);
CREATE INDEX IF NOT EXISTS idx_shares_project    ON project_shares(project_id);
CREATE INDEX IF NOT EXISTS idx_deploylog_project ON deployment_logs(project_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_deploylog_user    ON deployment_logs(user_id);
CREATE INDEX IF NOT EXISTS idx_proclog_project   ON process_logs(project_id, id DESC);
CREATE INDEX IF NOT EXISTS idx_proclog_created   ON process_logs(created_at);
CREATE INDEX IF NOT EXISTS idx_fileops_user      ON file_operations(user_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_stats_created     ON system_stats(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_notif_user        ON notifications(user_id, is_read, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_tasks_active      ON scheduled_tasks(is_active, next_run);
CREATE INDEX IF NOT EXISTS idx_tasks_project     ON scheduled_tasks(project_id);
CREATE INDEX IF NOT EXISTS idx_backups_project   ON backups(project_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_audit_user        ON audit_log(user_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_audit_action      ON audit_log(action, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_env_project       ON env_vault(project_id);
CREATE INDEX IF NOT EXISTS idx_uptime_project    ON uptime_events(project_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_queue_state       ON deploy_queue(state, priority, enqueued_at);
CREATE INDEX IF NOT EXISTS idx_probe_project     ON health_probes(project_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_crash_project     ON crash_reports(project_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_ports_project     ON port_allocations(project_id, active);
CREATE INDEX IF NOT EXISTS idx_ratelimit_user    ON rate_limit_hits(user_id, created_at DESC);
"""

#: Column additions applied by `_migrate()` on databases created by older builds.
MIGRATIONS: Dict[int, Tuple[str, ...]] = {
    4: (
        "ALTER TABLE projects ADD COLUMN pgid INTEGER DEFAULT NULL",
        "ALTER TABLE projects ADD COLUMN venv_path TEXT DEFAULT NULL",
        "ALTER TABLE projects ADD COLUMN auto_heal INTEGER NOT NULL DEFAULT 1",
        "ALTER TABLE projects ADD COLUMN breaker_open INTEGER NOT NULL DEFAULT 0",
        "ALTER TABLE projects ADD COLUMN breaker_until TEXT DEFAULT NULL",
    ),
    5: (
        "ALTER TABLE projects ADD COLUMN health_url TEXT NOT NULL DEFAULT ''",
        "ALTER TABLE projects ADD COLUMN probe_enabled INTEGER NOT NULL DEFAULT 0",
        "ALTER TABLE projects ADD COLUMN probe_fails INTEGER NOT NULL DEFAULT 0",
        "ALTER TABLE projects ADD COLUMN size_bytes INTEGER NOT NULL DEFAULT 0",
        "ALTER TABLE users ADD COLUMN last_project TEXT DEFAULT NULL",
    ),
}


# ┌─────────────────────────────────────────────────────────────────────────────┐
# │                    SECTION 10 — DATABASE MANAGER (CORE)                     │
# └─────────────────────────────────────────────────────────────────────────────┘


class DatabaseManager:
    """
    Thread-safe SQLite access layer with async wrappers.

    Design notes that matter (legacy bugs B6, B12, B14):

    * One connection **per thread**, tracked in a registry so shutdown can close
      every one of them instead of leaking file handles.
    * ``initialize()`` is idempotent and only flips ``_ready`` after a fully
      successful run, so a failed first attempt can be retried.
    * WAL journalling plus a batched writer make per-log-line inserts cheap.
    * Every public sync method has an ``a*`` async twin that hops to a worker
      thread, so no handler ever blocks the event loop.
    """

    def __init__(self, db_path: Path = DATABASE_PATH) -> None:
        self.db_path: Path = db_path
        self._local = threading.local()
        self._registry_lock = threading.Lock()
        self._connections: List[sqlite3.Connection] = []
        self._write_lock = threading.RLock()
        self._ready: bool = False
        self.queries_run: int = 0
        self.write_errors: int = 0
        self.initialize()

    # ── connection plumbing ────────────────────────────────────────────────
    def _configure(self, conn: sqlite3.Connection) -> None:
        """Apply pragmas tuned for a small VPS with many short transactions."""
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        for pragma in (
            "PRAGMA journal_mode=WAL",
            "PRAGMA synchronous=NORMAL",
            "PRAGMA foreign_keys=ON",
            "PRAGMA temp_store=MEMORY",
            "PRAGMA cache_size=-16000",
            "PRAGMA busy_timeout=30000",
            "PRAGMA mmap_size=134217728",
        ):
            try:
                cursor.execute(pragma)
            except sqlite3.Error as exc:
                log.warning("Pragma failed (%s): %s", pragma, exc)
        cursor.close()

    def _connection(self) -> sqlite3.Connection:
        """Return this thread's connection, opening one on first use."""
        conn = getattr(self._local, "conn", None)
        if conn is not None:
            return conn
        try:
            conn = sqlite3.connect(
                str(self.db_path),
                timeout=30.0,
                check_same_thread=False,
                isolation_level=None,          # explicit transactions only
            )
        except sqlite3.Error as exc:
            log.critical("Cannot open database %s: %s", self.db_path, exc)
            raise
        self._configure(conn)
        self._local.conn = conn
        with self._registry_lock:
            self._connections.append(conn)
        log.debug("Opened SQLite connection on thread %s",
                  threading.current_thread().name)
        return conn

    @property
    def conn(self) -> sqlite3.Connection:
        """Thread-local connection handle."""
        return self._connection()

    @contextmanager
    def transaction(self):
        """
        Context manager wrapping BEGIN IMMEDIATE / COMMIT / ROLLBACK.

        Usage::

            with db.transaction() as cur:
                cur.execute(...)
                cur.execute(...)
        """
        conn = self._connection()
        with self._write_lock:
            cursor = conn.cursor()
            try:
                cursor.execute("BEGIN IMMEDIATE")
                yield cursor
                cursor.execute("COMMIT")
            except sqlite3.Error as exc:
                with suppress(sqlite3.Error):
                    cursor.execute("ROLLBACK")
                self.write_errors += 1
                log.error("Transaction rolled back: %s", exc)
                raise
            finally:
                cursor.close()

    # ── schema ─────────────────────────────────────────────────────────────
    def initialize(self) -> bool:
        """Create or migrate the schema. Safe to call repeatedly."""
        if self._ready:
            return True
        try:
            conn = self._connection()
            with self._write_lock:
                conn.executescript(SCHEMA_DDL)
            current = self._read_schema_version()
            if current < SCHEMA_VERSION:
                self._migrate(current)
            self._stamp_schema_version()
            self._ready = True
            log.info("Database ready at %s (schema v%d)", self.db_path, SCHEMA_VERSION)
            return True
        except sqlite3.Error as exc:
            self._ready = False
            log.critical("Database initialisation failed: %s", exc)
            state.note_warning(f"Database init failed: {exc}")
            return False

    def _read_schema_version(self) -> int:
        """Return the stored schema version (0 when the row is absent)."""
        try:
            row = self._connection().execute(
                "SELECT version FROM schema_version WHERE id = 1"
            ).fetchone()
            return int(row["version"]) if row else 0
        except sqlite3.Error as exc:
            log.warning("Could not read schema version: %s", exc)
            return 0

    def _stamp_schema_version(self) -> None:
        """Write the current schema version and bot version."""
        try:
            with self._write_lock:
                self._connection().execute(
                    "INSERT INTO schema_version (id, version, applied_at, bot_version) "
                    "VALUES (1, ?, datetime('now'), ?) "
                    "ON CONFLICT(id) DO UPDATE SET version = excluded.version, "
                    "applied_at = excluded.applied_at, "
                    "bot_version = excluded.bot_version",
                    (SCHEMA_VERSION, BOT_VERSION),
                )
        except sqlite3.Error as exc:
            log.error("Could not stamp schema version: %s", exc)

    def _migrate(self, from_version: int) -> None:
        """Apply incremental ALTER statements, ignoring already-present columns."""
        conn = self._connection()
        for version in sorted(MIGRATIONS):
            if version <= from_version:
                continue
            log.info("Applying database migration → v%d", version)
            for statement in MIGRATIONS[version]:
                try:
                    with self._write_lock:
                        conn.execute(statement)
                except sqlite3.OperationalError as exc:
                    if "duplicate column" in str(exc).lower():
                        log.debug("Migration step already applied: %s", statement)
                    else:
                        log.error("Migration step failed (%s): %s", statement, exc)
                except sqlite3.Error as exc:
                    log.error("Migration error (%s): %s", statement, exc)

    # ── synchronous primitives ─────────────────────────────────────────────
    def execute(self, query: str, params: Sequence[Any] = ()) -> int:
        """Run a write statement; returns lastrowid (0 when not applicable)."""
        conn = self._connection()
        with self._write_lock:
            try:
                cursor = conn.execute(query, tuple(params))
                self.queries_run += 1
                return int(cursor.lastrowid or 0)
            except sqlite3.Error as exc:
                self.write_errors += 1
                log.error("DB execute failed: %s | query=%s | params=%r",
                          exc, " ".join(query.split())[:220], params)
                return 0

    def executemany(self, query: str, rows: Sequence[Sequence[Any]]) -> int:
        """Batch-insert rows in a single transaction; returns the row count."""
        payload = [tuple(row) for row in rows]
        if not payload:
            return 0
        conn = self._connection()
        with self._write_lock:
            try:
                conn.execute("BEGIN IMMEDIATE")
                conn.executemany(query, payload)
                conn.execute("COMMIT")
                self.queries_run += len(payload)
                return len(payload)
            except sqlite3.Error as exc:
                with suppress(sqlite3.Error):
                    conn.execute("ROLLBACK")
                self.write_errors += 1
                log.error("DB executemany failed: %s | query=%s",
                          exc, " ".join(query.split())[:220])
                return 0

    def fetchone(self, query: str, params: Sequence[Any] = ()) -> Optional[sqlite3.Row]:
        """Return a single row, or None on empty result / error."""
        try:
            self.queries_run += 1
            return self._connection().execute(query, tuple(params)).fetchone()
        except sqlite3.Error as exc:
            log.error("DB fetchone failed: %s | query=%s",
                      exc, " ".join(query.split())[:220])
            return None

    def fetchall(self, query: str, params: Sequence[Any] = ()) -> List[sqlite3.Row]:
        """Return every matching row, or an empty list on error."""
        try:
            self.queries_run += 1
            return list(self._connection().execute(query, tuple(params)).fetchall())
        except sqlite3.Error as exc:
            log.error("DB fetchall failed: %s | query=%s",
                      exc, " ".join(query.split())[:220])
            return []

    def scalar(self, query: str, params: Sequence[Any] = (),
               default: Any = 0) -> Any:
        """Return the first column of the first row, or *default*."""
        row = self.fetchone(query, params)
        if row is None:
            return default
        value = row[0]
        return default if value is None else value

    def exists(self, query: str, params: Sequence[Any] = ()) -> bool:
        """True when the query yields at least one row."""
        return self.fetchone(query, params) is not None

    # ── async twins (invariant I3) ─────────────────────────────────────────
    async def aexecute(self, query: str, params: Sequence[Any] = ()) -> int:
        """Async wrapper around :meth:`execute`."""
        return await asyncio.to_thread(self.execute, query, params)

    async def aexecutemany(self, query: str,
                           rows: Sequence[Sequence[Any]]) -> int:
        """Async wrapper around :meth:`executemany`."""
        return await asyncio.to_thread(self.executemany, query, rows)

    async def afetchone(self, query: str,
                        params: Sequence[Any] = ()) -> Optional[sqlite3.Row]:
        """Async wrapper around :meth:`fetchone`."""
        return await asyncio.to_thread(self.fetchone, query, params)

    async def afetchall(self, query: str,
                        params: Sequence[Any] = ()) -> List[sqlite3.Row]:
        """Async wrapper around :meth:`fetchall`."""
        return await asyncio.to_thread(self.fetchall, query, params)

    async def ascalar(self, query: str, params: Sequence[Any] = (),
                      default: Any = 0) -> Any:
        """Async wrapper around :meth:`scalar`."""
        return await asyncio.to_thread(self.scalar, query, params, default)

    # ── key/value config table ─────────────────────────────────────────────
    def config_set(self, key: str, value: Any) -> None:
        """Persist a runtime setting in the ``bot_config`` table."""
        if isinstance(value, bool):
            kind, encoded = "bool", "1" if value else "0"
        elif isinstance(value, int):
            kind, encoded = "int", str(value)
        elif isinstance(value, float):
            kind, encoded = "float", repr(value)
        elif isinstance(value, (dict, list)):
            kind, encoded = "json", json.dumps(value, ensure_ascii=False)
        else:
            kind, encoded = "str", str(value)
        self.execute(
            "INSERT INTO bot_config (key, value, value_type, updated_at) "
            "VALUES (?, ?, ?, datetime('now')) "
            "ON CONFLICT(key) DO UPDATE SET value = excluded.value, "
            "value_type = excluded.value_type, updated_at = excluded.updated_at",
            (str(key), encoded, kind),
        )

    def config_get(self, key: str, default: Any = None) -> Any:
        """Read a runtime setting back with its original type."""
        row = self.fetchone(
            "SELECT value, value_type FROM bot_config WHERE key = ?", (str(key),)
        )
        if row is None:
            return default
        raw, kind = row["value"], row["value_type"]
        try:
            if kind == "bool":
                return raw == "1"
            if kind == "int":
                return int(raw)
            if kind == "float":
                return float(raw)
            if kind == "json":
                return json.loads(raw)
        except (TypeError, ValueError, json.JSONDecodeError) as exc:
            log.warning("config_get(%s): bad stored value (%s)", key, exc)
            return default
        return raw

    async def aconfig_set(self, key: str, value: Any) -> None:
        """Async wrapper around :meth:`config_set`."""
        await asyncio.to_thread(self.config_set, key, value)

    async def aconfig_get(self, key: str, default: Any = None) -> Any:
        """Async wrapper around :meth:`config_get`."""
        return await asyncio.to_thread(self.config_get, key, default)

    # ── maintenance ────────────────────────────────────────────────────────
    def size_bytes(self) -> int:
        """Database size on disk, including the WAL sidecar."""
        total = 0
        for suffix in ("", "-wal", "-shm"):
            candidate = Path(str(self.db_path) + suffix)
            with suppress(OSError):
                if candidate.exists():
                    total += candidate.stat().st_size
        return total

    def table_counts(self) -> Dict[str, int]:
        """Row count per table, for the database info screen."""
        counts: Dict[str, int] = {}
        rows = self.fetchall(
            "SELECT name FROM sqlite_master WHERE type='table' "
            "AND name NOT LIKE 'sqlite_%' ORDER BY name"
        )
        for row in rows:
            table = row["name"]
            counts[table] = int(self.scalar(f"SELECT COUNT(*) FROM {table}", (), 0))
        return counts

    def checkpoint(self) -> None:
        """Fold the WAL back into the main database file."""
        try:
            with self._write_lock:
                self._connection().execute("PRAGMA wal_checkpoint(TRUNCATE)")
            log.debug("WAL checkpoint complete")
        except sqlite3.Error as exc:
            log.warning("WAL checkpoint failed: %s", exc)

    def vacuum(self) -> bool:
        """Compact the database file. Blocking — run it from a worker thread."""
        try:
            with self._write_lock:
                self._connection().execute("VACUUM")
            log.info("Database vacuumed (%s)", UI.format_bytes(self.size_bytes()))
            return True
        except sqlite3.Error as exc:
            log.error("VACUUM failed: %s", exc)
            return False

    def integrity_check(self) -> str:
        """Run PRAGMA integrity_check and return its verdict."""
        row = self.fetchone("PRAGMA integrity_check")
        return str(row[0]) if row else "unknown"

    def backup_to(self, destination: Path) -> bool:
        """Take a consistent online backup using the SQLite backup API."""
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            with closing(sqlite3.connect(str(destination))) as target:
                with self._write_lock:
                    self._connection().backup(target)
            log.info("Database backed up to %s", destination)
            return True
        except (sqlite3.Error, OSError) as exc:
            log.error("Database backup failed: %s", exc)
            return False

    def cleanup(self, days: Optional[int] = None) -> Dict[str, int]:
        """Delete rows older than the retention window from volatile tables."""
        retention = int(days if days is not None else cfg.LOG_RETENTION_DAYS)
        if retention <= 0:
            return {}
        cutoff = f"-{retention} days"
        removed: Dict[str, int] = {}
        volatile = (
            "process_logs", "system_stats", "file_operations",
            "health_probes", "rate_limit_hits", "log_rotations",
        )
        for table in volatile:
            before = int(self.scalar(f"SELECT COUNT(*) FROM {table}", (), 0))
            self.execute(
                f"DELETE FROM {table} WHERE created_at < datetime('now', ?)",
                (cutoff,),
            )
            after = int(self.scalar(f"SELECT COUNT(*) FROM {table}", (), 0))
            if before - after:
                removed[table] = before - after
        # Read notifications are pruned more aggressively than the rest.
        self.execute(
            "DELETE FROM notifications WHERE is_read = 1 "
            "AND created_at < datetime('now', ?)",
            (f"-{max(3, retention // 2)} days",),
        )
        if removed:
            log.info("DB cleanup removed: %s",
                     ", ".join(f"{k}={v}" for k, v in removed.items()))
        return removed

    async def acleanup(self, days: Optional[int] = None) -> Dict[str, int]:
        """Async wrapper around :meth:`cleanup`."""
        return await asyncio.to_thread(self.cleanup, days)

    def close_all(self) -> None:
        """Checkpoint and close every thread connection (called on shutdown)."""
        self.checkpoint()
        with self._registry_lock:
            for conn in self._connections:
                with suppress(sqlite3.Error):
                    conn.close()
            closed = len(self._connections)
            self._connections.clear()
        self._local = threading.local()
        self._ready = False
        log.info("Closed %d database connection(s)", closed)

    def stats(self) -> Dict[str, Any]:
        """Diagnostics shown on the database screen."""
        return {
            "path": str(self.db_path),
            "size": self.size_bytes(),
            "schema_version": self._read_schema_version(),
            "ready": self._ready,
            "queries_run": self.queries_run,
            "write_errors": self.write_errors,
            "connections": len(self._connections),
            "tables": self.table_counts(),
        }


db = DatabaseManager()

# ══ END OF CHUNK 2 ══ NEXT: SECTION 11 — DB users & RBAC ══
# ══════════════════════════════════════════════════════════════════════════════
# ══ CHUNK 3 ══
# ══════════════════════════════════════════════════════════════════════════════
# Continues immediately after SECTION 10 (DatabaseManager / global `db`).
# Sections delivered in this chunk:
#   SECTION 11 — USERS, ROLES & RBAC
#   SECTION 12 — USER PREFERENCES & THEMES
#   SECTION 13 — QUOTAS & USAGE ACCOUNTING
#   SECTION 14 — PROJECT DATA ACCESS LAYER
#   SECTION 15 — PROJECT SHARING & COLLABORATION
#   SECTION 16 — AUDIT TRAIL
#   SECTION 17 — NOTIFICATION CENTRE
#   SECTION 18 — RATE LIMITER & FLOOD CONTROL
#   SECTION 19 — PORT ALLOCATOR
# ══════════════════════════════════════════════════════════════════════════════


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 11 — USERS, ROLES & RBAC
# ══════════════════════════════════════════════════════════════════════════════
# Legacy bug fixes addressed here:
#   B2  — legacy `is_user_authorized()` returned True for banned admins because
#         the ban flag was checked in a *separate* query that could race.  The
#         new implementation resolves role + ban state in a single row read.
#   B4  — legacy code compared `user_id` against `OWNER_ID` as a string in some
#         paths and as an int in others.  All identity is normalised to int.
#   B7  — legacy `upsert_user` overwrote `max_projects` on every command,
#         silently resetting operator-granted quota bumps.  Now the upsert only
#         touches volatile profile fields.
# ══════════════════════════════════════════════════════════════════════════════


class Role(enum.IntEnum):
    """
    Ordered privilege ladder.

    Integer ordering is meaningful: ``Role.ADMIN >= Role.USER`` is a valid
    privilege test.  Values are spaced by ten so intermediate tiers can be
    inserted in future schema versions without renumbering stored rows.
    """

    BANNED = 0
    GUEST = 10
    USER = 20
    PREMIUM = 30
    ADMIN = 40
    OWNER = 50

    @property
    def label(self) -> str:
        """Human-readable, title-cased role name."""
        return self.name.capitalize()

    @property
    def badge(self) -> str:
        """Emoji badge used throughout the UI."""
        return _ROLE_BADGES.get(self, "👤")

    @classmethod
    def parse(cls, raw: object, default: "Role" = None) -> "Role":
        """
        Coerce an arbitrary stored value into a :class:`Role`.

        Accepts ints, numeric strings and role names (case-insensitive).
        Unknown values fall back to *default* (``Role.USER`` when omitted).
        """
        fallback = cls.USER if default is None else default
        if isinstance(raw, Role):
            return raw
        if isinstance(raw, bool):
            return cls.ADMIN if raw else cls.USER
        if isinstance(raw, int):
            return cls._nearest(raw)
        if isinstance(raw, str):
            token = raw.strip()
            if not token:
                return fallback
            if token.lstrip("-").isdigit():
                return cls._nearest(int(token))
            upper = token.upper()
            for member in cls:
                if member.name == upper:
                    return member
            aliases = {
                "SUPERUSER": cls.OWNER,
                "ROOT": cls.OWNER,
                "MOD": cls.ADMIN,
                "MODERATOR": cls.ADMIN,
                "PRO": cls.PREMIUM,
                "VIP": cls.PREMIUM,
                "FREE": cls.USER,
                "MEMBER": cls.USER,
                "BLOCKED": cls.BANNED,
            }
            if upper in aliases:
                return aliases[upper]
        return fallback

    @classmethod
    def _nearest(cls, value: int) -> "Role":
        """Snap an arbitrary integer down to the closest defined tier."""
        best = cls.BANNED
        for member in cls:
            if value >= int(member):
                best = member
        return best


_ROLE_BADGES: Dict[Role, str] = {
    Role.BANNED: "🚫",
    Role.GUEST: "👥",
    Role.USER: "👤",
    Role.PREMIUM: "💎",
    Role.ADMIN: "🛡",
    Role.OWNER: "👑",
}


class Perm:
    """
    Namespace of permission identifiers.

    Permissions are plain strings so they can be persisted, logged and diffed
    without any serialisation ceremony.  Grouping is by dotted prefix.
    """

    # --- project lifecycle -------------------------------------------------
    PROJECT_CREATE = "project.create"
    PROJECT_VIEW = "project.view"
    PROJECT_EDIT = "project.edit"
    PROJECT_DELETE = "project.delete"
    PROJECT_DEPLOY = "project.deploy"
    PROJECT_STOP = "project.stop"
    PROJECT_SHARE = "project.share"
    PROJECT_ENV = "project.env"

    # --- files ------------------------------------------------------------
    FILE_READ = "file.read"
    FILE_WRITE = "file.write"
    FILE_DELETE = "file.delete"
    FILE_UPLOAD = "file.upload"
    FILE_DOWNLOAD = "file.download"

    # --- operations -------------------------------------------------------
    LOGS_VIEW = "logs.view"
    LOGS_STREAM = "logs.stream"
    BACKUP_CREATE = "backup.create"
    BACKUP_RESTORE = "backup.restore"
    SCHEDULE_MANAGE = "schedule.manage"
    DEPS_INSTALL = "deps.install"
    GIT_USE = "git.use"

    # --- elevated ---------------------------------------------------------
    ANALYTICS_GLOBAL = "analytics.global"
    USER_MANAGE = "user.manage"
    USER_BAN = "user.ban"
    QUOTA_MANAGE = "quota.manage"
    BROADCAST = "broadcast"
    AUDIT_VIEW = "audit.view"
    DB_MANAGE = "db.manage"
    CONFIG_EDIT = "config.edit"
    TERMINAL = "terminal"
    MAINTENANCE = "maintenance"

    @classmethod
    def all(cls) -> Tuple[str, ...]:
        """Return every declared permission string, sorted."""
        return tuple(
            sorted(
                value
                for key, value in vars(cls).items()
                if not key.startswith("_") and isinstance(value, str)
            )
        )


_BASE_USER_PERMS: FrozenSet[str] = frozenset(
    {
        Perm.PROJECT_CREATE,
        Perm.PROJECT_VIEW,
        Perm.PROJECT_EDIT,
        Perm.PROJECT_DELETE,
        Perm.PROJECT_DEPLOY,
        Perm.PROJECT_STOP,
        Perm.PROJECT_ENV,
        Perm.FILE_READ,
        Perm.FILE_WRITE,
        Perm.FILE_DELETE,
        Perm.FILE_UPLOAD,
        Perm.FILE_DOWNLOAD,
        Perm.LOGS_VIEW,
        Perm.LOGS_STREAM,
        Perm.BACKUP_CREATE,
        Perm.BACKUP_RESTORE,
        Perm.DEPS_INSTALL,
    }
)

_PREMIUM_PERMS: FrozenSet[str] = _BASE_USER_PERMS | frozenset(
    {
        Perm.PROJECT_SHARE,
        Perm.SCHEDULE_MANAGE,
        Perm.GIT_USE,
    }
)

_ADMIN_PERMS: FrozenSet[str] = _PREMIUM_PERMS | frozenset(
    {
        Perm.ANALYTICS_GLOBAL,
        Perm.USER_MANAGE,
        Perm.USER_BAN,
        Perm.QUOTA_MANAGE,
        Perm.BROADCAST,
        Perm.AUDIT_VIEW,
    }
)

_OWNER_PERMS: FrozenSet[str] = frozenset(Perm.all())

ROLE_PERMISSIONS: Dict[Role, FrozenSet[str]] = {
    Role.BANNED: frozenset(),
    Role.GUEST: frozenset({Perm.PROJECT_VIEW, Perm.LOGS_VIEW}),
    Role.USER: _BASE_USER_PERMS,
    Role.PREMIUM: _PREMIUM_PERMS,
    Role.ADMIN: _ADMIN_PERMS,
    Role.OWNER: _OWNER_PERMS,
}


@dataclasses.dataclass(slots=True)
class UserRecord:
    """In-memory projection of a row from the ``users`` table."""

    user_id: int
    username: str = ""
    first_name: str = ""
    last_name: str = ""
    role: Role = Role.USER
    is_banned: bool = False
    ban_reason: str = ""
    banned_at: str = ""
    language: str = "en"
    theme: str = "default"
    notifications_enabled: bool = True
    max_projects: int = 0
    total_deploys: int = 0
    warn_count: int = 0
    premium_until: str = ""
    timezone: str = "UTC"
    last_active: str = ""
    joined_at: str = ""
    settings: Dict[str, Any] = dataclasses.field(default_factory=dict)

    # ---------------------------------------------------------------- derived
    @property
    def display_name(self) -> str:
        """Best available human label for the user."""
        full = " ".join(p for p in (self.first_name, self.last_name) if p).strip()
        if full:
            return full
        if self.username:
            return f"@{self.username}"
        return f"User {self.user_id}"

    @property
    def mention(self) -> str:
        """HTML mention anchor safe for Telegram ``parse_mode=HTML``."""
        return f'<a href="tg://user?id={self.user_id}">{esc(self.display_name)}</a>'

    @property
    def handle(self) -> str:
        """``@username`` when known, otherwise the numeric id."""
        return f"@{self.username}" if self.username else str(self.user_id)

    @property
    def is_owner(self) -> bool:
        """True when this user holds the owner tier."""
        return self.role is Role.OWNER

    @property
    def is_admin(self) -> bool:
        """True for admin tier and above."""
        return self.role >= Role.ADMIN

    @property
    def is_premium(self) -> bool:
        """True when the user is premium tier or higher."""
        return self.role >= Role.PREMIUM

    @property
    def permissions(self) -> FrozenSet[str]:
        """Effective permission set, empty when banned."""
        if self.is_banned and self.role is not Role.OWNER:
            return frozenset()
        return ROLE_PERMISSIONS.get(self.role, frozenset())

    def has(self, permission: str) -> bool:
        """Return whether this user holds *permission*."""
        return permission in self.permissions

    def has_all(self, *permissions: str) -> bool:
        """Return whether this user holds every one of *permissions*."""
        owned = self.permissions
        return all(p in owned for p in permissions)

    def has_any(self, *permissions: str) -> bool:
        """Return whether this user holds at least one of *permissions*."""
        owned = self.permissions
        return any(p in owned for p in permissions)

    def project_limit(self) -> int:
        """Resolve the effective project ceiling for this user."""
        if self.max_projects > 0:
            return self.max_projects
        if self.role is Role.OWNER:
            return cfg.MAX_PROJECTS_OWNER
        if self.role >= Role.ADMIN:
            return cfg.MAX_PROJECTS_ADMIN
        if self.role >= Role.PREMIUM:
            return cfg.MAX_PROJECTS_PREMIUM
        return cfg.MAX_PROJECTS_PER_USER

    def to_dict(self) -> Dict[str, Any]:
        """Serialise to a plain JSON-safe dictionary."""
        payload = dataclasses.asdict(self)
        payload["role"] = int(self.role)
        payload["role_name"] = self.role.name
        payload["display_name"] = self.display_name
        payload["project_limit"] = self.project_limit()
        return payload

    # ------------------------------------------------------------ factories
    @classmethod
    def from_row(cls, row: Optional[Mapping[str, Any]]) -> Optional["UserRecord"]:
        """Build a record from an ``sqlite3.Row`` mapping, or ``None``."""
        if row is None:
            return None
        raw_settings = row["settings_json"] if "settings_json" in row.keys() else None
        try:
            settings = json.loads(raw_settings) if raw_settings else {}
            if not isinstance(settings, dict):
                settings = {}
        except (TypeError, ValueError):
            settings = {}
        return cls(
            user_id=int(row["user_id"]),
            username=str(row["username"] or ""),
            first_name=str(row["first_name"] or ""),
            last_name=str(row["last_name"] or ""),
            role=Role.parse(row["role"]),
            is_banned=bool(row["is_banned"]),
            ban_reason=str(row["ban_reason"] or ""),
            banned_at=str(row["banned_at"] or ""),
            language=str(row["language"] or "en"),
            theme=str(row["theme"] or "default"),
            notifications_enabled=bool(row["notifications_enabled"]),
            max_projects=int(row["max_projects"] or 0),
            total_deploys=int(row["total_deploys"] or 0),
            warn_count=int(row["warn_count"] or 0),
            premium_until=str(row["premium_until"] or ""),
            timezone=str(row["timezone"] or "UTC"),
            last_active=str(row["last_active"] or ""),
            joined_at=str(row["joined_at"] or ""),
            settings=settings,
        )

    @classmethod
    def synthetic_owner(cls, user_id: int) -> "UserRecord":
        """
        Build an in-memory owner record.

        Used as a fail-open path so a database outage can never lock the
        operator out of their own bot (legacy bug B2 companion).
        """
        return cls(
            user_id=int(user_id),
            first_name="Owner",
            role=Role.OWNER,
            max_projects=cfg.MAX_PROJECTS_OWNER,
            joined_at=utc_now_iso(),
            last_active=utc_now_iso(),
        )


class UserRepository:
    """
    Data-access object for the ``users`` table plus a short-lived read cache.

    The cache exists because RBAC is consulted on *every* update; without it a
    single button press triggered four identical ``SELECT`` statements in the
    legacy build.  Entries are invalidated explicitly on write and expire after
    :data:`cfg.USER_CACHE_TTL` seconds.
    """

    _CACHE_MAX = 2048

    def __init__(self, database: "DatabaseManager") -> None:
        self._db = database
        self._cache: "OrderedDict[int, Tuple[float, UserRecord]]" = OrderedDict()
        self._lock = threading.RLock()
        self._hits = 0
        self._misses = 0

    # ------------------------------------------------------------ cache glue
    def _cache_get(self, user_id: int) -> Optional[UserRecord]:
        """Return a live cached record, or ``None`` on miss/expiry."""
        with self._lock:
            entry = self._cache.get(user_id)
            if entry is None:
                self._misses += 1
                return None
            stamped, record = entry
            if (time.monotonic() - stamped) > cfg.USER_CACHE_TTL:
                self._cache.pop(user_id, None)
                self._misses += 1
                return None
            self._cache.move_to_end(user_id)
            self._hits += 1
            return record

    def _cache_put(self, record: UserRecord) -> None:
        """Insert or refresh *record* in the cache, evicting the oldest entry."""
        with self._lock:
            self._cache[record.user_id] = (time.monotonic(), record)
            self._cache.move_to_end(record.user_id)
            while len(self._cache) > self._CACHE_MAX:
                self._cache.popitem(last=False)

    def invalidate(self, user_id: Optional[int] = None) -> None:
        """Drop one user (or the whole table) from the cache."""
        with self._lock:
            if user_id is None:
                self._cache.clear()
            else:
                self._cache.pop(int(user_id), None)

    def cache_stats(self) -> Dict[str, Any]:
        """Return hit/miss counters for the diagnostics panel."""
        with self._lock:
            total = self._hits + self._misses
            ratio = (self._hits / total * 100.0) if total else 0.0
            return {
                "entries": len(self._cache),
                "hits": self._hits,
                "misses": self._misses,
                "hit_ratio": round(ratio, 2),
                "ttl": cfg.USER_CACHE_TTL,
            }

    # ------------------------------------------------------------------ read
    async def get(self, user_id: int, *, use_cache: bool = True) -> Optional[UserRecord]:
        """Fetch a single user record by numeric id."""
        uid = int(user_id)
        if use_cache:
            cached = self._cache_get(uid)
            if cached is not None:
                return cached
        row = await self._db.afetchone(
            "SELECT * FROM users WHERE user_id = ?", (uid,)
        )
        record = UserRecord.from_row(row)
        if record is not None:
            self._cache_put(record)
        return record

    async def get_or_owner(self, user_id: int) -> Optional[UserRecord]:
        """
        Fetch a user, synthesising an owner record when the DB has no row yet.

        Guarantees the configured owner is never locked out on a fresh install.
        """
        record = await self.get(user_id)
        if record is not None:
            return record
        if int(user_id) == int(cfg.OWNER_ID):
            return UserRecord.synthetic_owner(user_id)
        return None

    async def get_by_username(self, username: str) -> Optional[UserRecord]:
        """Resolve a user by ``@username`` (case-insensitive, ``@`` optional)."""
        handle = username.strip().lstrip("@").lower()
        if not handle:
            return None
        row = await self._db.afetchone(
            "SELECT * FROM users WHERE LOWER(username) = ? LIMIT 1", (handle,)
        )
        record = UserRecord.from_row(row)
        if record is not None:
            self._cache_put(record)
        return record

    async def resolve(self, token: str) -> Optional[UserRecord]:
        """Resolve a user from either a numeric id or an ``@username``."""
        token = (token or "").strip()
        if not token:
            return None
        if token.lstrip("-").isdigit():
            return await self.get(int(token))
        return await self.get_by_username(token)

    async def exists(self, user_id: int) -> bool:
        """Return whether a row exists for *user_id*."""
        return bool(
            await self._db.ascalar(
                "SELECT 1 FROM users WHERE user_id = ? LIMIT 1", (int(user_id),)
            )
        )

    # ----------------------------------------------------------------- write
    async def upsert(
        self,
        user_id: int,
        *,
        username: str = "",
        first_name: str = "",
        last_name: str = "",
        language_hint: str = "",
    ) -> UserRecord:
        """
        Register a user, or refresh their volatile Telegram profile fields.

        Only ``username``/``first_name``/``last_name``/``last_active`` are
        updated on an existing row.  Role, quota and preference columns are
        deliberately untouched — this was legacy bug B7, where every command
        reset operator-granted quota bumps back to the default.
        """
        uid = int(user_id)
        now = utc_now_iso()
        initial_role = Role.OWNER if uid == int(cfg.OWNER_ID) else Role.USER
        lang = (language_hint or "").split("-")[0].lower()
        if lang not in I18n.LANGUAGES:
            lang = cfg.DEFAULT_LANGUAGE

        await self._db.aexecute(
            """
            INSERT INTO users (
                user_id, username, first_name, last_name, role, is_banned,
                language, theme, notifications_enabled, max_projects,
                total_deploys, warn_count, timezone, last_active, joined_at,
                settings_json
            ) VALUES (?, ?, ?, ?, ?, 0, ?, 'default', 1, 0, 0, 0, 'UTC', ?, ?, '{}')
            ON CONFLICT(user_id) DO UPDATE SET
                username    = excluded.username,
                first_name  = excluded.first_name,
                last_name   = excluded.last_name,
                last_active = excluded.last_active
            """,
            (
                uid,
                username or "",
                first_name or "",
                last_name or "",
                int(initial_role),
                lang,
                now,
                now,
            ),
        )

        # Self-heal: the configured owner must always hold the owner tier even
        # if the row predates an OWNER_ID change.
        if uid == int(cfg.OWNER_ID):
            await self._db.aexecute(
                "UPDATE users SET role = ?, is_banned = 0 WHERE user_id = ? AND role < ?",
                (int(Role.OWNER), uid, int(Role.OWNER)),
            )

        self.invalidate(uid)
        record = await self.get(uid, use_cache=False)
        if record is None:  # pragma: no cover — only on catastrophic DB failure
            record = UserRecord(
                user_id=uid,
                username=username,
                first_name=first_name,
                last_name=last_name,
                role=initial_role,
            )
        await quotas.ensure(uid)
        return record

    async def touch(self, user_id: int) -> None:
        """Update ``last_active`` without disturbing the cached record."""
        await self._db.aexecute(
            "UPDATE users SET last_active = ? WHERE user_id = ?",
            (utc_now_iso(), int(user_id)),
        )

    async def set_role(
        self,
        user_id: int,
        role: Role,
        *,
        actor_id: Optional[int] = None,
    ) -> bool:
        """Assign *role* to a user; refuses to demote the configured owner."""
        uid = int(user_id)
        if uid == int(cfg.OWNER_ID) and role < Role.OWNER:
            log.warning("Refusing to demote configured owner %s", uid)
            return False
        before = await self.get(uid)
        if before is None:
            return False
        await self._db.aexecute(
            "UPDATE users SET role = ? WHERE user_id = ?", (int(role), uid)
        )
        self.invalidate(uid)
        await audit.record(
            actor_id if actor_id is not None else uid,
            AUDIT_ACTIONS["ROLE_CHANGE"],
            target=str(uid),
            detail=f"{before.role.name} -> {role.name}",
        )
        return True

    async def promote(self, user_id: int, *, actor_id: Optional[int] = None) -> bool:
        """Raise a user one tier, capped just below owner."""
        record = await self.get(user_id)
        if record is None:
            return False
        ladder = [Role.GUEST, Role.USER, Role.PREMIUM, Role.ADMIN]
        for candidate in ladder:
            if candidate > record.role:
                return await self.set_role(user_id, candidate, actor_id=actor_id)
        return False

    async def demote(self, user_id: int, *, actor_id: Optional[int] = None) -> bool:
        """Lower a user one tier, floored at guest."""
        record = await self.get(user_id)
        if record is None:
            return False
        ladder = [Role.ADMIN, Role.PREMIUM, Role.USER, Role.GUEST]
        for candidate in ladder:
            if candidate < record.role:
                return await self.set_role(user_id, candidate, actor_id=actor_id)
        return False

    async def grant_premium(
        self,
        user_id: int,
        days: int,
        *,
        actor_id: Optional[int] = None,
    ) -> Optional[str]:
        """
        Grant premium for *days* days and return the ISO expiry timestamp.

        Existing unexpired premium time is extended rather than replaced.
        """
        record = await self.get(user_id)
        if record is None:
            return None
        now = datetime.datetime.now(datetime.timezone.utc)
        base = now
        if record.premium_until:
            try:
                current = datetime.datetime.fromisoformat(record.premium_until)
                if current.tzinfo is None:
                    current = current.replace(tzinfo=datetime.timezone.utc)
                if current > now:
                    base = current
            except ValueError:
                base = now
        expiry = base + datetime.timedelta(days=max(1, int(days)))
        stamp = expiry.isoformat()
        await self._db.aexecute(
            "UPDATE users SET premium_until = ?, role = MAX(role, ?) WHERE user_id = ?",
            (stamp, int(Role.PREMIUM), int(user_id)),
        )
        self.invalidate(user_id)
        await quotas.apply_role_defaults(int(user_id), Role.PREMIUM)
        await audit.record(
            actor_id if actor_id is not None else int(user_id),
            AUDIT_ACTIONS["PREMIUM_GRANT"],
            target=str(user_id),
            detail=f"{days}d -> {stamp}",
        )
        await notifier.push(
            int(user_id),
            NOTIF_EVENTS["PREMIUM"],
            t(record.language, "notif.premium.title"),
            t(record.language, "notif.premium.body", days=days),
            level="success",
        )
        return stamp

    async def revoke_premium(
        self,
        user_id: int,
        *,
        actor_id: Optional[int] = None,
    ) -> bool:
        """Clear premium status, dropping the user back to the standard tier."""
        record = await self.get(user_id)
        if record is None:
            return False
        new_role = Role.USER if record.role == Role.PREMIUM else record.role
        await self._db.aexecute(
            "UPDATE users SET premium_until = '', role = ? WHERE user_id = ?",
            (int(new_role), int(user_id)),
        )
        self.invalidate(user_id)
        await quotas.apply_role_defaults(int(user_id), new_role)
        await audit.record(
            actor_id if actor_id is not None else int(user_id),
            AUDIT_ACTIONS["PREMIUM_REVOKE"],
            target=str(user_id),
        )
        return True

    async def expire_premium(self) -> int:
        """
        Demote every user whose premium window has closed.

        Returns the number of demotions performed.  Invoked by the maintenance
        job so premium never silently persists forever.
        """
        now = utc_now_iso()
        rows = await self._db.afetchall(
            """
            SELECT user_id FROM users
             WHERE role = ?
               AND premium_until != ''
               AND premium_until < ?
            """,
            (int(Role.PREMIUM), now),
        )
        demoted = 0
        for row in rows:
            uid = int(row["user_id"])
            await self._db.aexecute(
                "UPDATE users SET role = ?, premium_until = '' WHERE user_id = ?",
                (int(Role.USER), uid),
            )
            self.invalidate(uid)
            await quotas.apply_role_defaults(uid, Role.USER)
            await notifier.push(
                uid,
                NOTIF_EVENTS["PREMIUM"],
                "Premium expired",
                "Your premium window has ended. Standard limits now apply.",
                level="warning",
            )
            demoted += 1
        if demoted:
            log.info("Premium expiry sweep demoted %d user(s)", demoted)
        return demoted

    async def ban(
        self,
        user_id: int,
        reason: str = "",
        *,
        actor_id: Optional[int] = None,
    ) -> bool:
        """Ban a user.  The configured owner can never be banned."""
        uid = int(user_id)
        if uid == int(cfg.OWNER_ID):
            log.warning("Refusing to ban configured owner %s", uid)
            return False
        if not await self.exists(uid):
            return False
        await self._db.aexecute(
            "UPDATE users SET is_banned = 1, ban_reason = ?, banned_at = ? WHERE user_id = ?",
            (reason.strip()[:500], utc_now_iso(), uid),
        )
        self.invalidate(uid)
        rate_limiter.reset_user(uid)
        await audit.record(
            actor_id if actor_id is not None else uid,
            AUDIT_ACTIONS["USER_BAN"],
            target=str(uid),
            detail=reason.strip()[:200],
        )
        return True

    async def unban(self, user_id: int, *, actor_id: Optional[int] = None) -> bool:
        """Lift a ban and clear the offender's rate-limit history."""
        uid = int(user_id)
        if not await self.exists(uid):
            return False
        await self._db.aexecute(
            """
            UPDATE users
               SET is_banned = 0, ban_reason = '', banned_at = '', warn_count = 0
             WHERE user_id = ?
            """,
            (uid,),
        )
        self.invalidate(uid)
        rate_limiter.reset_user(uid)
        await audit.record(
            actor_id if actor_id is not None else uid,
            AUDIT_ACTIONS["USER_UNBAN"],
            target=str(uid),
        )
        return True

    async def warn(self, user_id: int, reason: str = "") -> int:
        """
        Increment a user's warning counter, auto-banning at the threshold.

        Returns the post-increment warning count.
        """
        uid = int(user_id)
        await self._db.aexecute(
            "UPDATE users SET warn_count = warn_count + 1 WHERE user_id = ?", (uid,)
        )
        self.invalidate(uid)
        count = int(
            await self._db.ascalar(
                "SELECT warn_count FROM users WHERE user_id = ?", (uid,)
            )
            or 0
        )
        await audit.record(uid, AUDIT_ACTIONS["USER_WARN"], detail=reason[:200])
        if count >= cfg.AUTO_BAN_WARN_THRESHOLD:
            await self.ban(uid, reason=f"Automatic: {count} warnings")
        return count

    async def set_max_projects(self, user_id: int, limit: int) -> bool:
        """Override a user's project ceiling (``0`` restores the role default)."""
        capped = clamp(int(limit), 0, cfg.MAX_PROJECTS_HARD_CAP)
        await self._db.aexecute(
            "UPDATE users SET max_projects = ? WHERE user_id = ?",
            (capped, int(user_id)),
        )
        self.invalidate(user_id)
        return True

    async def bump_deploys(self, user_id: int, amount: int = 1) -> None:
        """Increment the lifetime deployment counter."""
        await self._db.aexecute(
            "UPDATE users SET total_deploys = total_deploys + ? WHERE user_id = ?",
            (max(1, int(amount)), int(user_id)),
        )
        self.invalidate(user_id)

    async def update_profile_field(self, user_id: int, field: str, value: Any) -> bool:
        """
        Update a single whitelisted profile column.

        The whitelist is essential: *field* originates from callback data, and
        interpolating it into SQL unchecked was legacy bug B11.
        """
        allowed = {
            "language",
            "theme",
            "timezone",
            "notifications_enabled",
        }
        if field not in allowed:
            log.warning("Rejected profile update for non-whitelisted field %r", field)
            return False
        await self._db.aexecute(
            f"UPDATE users SET {field} = ? WHERE user_id = ?",  # noqa: S608 - whitelisted
            (value, int(user_id)),
        )
        self.invalidate(user_id)
        return True

    async def merge_settings(self, user_id: int, patch: Mapping[str, Any]) -> Dict[str, Any]:
        """Shallow-merge *patch* into the user's free-form settings blob."""
        record = await self.get(user_id)
        settings = dict(record.settings) if record else {}
        settings.update(dict(patch))
        await self._db.aexecute(
            "UPDATE users SET settings_json = ? WHERE user_id = ?",
            (json.dumps(settings, ensure_ascii=False), int(user_id)),
        )
        self.invalidate(user_id)
        return settings

    async def delete(self, user_id: int, *, actor_id: Optional[int] = None) -> bool:
        """
        Hard-delete a user and every dependent row.

        Project *directories* are intentionally left on disk; the caller is
        responsible for filesystem cleanup so an accidental delete remains
        recoverable.
        """
        uid = int(user_id)
        if uid == int(cfg.OWNER_ID):
            return False
        with self._db.transaction() as conn:
            for table, column in (
                ("user_prefs", "user_id"),
                ("quotas", "user_id"),
                ("notifications", "user_id"),
                ("project_shares", "user_id"),
                ("rate_limit_hits", "user_id"),
            ):
                conn.execute(f"DELETE FROM {table} WHERE {column} = ?", (uid,))
            conn.execute("DELETE FROM users WHERE user_id = ?", (uid,))
        self.invalidate(uid)
        await audit.record(
            actor_id if actor_id is not None else uid,
            AUDIT_ACTIONS["USER_DELETE"],
            target=str(uid),
        )
        return True

    # ------------------------------------------------------------ collections
    async def list_users(
        self,
        *,
        role: Optional[Role] = None,
        banned: Optional[bool] = None,
        limit: int = 50,
        offset: int = 0,
        order: str = "recent",
    ) -> List[UserRecord]:
        """List users with optional role/ban filters and stable ordering."""
        clauses: List[str] = []
        params: List[Any] = []
        if role is not None:
            clauses.append("role = ?")
            params.append(int(role))
        if banned is not None:
            clauses.append("is_banned = ?")
            params.append(1 if banned else 0)
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        order_sql = {
            "recent": "last_active DESC",
            "joined": "joined_at DESC",
            "deploys": "total_deploys DESC",
            "role": "role DESC, last_active DESC",
            "name": "LOWER(COALESCE(NULLIF(first_name, ''), username)) ASC",
        }.get(order, "last_active DESC")
        params.extend([max(1, int(limit)), max(0, int(offset))])
        rows = await self._db.afetchall(
            f"SELECT * FROM users {where} ORDER BY {order_sql} LIMIT ? OFFSET ?",
            tuple(params),
        )
        return [r for r in (UserRecord.from_row(row) for row in rows) if r is not None]

    async def search(self, term: str, limit: int = 25) -> List[UserRecord]:
        """Fuzzy search across id, username, first and last name."""
        needle = f"%{term.strip().lstrip('@').lower()}%"
        rows = await self._db.afetchall(
            """
            SELECT * FROM users
             WHERE LOWER(username) LIKE ?
                OR LOWER(first_name) LIKE ?
                OR LOWER(last_name) LIKE ?
                OR CAST(user_id AS TEXT) LIKE ?
             ORDER BY last_active DESC
             LIMIT ?
            """,
            (needle, needle, needle, needle, max(1, int(limit))),
        )
        return [r for r in (UserRecord.from_row(row) for row in rows) if r is not None]

    async def all_ids(self, *, include_banned: bool = False) -> List[int]:
        """Return every user id — the broadcast target list."""
        sql = "SELECT user_id FROM users"
        if not include_banned:
            sql += " WHERE is_banned = 0"
        sql += " ORDER BY user_id ASC"
        rows = await self._db.afetchall(sql)
        return [int(row["user_id"]) for row in rows]

    async def notifiable_ids(self, event: str) -> List[int]:
        """Return ids of users who accept notifications for *event*."""
        rows = await self._db.afetchall(
            "SELECT user_id FROM users WHERE is_banned = 0 AND notifications_enabled = 1"
        )
        result: List[int] = []
        for row in rows:
            uid = int(row["user_id"])
            if await prefs.accepts_event(uid, event):
                result.append(uid)
        return result

    async def count(self) -> int:
        """Total registered users."""
        return int(await self._db.ascalar("SELECT COUNT(*) FROM users") or 0)

    async def stats(self) -> Dict[str, Any]:
        """Aggregate user metrics for the admin dashboard."""
        total = await self.count()
        banned = int(
            await self._db.ascalar("SELECT COUNT(*) FROM users WHERE is_banned = 1") or 0
        )
        by_role: Dict[str, int] = {}
        for row in await self._db.afetchall(
            "SELECT role, COUNT(*) AS n FROM users GROUP BY role"
        ):
            by_role[Role.parse(row["role"]).name] = int(row["n"])
        cutoff_day = (
            datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=1)
        ).isoformat()
        cutoff_week = (
            datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=7)
        ).isoformat()
        active_day = int(
            await self._db.ascalar(
                "SELECT COUNT(*) FROM users WHERE last_active >= ?", (cutoff_day,)
            )
            or 0
        )
        active_week = int(
            await self._db.ascalar(
                "SELECT COUNT(*) FROM users WHERE last_active >= ?", (cutoff_week,)
            )
            or 0
        )
        new_week = int(
            await self._db.ascalar(
                "SELECT COUNT(*) FROM users WHERE joined_at >= ?", (cutoff_week,)
            )
            or 0
        )
        deploys = int(
            await self._db.ascalar("SELECT COALESCE(SUM(total_deploys), 0) FROM users") or 0
        )
        return {
            "total": total,
            "banned": banned,
            "active_24h": active_day,
            "active_7d": active_week,
            "new_7d": new_week,
            "total_deploys": deploys,
            "by_role": by_role,
            "cache": self.cache_stats(),
        }

    # ------------------------------------------------------------------ RBAC
    async def authorize(self, user_id: int) -> Tuple[bool, Optional[UserRecord], str]:
        """
        Single-query authorisation gate.

        Returns ``(allowed, record, reason)``.  *reason* is a translation key
        when access is denied and an empty string when granted.  Resolving the
        ban flag and the role from one row closes the legacy race (bug B2).
        """
        uid = int(user_id)
        record = await self.get_or_owner(uid)
        if record is None:
            if cfg.OPEN_REGISTRATION:
                return True, None, ""
            return False, None, "err.not_registered"
        if record.is_owner:
            return True, record, ""
        if record.is_banned:
            return False, record, "err.banned"
        if cfg.ALLOWLIST_ONLY and uid not in cfg.ALLOWED_USERS and not record.is_admin:
            return False, record, "err.not_allowlisted"
        if record.role <= Role.BANNED:
            return False, record, "err.no_access"
        return True, record, ""

    async def can(self, user_id: int, permission: str) -> bool:
        """Return whether *user_id* currently holds *permission*."""
        allowed, record, _ = await self.authorize(user_id)
        if not allowed or record is None:
            return False
        return record.has(permission)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 12 — USER PREFERENCES & THEMES
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(frozen=True, slots=True)
class PrefSpec:
    """Declarative description of one preference key."""

    key: str
    default: Any
    kind: str  # "bool" | "int" | "str" | "choice"
    label: str
    description: str = ""
    choices: Tuple[str, ...] = ()
    minimum: int = 0
    maximum: int = 0

    def coerce(self, raw: Any) -> Any:
        """Convert a stored string into the declared Python type."""
        if self.kind == "bool":
            if isinstance(raw, bool):
                return raw
            return str(raw).strip().lower() in {"1", "true", "yes", "on"}
        if self.kind == "int":
            try:
                value = int(raw)
            except (TypeError, ValueError):
                return self.default
            if self.maximum:
                return clamp(value, self.minimum, self.maximum)
            return max(self.minimum, value)
        if self.kind == "choice":
            token = str(raw)
            return token if token in self.choices else self.default
        return str(raw)

    def render(self, value: Any) -> str:
        """Format *value* for display in the settings menu."""
        if self.kind == "bool":
            return UI.toggle(bool(value))
        return str(value)


PREF_SPECS: Tuple[PrefSpec, ...] = (
    PrefSpec("language", "en", "choice", "Language", "Interface language",
             choices=("en", "hi")),
    PrefSpec("theme", "default", "choice", "Theme", "Visual style of panels",
             choices=("default", "compact", "neon", "mono", "minimal")),
    PrefSpec("timezone", "UTC", "str", "Timezone", "Used for all timestamps"),
    PrefSpec("notify_deploy", True, "bool", "Deploy alerts",
             "Notify on start, stop and restart"),
    PrefSpec("notify_crash", True, "bool", "Crash alerts",
             "Notify when a project dies unexpectedly"),
    PrefSpec("notify_heal", True, "bool", "Auto-heal alerts",
             "Notify when the watchdog repairs a project"),
    PrefSpec("notify_resource", True, "bool", "Resource alerts",
             "Notify on high CPU, RAM or disk usage"),
    PrefSpec("notify_quota", True, "bool", "Quota alerts",
             "Notify when approaching a quota ceiling"),
    PrefSpec("notify_backup", False, "bool", "Backup alerts",
             "Notify when scheduled backups complete"),
    PrefSpec("notify_digest", True, "bool", "Daily digest",
             "One summary message per day"),
    PrefSpec("confirm_destructive", True, "bool", "Confirm deletions",
             "Ask twice before deleting anything"),
    PrefSpec("compact_lists", False, "bool", "Compact lists",
             "Denser project and file listings"),
    PrefSpec("show_ids", False, "bool", "Show raw IDs",
             "Display project IDs alongside names"),
    PrefSpec("auto_restart_default", True, "bool", "Auto-restart default",
             "New projects restart on crash by default"),
    PrefSpec("log_tail_lines", 40, "int", "Log tail size",
             "Lines shown per log page", minimum=10, maximum=200),
    PrefSpec("page_size", 8, "int", "Page size",
             "Items per paginated screen", minimum=4, maximum=20),
    PrefSpec("stream_interval", 3, "int", "Stream refresh",
             "Seconds between live-log refreshes", minimum=2, maximum=30),
)

PREF_INDEX: Dict[str, PrefSpec] = {spec.key: spec for spec in PREF_SPECS}

PREF_EVENT_MAP: Dict[str, str] = {
    NOTIF_EVENTS["DEPLOY"]: "notify_deploy",
    NOTIF_EVENTS["STOP"]: "notify_deploy",
    NOTIF_EVENTS["CRASH"]: "notify_crash",
    NOTIF_EVENTS["HEAL"]: "notify_heal",
    NOTIF_EVENTS["RESOURCE"]: "notify_resource",
    NOTIF_EVENTS["QUOTA"]: "notify_quota",
    NOTIF_EVENTS["BACKUP"]: "notify_backup",
    NOTIF_EVENTS["DIGEST"]: "notify_digest",
}


class PreferenceStore:
    """
    Key/value preference store backed by ``user_prefs``.

    Values are persisted as text and coerced on read via :class:`PrefSpec`, so
    a schema change never breaks an existing row.  A per-user dictionary cache
    keeps the settings menu responsive.
    """

    def __init__(self, database: "DatabaseManager") -> None:
        self._db = database
        self._cache: Dict[int, Tuple[float, Dict[str, Any]]] = {}
        self._lock = threading.RLock()

    def invalidate(self, user_id: Optional[int] = None) -> None:
        """Drop cached preferences for one user, or for everybody."""
        with self._lock:
            if user_id is None:
                self._cache.clear()
            else:
                self._cache.pop(int(user_id), None)

    @staticmethod
    def defaults() -> Dict[str, Any]:
        """Return a fresh dictionary of every default value."""
        return {spec.key: spec.default for spec in PREF_SPECS}

    async def all(self, user_id: int) -> Dict[str, Any]:
        """Return the complete, coerced preference dictionary for a user."""
        uid = int(user_id)
        with self._lock:
            entry = self._cache.get(uid)
            if entry and (time.monotonic() - entry[0]) < cfg.PREF_CACHE_TTL:
                return dict(entry[1])

        values = self.defaults()
        rows = await self._db.afetchall(
            "SELECT pref_key, pref_value FROM user_prefs WHERE user_id = ?", (uid,)
        )
        for row in rows:
            key = str(row["pref_key"])
            spec = PREF_INDEX.get(key)
            if spec is None:
                continue
            values[key] = spec.coerce(row["pref_value"])

        # The canonical language/theme live on the users row; mirror them so
        # both surfaces agree (legacy bug B9 — divergent language settings).
        record = await users.get(uid)
        if record is not None:
            values["language"] = record.language or values["language"]
            values["theme"] = record.theme or values["theme"]
            values["timezone"] = record.timezone or values["timezone"]

        with self._lock:
            self._cache[uid] = (time.monotonic(), dict(values))
        return values

    async def get(self, user_id: int, key: str, default: Any = None) -> Any:
        """Read one preference value."""
        values = await self.all(user_id)
        if key in values:
            return values[key]
        spec = PREF_INDEX.get(key)
        return spec.default if spec is not None else default

    async def set(self, user_id: int, key: str, value: Any) -> bool:
        """Write one preference, mirroring mirrored keys onto ``users``."""
        spec = PREF_INDEX.get(key)
        if spec is None:
            log.warning("Ignoring unknown preference key %r", key)
            return False
        coerced = spec.coerce(value)
        stored = "1" if coerced is True else "0" if coerced is False else str(coerced)
        await self._db.aexecute(
            """
            INSERT INTO user_prefs (user_id, pref_key, pref_value, updated_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(user_id, pref_key) DO UPDATE SET
                pref_value = excluded.pref_value,
                updated_at = excluded.updated_at
            """,
            (int(user_id), key, stored, utc_now_iso()),
        )
        if key in {"language", "theme", "timezone"}:
            await users.update_profile_field(user_id, key, str(coerced))
        self.invalidate(user_id)
        return True

    async def toggle(self, user_id: int, key: str) -> bool:
        """Flip a boolean preference and return the new value."""
        spec = PREF_INDEX.get(key)
        if spec is None or spec.kind != "bool":
            return False
        current = bool(await self.get(user_id, key))
        await self.set(user_id, key, not current)
        return not current

    async def cycle(self, user_id: int, key: str) -> Any:
        """Advance a choice preference to the next option and return it."""
        spec = PREF_INDEX.get(key)
        if spec is None or spec.kind != "choice" or not spec.choices:
            return None
        current = str(await self.get(user_id, key))
        try:
            index = spec.choices.index(current)
        except ValueError:
            index = -1
        nxt = spec.choices[(index + 1) % len(spec.choices)]
        await self.set(user_id, key, nxt)
        return nxt

    async def step(self, user_id: int, key: str, delta: int) -> Any:
        """Nudge an integer preference by *delta*, respecting its bounds."""
        spec = PREF_INDEX.get(key)
        if spec is None or spec.kind != "int":
            return None
        current = int(await self.get(user_id, key))
        await self.set(user_id, key, current + int(delta))
        return await self.get(user_id, key)

    async def reset(self, user_id: int) -> None:
        """Delete every stored override, returning the user to defaults."""
        await self._db.aexecute(
            "DELETE FROM user_prefs WHERE user_id = ?", (int(user_id),)
        )
        await users.update_profile_field(user_id, "language", cfg.DEFAULT_LANGUAGE)
        await users.update_profile_field(user_id, "theme", "default")
        self.invalidate(user_id)

    async def language(self, user_id: int) -> str:
        """Resolve the active language code for a user."""
        record = await users.get(user_id)
        if record is not None and record.language in I18n.LANGUAGES:
            return record.language
        return cfg.DEFAULT_LANGUAGE

    async def accepts_event(self, user_id: int, event: str) -> bool:
        """Return whether the user wants notifications for *event*."""
        record = await users.get(user_id)
        if record is not None and not record.notifications_enabled:
            return False
        pref_key = PREF_EVENT_MAP.get(event)
        if pref_key is None:
            return True
        return bool(await self.get(user_id, pref_key))

    async def export(self, user_id: int) -> str:
        """Return the user's preferences as pretty-printed JSON."""
        return json.dumps(await self.all(user_id), indent=2, ensure_ascii=False)

    async def import_json(self, user_id: int, payload: str) -> Tuple[int, int]:
        """
        Import preferences from a JSON blob.

        Returns ``(applied, skipped)``.  Unknown keys are skipped rather than
        aborting the whole import.
        """
        try:
            data = json.loads(payload)
        except ValueError:
            return 0, 0
        if not isinstance(data, dict):
            return 0, 0
        applied = skipped = 0
        for key, value in data.items():
            if key in PREF_INDEX and await self.set(user_id, key, value):
                applied += 1
            else:
                skipped += 1
        return applied, skipped


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 13 — QUOTAS & USAGE ACCOUNTING
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class QuotaSnapshot:
    """Point-in-time view of one user's limits and consumption."""

    user_id: int
    max_projects: int = 0
    used_projects: int = 0
    max_storage_mb: int = 0
    used_storage_mb: float = 0.0
    max_runtime_min: int = 0
    used_runtime_min: float = 0.0
    max_deploys_day: int = 0
    used_deploys_day: int = 0
    max_upload_mb: int = 0
    max_processes: int = 0
    used_processes: int = 0
    period_start: str = ""

    # ------------------------------------------------------------- computed
    def ratio(self, used: float, limit: float) -> float:
        """Fraction of *limit* consumed, clamped to ``0.0``–``1.0``."""
        if limit <= 0:
            return 0.0
        return min(1.0, max(0.0, used / limit))

    @property
    def project_ratio(self) -> float:
        """Project-slot utilisation."""
        return self.ratio(self.used_projects, self.max_projects)

    @property
    def storage_ratio(self) -> float:
        """Disk utilisation."""
        return self.ratio(self.used_storage_mb, self.max_storage_mb)

    @property
    def runtime_ratio(self) -> float:
        """Monthly runtime utilisation."""
        return self.ratio(self.used_runtime_min, self.max_runtime_min)

    @property
    def deploy_ratio(self) -> float:
        """Daily deploy utilisation."""
        return self.ratio(self.used_deploys_day, self.max_deploys_day)

    @property
    def worst_ratio(self) -> float:
        """Highest utilisation across all tracked dimensions."""
        return max(
            self.project_ratio,
            self.storage_ratio,
            self.runtime_ratio,
            self.deploy_ratio,
        )

    @property
    def pressure(self) -> str:
        """Coarse pressure label driving the badge colour."""
        worst = self.worst_ratio
        if worst >= 1.0:
            return "exhausted"
        if worst >= 0.9:
            return "critical"
        if worst >= 0.75:
            return "high"
        if worst >= 0.4:
            return "moderate"
        return "healthy"

    def render(self, width: int = 14) -> str:
        """Render a multi-line HTML quota panel."""
        lines = [
            UI.kv(
                "Projects",
                f"{UI.bar(self.project_ratio, width)} "
                f"{self.used_projects}/{self.max_projects}",
            ),
            UI.kv(
                "Storage",
                f"{UI.bar(self.storage_ratio, width)} "
                f"{UI.fmt_mb(self.used_storage_mb)}/{UI.fmt_mb(self.max_storage_mb)}",
            ),
            UI.kv(
                "Runtime",
                f"{UI.bar(self.runtime_ratio, width)} "
                f"{int(self.used_runtime_min)}/{self.max_runtime_min} min",
            ),
            UI.kv(
                "Deploys today",
                f"{UI.bar(self.deploy_ratio, width)} "
                f"{self.used_deploys_day}/{self.max_deploys_day}",
            ),
            UI.kv("Processes", f"{self.used_processes}/{self.max_processes}"),
            UI.kv("Max upload", UI.fmt_mb(self.max_upload_mb)),
            UI.kv("Pressure", self.pressure.upper()),
        ]
        return "\n".join(lines)

    def to_dict(self) -> Dict[str, Any]:
        """JSON-safe projection including derived ratios."""
        payload = dataclasses.asdict(self)
        payload.update(
            {
                "project_ratio": round(self.project_ratio, 4),
                "storage_ratio": round(self.storage_ratio, 4),
                "runtime_ratio": round(self.runtime_ratio, 4),
                "deploy_ratio": round(self.deploy_ratio, 4),
                "pressure": self.pressure,
            }
        )
        return payload


class QuotaDenied(Exception):
    """Raised when an operation would exceed a quota ceiling."""

    def __init__(self, dimension: str, message: str, snapshot: QuotaSnapshot) -> None:
        super().__init__(message)
        self.dimension = dimension
        self.message = message
        self.snapshot = snapshot


class QuotaManager:
    """
    Enforces per-user resource ceilings.

    Every limit lives in the ``quotas`` table so an operator can raise a single
    user's allowance without redeploying.  Rows are lazily created with
    role-appropriate defaults by :meth:`ensure`.
    """

    ROLE_DEFAULTS: Dict[Role, Dict[str, int]] = {
        Role.GUEST: {
            "max_projects": 1,
            "max_storage_mb": 64,
            "max_runtime_min": 300,
            "max_deploys_day": 5,
            "max_upload_mb": 8,
            "max_processes": 1,
        },
        Role.USER: {
            "max_projects": cfg.MAX_PROJECTS_PER_USER,
            "max_storage_mb": cfg.QUOTA_STORAGE_MB,
            "max_runtime_min": cfg.QUOTA_RUNTIME_MIN,
            "max_deploys_day": cfg.QUOTA_DEPLOYS_DAY,
            "max_upload_mb": cfg.MAX_UPLOAD_SIZE_MB,
            "max_processes": cfg.QUOTA_PROCESSES,
        },
        Role.PREMIUM: {
            "max_projects": cfg.MAX_PROJECTS_PREMIUM,
            "max_storage_mb": cfg.QUOTA_STORAGE_MB * 4,
            "max_runtime_min": cfg.QUOTA_RUNTIME_MIN * 6,
            "max_deploys_day": cfg.QUOTA_DEPLOYS_DAY * 4,
            "max_upload_mb": cfg.MAX_UPLOAD_SIZE_MB,
            "max_processes": cfg.QUOTA_PROCESSES * 3,
        },
        Role.ADMIN: {
            "max_projects": cfg.MAX_PROJECTS_ADMIN,
            "max_storage_mb": cfg.QUOTA_STORAGE_MB * 10,
            "max_runtime_min": 0,
            "max_deploys_day": 0,
            "max_upload_mb": cfg.MAX_UPLOAD_SIZE_MB,
            "max_processes": cfg.QUOTA_PROCESSES * 6,
        },
        Role.OWNER: {
            "max_projects": cfg.MAX_PROJECTS_OWNER,
            "max_storage_mb": 0,
            "max_runtime_min": 0,
            "max_deploys_day": 0,
            "max_upload_mb": cfg.MAX_UPLOAD_SIZE_MB,
            "max_processes": 0,
        },
    }

    UNLIMITED_SENTINEL = 10**9

    def __init__(self, database: "DatabaseManager") -> None:
        self._db = database
        self._storage_cache: Dict[int, Tuple[float, float]] = {}
        self._lock = threading.RLock()

    # ----------------------------------------------------------- row helpers
    @staticmethod
    def _period_start() -> str:
        """First instant of the current accounting month, ISO-formatted."""
        now = datetime.datetime.now(datetime.timezone.utc)
        return now.replace(
            day=1, hour=0, minute=0, second=0, microsecond=0
        ).isoformat()

    def _defaults_for(self, role: Role) -> Dict[str, int]:
        """Resolve the default limit dictionary for *role*."""
        for tier in (Role.OWNER, Role.ADMIN, Role.PREMIUM, Role.USER, Role.GUEST):
            if role >= tier and tier in self.ROLE_DEFAULTS:
                return dict(self.ROLE_DEFAULTS[tier])
        return dict(self.ROLE_DEFAULTS[Role.USER])

    async def ensure(self, user_id: int, role: Optional[Role] = None) -> None:
        """Create the quota row for a user when it does not yet exist."""
        uid = int(user_id)
        if await self._db.ascalar(
            "SELECT 1 FROM quotas WHERE user_id = ? LIMIT 1", (uid,)
        ):
            return
        if role is None:
            record = await users.get(uid)
            role = record.role if record else Role.USER
        limits = self._defaults_for(role)
        await self._db.aexecute(
            """
            INSERT OR IGNORE INTO quotas (
                user_id, max_projects, max_storage_mb, max_runtime_min,
                max_deploys_day, max_upload_mb, max_processes,
                used_runtime_min, used_deploys_day, deploy_day_key,
                period_start, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, 0, 0, ?, ?, ?)
            """,
            (
                uid,
                limits["max_projects"],
                limits["max_storage_mb"],
                limits["max_runtime_min"],
                limits["max_deploys_day"],
                limits["max_upload_mb"],
                limits["max_processes"],
                self._today_key(),
                self._period_start(),
                utc_now_iso(),
            ),
        )

    async def apply_role_defaults(self, user_id: int, role: Role) -> None:
        """Rewrite a user's limits to the defaults for *role*."""
        await self.ensure(user_id, role)
        limits = self._defaults_for(role)
        await self._db.aexecute(
            """
            UPDATE quotas
               SET max_projects = ?, max_storage_mb = ?, max_runtime_min = ?,
                   max_deploys_day = ?, max_upload_mb = ?, max_processes = ?,
                   updated_at = ?
             WHERE user_id = ?
            """,
            (
                limits["max_projects"],
                limits["max_storage_mb"],
                limits["max_runtime_min"],
                limits["max_deploys_day"],
                limits["max_upload_mb"],
                limits["max_processes"],
                utc_now_iso(),
                int(user_id),
            ),
        )

    @staticmethod
    def _today_key() -> str:
        """UTC calendar-day key used to roll the daily deploy counter."""
        return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")

    def _effective(self, raw: Any, fallback: int) -> int:
        """Translate ``0`` (meaning *unlimited*) into a huge sentinel."""
        value = int(raw or 0)
        if value <= 0:
            return self.UNLIMITED_SENTINEL if fallback <= 0 else fallback
        return value

    # ---------------------------------------------------------------- reads
    async def snapshot(self, user_id: int, *, refresh_storage: bool = False) -> QuotaSnapshot:
        """Build a :class:`QuotaSnapshot` for *user_id*."""
        uid = int(user_id)
        await self.ensure(uid)
        await self._roll_daily(uid)
        row = await self._db.afetchone("SELECT * FROM quotas WHERE user_id = ?", (uid,))
        record = await users.get(uid)
        role = record.role if record else Role.USER
        defaults = self._defaults_for(role)

        used_projects = int(
            await self._db.ascalar(
                "SELECT COUNT(*) FROM projects WHERE user_id = ?", (uid,)
            )
            or 0
        )
        used_processes = int(
            await self._db.ascalar(
                "SELECT COUNT(*) FROM projects WHERE user_id = ? AND status = 'running'",
                (uid,),
            )
            or 0
        )
        storage = await self.storage_used_mb(uid, refresh=refresh_storage)

        limit_projects = record.project_limit() if record else defaults["max_projects"]
        if row is not None and int(row["max_projects"] or 0) > 0:
            limit_projects = int(row["max_projects"])

        return QuotaSnapshot(
            user_id=uid,
            max_projects=limit_projects,
            used_projects=used_projects,
            max_storage_mb=self._effective(
                row["max_storage_mb"] if row else 0, defaults["max_storage_mb"]
            ),
            used_storage_mb=storage,
            max_runtime_min=self._effective(
                row["max_runtime_min"] if row else 0, defaults["max_runtime_min"]
            ),
            used_runtime_min=float(row["used_runtime_min"] or 0.0) if row else 0.0,
            max_deploys_day=self._effective(
                row["max_deploys_day"] if row else 0, defaults["max_deploys_day"]
            ),
            used_deploys_day=int(row["used_deploys_day"] or 0) if row else 0,
            max_upload_mb=self._effective(
                row["max_upload_mb"] if row else 0, defaults["max_upload_mb"]
            ),
            max_processes=self._effective(
                row["max_processes"] if row else 0, defaults["max_processes"]
            ),
            used_processes=used_processes,
            period_start=str(row["period_start"]) if row else self._period_start(),
        )

    async def storage_used_mb(self, user_id: int, *, refresh: bool = False) -> float:
        """
        Return megabytes consumed by a user's project directories.

        Directory walks are expensive, so results are memoised for
        :data:`cfg.QUOTA_STORAGE_CACHE_TTL` seconds unless *refresh* is set.
        """
        uid = int(user_id)
        with self._lock:
            entry = self._storage_cache.get(uid)
            if (
                entry
                and not refresh
                and (time.monotonic() - entry[0]) < cfg.QUOTA_STORAGE_CACHE_TTL
            ):
                return entry[1]

        rows = await self._db.afetchall(
            "SELECT directory FROM projects WHERE user_id = ?", (uid,)
        )
        paths = [str(row["directory"]) for row in rows if row["directory"]]
        total = await asyncio.to_thread(self._sum_paths, paths)
        megabytes = total / (1024 * 1024)
        with self._lock:
            self._storage_cache[uid] = (time.monotonic(), megabytes)
        return megabytes

    @staticmethod
    def _sum_paths(paths: Sequence[str]) -> int:
        """Blocking helper: total byte size of every file under *paths*."""
        total = 0
        for raw in paths:
            root = pathlib.Path(raw)
            if not root.exists():
                continue
            for dirpath, dirnames, filenames in os.walk(root, onerror=lambda _e: None):
                dirnames[:] = [
                    d for d in dirnames if d not in cfg.STORAGE_SKIP_DIRS
                ]
                for name in filenames:
                    try:
                        total += os.path.getsize(os.path.join(dirpath, name))
                    except OSError:
                        continue
        return total

    def invalidate_storage(self, user_id: Optional[int] = None) -> None:
        """Force the next storage read to re-walk the filesystem."""
        with self._lock:
            if user_id is None:
                self._storage_cache.clear()
            else:
                self._storage_cache.pop(int(user_id), None)

    # --------------------------------------------------------------- writes
    async def _roll_daily(self, user_id: int) -> None:
        """Reset the daily deploy counter when the UTC day has changed."""
        today = self._today_key()
        row = await self._db.afetchone(
            "SELECT deploy_day_key FROM quotas WHERE user_id = ?", (int(user_id),)
        )
        if row is None:
            return
        if str(row["deploy_day_key"] or "") != today:
            await self._db.aexecute(
                """
                UPDATE quotas
                   SET used_deploys_day = 0, deploy_day_key = ?, updated_at = ?
                 WHERE user_id = ?
                """,
                (today, utc_now_iso(), int(user_id)),
            )

    async def set_limit(self, user_id: int, dimension: str, value: int) -> bool:
        """Set one quota ceiling (``0`` means unlimited)."""
        columns = {
            "projects": "max_projects",
            "storage": "max_storage_mb",
            "runtime": "max_runtime_min",
            "deploys": "max_deploys_day",
            "upload": "max_upload_mb",
            "processes": "max_processes",
        }
        column = columns.get(dimension)
        if column is None:
            return False
        await self.ensure(user_id)
        await self._db.aexecute(
            f"UPDATE quotas SET {column} = ?, updated_at = ? WHERE user_id = ?",  # noqa: S608
            (max(0, int(value)), utc_now_iso(), int(user_id)),
        )
        if dimension == "projects":
            await users.set_max_projects(user_id, value)
        return True

    async def add_runtime(self, user_id: int, minutes: float) -> None:
        """Accrue consumed runtime minutes against the monthly allowance."""
        if minutes <= 0:
            return
        await self.ensure(user_id)
        await self._db.aexecute(
            """
            UPDATE quotas
               SET used_runtime_min = used_runtime_min + ?, updated_at = ?
             WHERE user_id = ?
            """,
            (round(float(minutes), 3), utc_now_iso(), int(user_id)),
        )

    async def add_deploy(self, user_id: int) -> None:
        """Record one deploy against today's allowance."""
        await self.ensure(user_id)
        await self._roll_daily(user_id)
        await self._db.aexecute(
            """
            UPDATE quotas
               SET used_deploys_day = used_deploys_day + 1, updated_at = ?
             WHERE user_id = ?
            """,
            (utc_now_iso(), int(user_id)),
        )

    async def reset_period(self, user_id: Optional[int] = None) -> int:
        """Zero the monthly runtime counters; returns rows affected."""
        start = self._period_start()
        if user_id is None:
            await self._db.aexecute(
                """
                UPDATE quotas
                   SET used_runtime_min = 0, period_start = ?, updated_at = ?
                 WHERE period_start < ?
                """,
                (start, utc_now_iso(), start),
            )
            return int(
                await self._db.ascalar(
                    "SELECT COUNT(*) FROM quotas WHERE period_start = ?", (start,)
                )
                or 0
            )
        await self._db.aexecute(
            """
            UPDATE quotas
               SET used_runtime_min = 0, period_start = ?, updated_at = ?
             WHERE user_id = ?
            """,
            (start, utc_now_iso(), int(user_id)),
        )
        return 1

    # ------------------------------------------------------------ assertions
    async def check_new_project(self, user_id: int) -> QuotaSnapshot:
        """Raise :class:`QuotaDenied` if the user cannot create a project."""
        snap = await self.snapshot(user_id)
        if snap.used_projects >= snap.max_projects:
            raise QuotaDenied(
                "projects",
                f"Project limit reached ({snap.used_projects}/{snap.max_projects}). "
                "Delete an existing project or request a higher quota.",
                snap,
            )
        return snap

    async def check_upload(self, user_id: int, size_bytes: int) -> QuotaSnapshot:
        """Validate an upload against both the per-file and storage limits."""
        snap = await self.snapshot(user_id)
        size_mb = size_bytes / (1024 * 1024)
        if size_mb > snap.max_upload_mb:
            raise QuotaDenied(
                "upload",
                f"File is {UI.fmt_mb(size_mb)}; your per-file limit is "
                f"{UI.fmt_mb(snap.max_upload_mb)}.",
                snap,
            )
        if (snap.used_storage_mb + size_mb) > snap.max_storage_mb:
            free = max(0.0, snap.max_storage_mb - snap.used_storage_mb)
            raise QuotaDenied(
                "storage",
                f"Not enough storage: {UI.fmt_mb(free)} free, "
                f"{UI.fmt_mb(size_mb)} needed.",
                snap,
            )
        return snap

    async def check_deploy(self, user_id: int) -> QuotaSnapshot:
        """Validate a deploy against the daily, runtime and process limits."""
        snap = await self.snapshot(user_id)
        if snap.used_deploys_day >= snap.max_deploys_day:
            raise QuotaDenied(
                "deploys",
                f"Daily deploy limit reached ({snap.max_deploys_day}). "
                "The counter resets at 00:00 UTC.",
                snap,
            )
        if snap.used_processes >= snap.max_processes:
            raise QuotaDenied(
                "processes",
                f"Concurrent process limit reached ({snap.max_processes}). "
                "Stop a running project first.",
                snap,
            )
        if snap.used_runtime_min >= snap.max_runtime_min:
            raise QuotaDenied(
                "runtime",
                f"Monthly runtime exhausted ({int(snap.used_runtime_min)}/"
                f"{snap.max_runtime_min} min).",
                snap,
            )
        return snap

    async def warn_if_near_limit(self, user_id: int) -> None:
        """Emit a one-shot notification when a user crosses 90 % on any axis."""
        snap = await self.snapshot(user_id)
        if snap.worst_ratio < 0.9:
            return
        marker = f"quota_warn:{self._today_key()}"
        record = await users.get(user_id)
        if record and record.settings.get("last_quota_warn") == marker:
            return
        await notifier.push(
            user_id,
            NOTIF_EVENTS["QUOTA"],
            "Quota nearly exhausted",
            f"You are at {UI.pct(snap.worst_ratio)} of at least one limit.\n"
            f"{snap.render()}",
            level="warning",
        )
        await users.merge_settings(user_id, {"last_quota_warn": marker})

    async def global_usage(self) -> Dict[str, Any]:
        """Aggregate quota consumption across every user."""
        row = await self._db.afetchone(
            """
            SELECT COUNT(*)                      AS rows_n,
                   COALESCE(SUM(used_runtime_min), 0) AS runtime,
                   COALESCE(SUM(used_deploys_day), 0) AS deploys
              FROM quotas
            """
        )
        projects_total = int(await self._db.ascalar("SELECT COUNT(*) FROM projects") or 0)
        running_total = int(
            await self._db.ascalar(
                "SELECT COUNT(*) FROM projects WHERE status = 'running'"
            )
            or 0
        )
        return {
            "quota_rows": int(row["rows_n"]) if row else 0,
            "runtime_minutes": float(row["runtime"]) if row else 0.0,
            "deploys_today": int(row["deploys"]) if row else 0,
            "projects": projects_total,
            "running": running_total,
        }


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 14 — PROJECT DATA ACCESS LAYER
# ══════════════════════════════════════════════════════════════════════════════


class ProjectStatus(str, enum.Enum):
    """Canonical lifecycle states for a hosted project."""

    CREATED = "created"
    STOPPED = "stopped"
    STARTING = "starting"
    RUNNING = "running"
    STOPPING = "stopping"
    CRASHED = "crashed"
    ERROR = "error"
    QUEUED = "queued"
    BUILDING = "building"
    SUSPENDED = "suspended"

    @property
    def badge(self) -> str:
        """Emoji badge for this state."""
        return STATUS_BADGES.get(self.value, "⚪")

    @property
    def is_live(self) -> bool:
        """True when the state implies an OS process should exist."""
        return self in {
            ProjectStatus.RUNNING,
            ProjectStatus.STARTING,
            ProjectStatus.STOPPING,
        }

    @property
    def is_faulted(self) -> bool:
        """True for terminal failure states."""
        return self in {ProjectStatus.CRASHED, ProjectStatus.ERROR}

    @classmethod
    def parse(cls, raw: object) -> "ProjectStatus":
        """Coerce a stored string into a member, defaulting to ``STOPPED``."""
        token = str(raw or "").strip().lower()
        for member in cls:
            if member.value == token:
                return member
        legacy = {"active": cls.RUNNING, "dead": cls.CRASHED, "idle": cls.STOPPED}
        return legacy.get(token, cls.STOPPED)


@dataclasses.dataclass(slots=True)
class ProjectRecord:
    """In-memory projection of a row from the ``projects`` table."""

    project_id: str
    user_id: int
    name: str
    project_type: str = "python"
    main_file: str = ""
    directory: str = ""
    description: str = ""
    status: ProjectStatus = ProjectStatus.CREATED
    pid: int = 0
    pgid: int = 0
    port: int = 0
    venv_path: str = ""
    health_url: str = ""
    auto_restart: bool = True
    auto_heal: bool = True
    restart_count: int = 0
    max_restarts: int = 5
    deploy_count: int = 0
    error_count: int = 0
    total_runtime: float = 0.0
    created_at: str = ""
    updated_at: str = ""
    last_deployed: str = ""
    last_stopped: str = ""
    config: Dict[str, Any] = dataclasses.field(default_factory=dict)

    # -------------------------------------------------------------- derived
    @property
    def path(self) -> pathlib.Path:
        """Project root as a :class:`pathlib.Path`."""
        return pathlib.Path(self.directory)

    @property
    def badge(self) -> str:
        """Status badge emoji."""
        return self.status.badge

    @property
    def type_badge(self) -> str:
        """Runtime badge emoji."""
        return TYPE_BADGES.get(self.project_type, "📦")

    @property
    def short(self) -> str:
        """Abbreviated project id for compact displays."""
        return self.project_id[:8]

    @property
    def is_running(self) -> bool:
        """True when the DB believes the project is live."""
        return self.status is ProjectStatus.RUNNING

    @property
    def can_auto_restart(self) -> bool:
        """True when the watchdog is still allowed to revive this project."""
        return (
            self.auto_restart
            and self.status is not ProjectStatus.SUSPENDED
            and (self.max_restarts <= 0 or self.restart_count < self.max_restarts)
        )

    def title(self, *, show_id: bool = False) -> str:
        """Formatted one-line title for lists and headers."""
        base = f"{self.badge} {self.type_badge} <b>{esc(self.name)}</b>"
        if show_id:
            base += f" <code>{esc(self.short)}</code>"
        return base

    def summary_line(self, *, compact: bool = False, show_id: bool = False) -> str:
        """Single-row summary used by the project list."""
        if compact:
            return f"{self.badge} {esc(self.name)}"
        bits = [self.title(show_id=show_id)]
        if self.is_running and self.pid:
            bits.append(f"pid {self.pid}")
        if self.port:
            bits.append(f":{self.port}")
        bits.append(f"↻{self.restart_count}")
        return " · ".join(bits)

    def to_dict(self) -> Dict[str, Any]:
        """JSON-safe projection."""
        payload = dataclasses.asdict(self)
        payload["status"] = self.status.value
        return payload

    @classmethod
    def from_row(cls, row: Optional[Mapping[str, Any]]) -> Optional["ProjectRecord"]:
        """Build a record from an ``sqlite3.Row`` mapping, or ``None``."""
        if row is None:
            return None
        raw_config = row["config_json"] if "config_json" in row.keys() else None
        try:
            config = json.loads(raw_config) if raw_config else {}
            if not isinstance(config, dict):
                config = {}
        except (TypeError, ValueError):
            config = {}
        return cls(
            project_id=str(row["project_id"]),
            user_id=int(row["user_id"]),
            name=str(row["project_name"] or "untitled"),
            project_type=str(row["project_type"] or "python"),
            main_file=str(row["main_file"] or ""),
            directory=str(row["directory"] or ""),
            description=str(row["description"] or ""),
            status=ProjectStatus.parse(row["status"]),
            pid=int(row["pid"] or 0),
            pgid=int(row["pgid"] or 0),
            port=int(row["port"] or 0),
            venv_path=str(row["venv_path"] or ""),
            health_url=str(row["health_url"] or ""),
            auto_restart=bool(row["auto_restart"]),
            auto_heal=bool(row["auto_heal"]),
            restart_count=int(row["restart_count"] or 0),
            max_restarts=int(row["max_restarts"] or 5),
            deploy_count=int(row["deploy_count"] or 0),
            error_count=int(row["error_count"] or 0),
            total_runtime=float(row["total_runtime"] or 0.0),
            created_at=str(row["created_at"] or ""),
            updated_at=str(row["updated_at"] or ""),
            last_deployed=str(row["last_deployed"] or ""),
            last_stopped=str(row["last_stopped"] or ""),
            config=config,
        )


class ProjectRepository:
    """
    Data-access object for the ``projects`` table.

    All mutations funnel through :meth:`update_fields`, which validates column
    names against a whitelist.  The legacy build built ``UPDATE`` statements by
    string-concatenating caller-supplied keys (bug B11) and used a mutable
    default dict for ``env_vars`` that leaked state between projects (bug B6).
    """

    _UPDATABLE: FrozenSet[str] = frozenset(
        {
            "project_name",
            "project_type",
            "main_file",
            "directory",
            "description",
            "status",
            "pid",
            "pgid",
            "port",
            "venv_path",
            "health_url",
            "auto_restart",
            "auto_heal",
            "restart_count",
            "max_restarts",
            "deploy_count",
            "error_count",
            "total_runtime",
            "last_deployed",
            "last_stopped",
            "config_json",
        }
    )

    def __init__(self, database: "DatabaseManager") -> None:
        self._db = database

    # ---------------------------------------------------------------- create
    async def create(
        self,
        user_id: int,
        name: str,
        *,
        project_type: str = "python",
        main_file: str = "",
        directory: str = "",
        description: str = "",
        auto_restart: Optional[bool] = None,
    ) -> ProjectRecord:
        """
        Insert a new project row and return the resulting record.

        Quota is checked first so a rejected create never leaves an orphan
        directory behind.
        """
        uid = int(user_id)
        await quotas.check_new_project(uid)
        clean_name = await self.unique_name(uid, name)
        project_id = new_project_id()
        root = pathlib.Path(directory) if directory else (
            cfg.PROJECTS_DIR / str(uid) / project_id
        )
        if auto_restart is None:
            auto_restart = bool(await prefs.get(uid, "auto_restart_default"))
        now = utc_now_iso()

        await self._db.aexecute(
            """
            INSERT INTO projects (
                project_id, user_id, project_name, project_type, main_file,
                directory, description, status, pid, pgid, port, venv_path,
                health_url, auto_restart, auto_heal, restart_count,
                max_restarts, deploy_count, error_count, total_runtime,
                created_at, updated_at, last_deployed, last_stopped, config_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0, 0, 0, '', '', ?, 1, 0, ?, 0, 0, 0.0,
                      ?, ?, '', '', '{}')
            """,
            (
                project_id,
                uid,
                clean_name,
                project_type,
                main_file,
                str(root),
                description.strip()[:1000],
                ProjectStatus.CREATED.value,
                1 if auto_restart else 0,
                cfg.MAX_RESTARTS_DEFAULT,
                now,
                now,
            ),
        )
        root.mkdir(parents=True, exist_ok=True)
        quotas.invalidate_storage(uid)
        await audit.record(
            uid,
            AUDIT_ACTIONS["PROJECT_CREATE"],
            target=project_id,
            detail=f"{clean_name} ({project_type})",
        )
        record = await self.get(project_id)
        if record is None:  # pragma: no cover — insert cannot silently vanish
            raise RuntimeError(f"Project {project_id} vanished after insert")
        return record

    async def unique_name(self, user_id: int, desired: str) -> str:
        """Return *desired* or a ``-2``/``-3`` suffixed variant that is free."""
        base = slugify(desired) or "project"
        base = base[:48]
        taken = {
            str(row["project_name"]).lower()
            for row in await self._db.afetchall(
                "SELECT project_name FROM projects WHERE user_id = ?", (int(user_id),)
            )
        }
        if base.lower() not in taken:
            return base
        for suffix in range(2, 200):
            candidate = f"{base}-{suffix}"
            if candidate.lower() not in taken:
                return candidate
        return f"{base}-{short_id(6)}"

    # ------------------------------------------------------------------ read
    async def get(self, project_id: str) -> Optional[ProjectRecord]:
        """Fetch a project by its identifier."""
        row = await self._db.afetchone(
            "SELECT * FROM projects WHERE project_id = ?", (str(project_id),)
        )
        return ProjectRecord.from_row(row)

    async def get_owned(self, project_id: str, user_id: int) -> Optional[ProjectRecord]:
        """
        Fetch a project only if *user_id* owns it or is an admin.

        Returning ``None`` for a foreign project closes the legacy IDOR where
        any user could drive another user's project by guessing its id.
        """
        record = await self.get(project_id)
        if record is None:
            return None
        if record.user_id == int(user_id):
            return record
        actor = await users.get(user_id)
        if actor is not None and actor.is_admin:
            return record
        if await shares.can_access(int(user_id), project_id, "read"):
            return record
        return None

    async def get_by_name(self, user_id: int, name: str) -> Optional[ProjectRecord]:
        """Resolve one of a user's projects by (case-insensitive) name."""
        row = await self._db.afetchone(
            """
            SELECT * FROM projects
             WHERE user_id = ? AND LOWER(project_name) = ?
             LIMIT 1
            """,
            (int(user_id), name.strip().lower()),
        )
        return ProjectRecord.from_row(row)

    async def resolve(self, user_id: int, token: str) -> Optional[ProjectRecord]:
        """
        Resolve a project from an id, an id prefix or a name.

        This powers the quick commands (``/qd myapp``) where users type
        whatever they remember.
        """
        token = (token or "").strip()
        if not token:
            return None
        direct = await self.get_owned(token, user_id)
        if direct is not None:
            return direct
        by_name = await self.get_by_name(user_id, token)
        if by_name is not None:
            return by_name
        rows = await self._db.afetchall(
            """
            SELECT * FROM projects
             WHERE user_id = ? AND project_id LIKE ?
             LIMIT 2
            """,
            (int(user_id), f"{token}%"),
        )
        if len(rows) == 1:
            return ProjectRecord.from_row(rows[0])
        return None

    async def list_for_user(
        self,
        user_id: int,
        *,
        status: Optional[ProjectStatus] = None,
        project_type: str = "",
        limit: int = 100,
        offset: int = 0,
        order: str = "recent",
    ) -> List[ProjectRecord]:
        """List a user's projects with optional filters."""
        clauses = ["user_id = ?"]
        params: List[Any] = [int(user_id)]
        if status is not None:
            clauses.append("status = ?")
            params.append(status.value)
        if project_type:
            clauses.append("project_type = ?")
            params.append(project_type)
        order_sql = {
            "recent": "updated_at DESC",
            "name": "LOWER(project_name) ASC",
            "created": "created_at DESC",
            "status": "status ASC, LOWER(project_name) ASC",
            "runtime": "total_runtime DESC",
            "deploys": "deploy_count DESC",
        }.get(order, "updated_at DESC")
        params.extend([max(1, int(limit)), max(0, int(offset))])
        rows = await self._db.afetchall(
            f"SELECT * FROM projects WHERE {' AND '.join(clauses)} "
            f"ORDER BY {order_sql} LIMIT ? OFFSET ?",
            tuple(params),
        )
        return [p for p in (ProjectRecord.from_row(r) for r in rows) if p is not None]

    async def list_all(
        self,
        *,
        status: Optional[ProjectStatus] = None,
        limit: int = 200,
        offset: int = 0,
    ) -> List[ProjectRecord]:
        """List projects across every user (admin surfaces only)."""
        clauses: List[str] = []
        params: List[Any] = []
        if status is not None:
            clauses.append("status = ?")
            params.append(status.value)
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        params.extend([max(1, int(limit)), max(0, int(offset))])
        rows = await self._db.afetchall(
            f"SELECT * FROM projects {where} ORDER BY updated_at DESC LIMIT ? OFFSET ?",
            tuple(params),
        )
        return [p for p in (ProjectRecord.from_row(r) for r in rows) if p is not None]

    async def list_running(self) -> List[ProjectRecord]:
        """Every project the database believes is live — the watchdog input."""
        rows = await self._db.afetchall(
            "SELECT * FROM projects WHERE status IN ('running', 'starting') "
            "ORDER BY last_deployed DESC"
        )
        return [p for p in (ProjectRecord.from_row(r) for r in rows) if p is not None]

    async def list_healable(self) -> List[ProjectRecord]:
        """Crashed projects that are still eligible for auto-restart."""
        rows = await self._db.afetchall(
            """
            SELECT * FROM projects
             WHERE status = 'crashed'
               AND auto_restart = 1
               AND (max_restarts <= 0 OR restart_count < max_restarts)
             ORDER BY updated_at ASC
            """
        )
        return [p for p in (ProjectRecord.from_row(r) for r in rows) if p is not None]

    async def count_for_user(self, user_id: int) -> int:
        """Number of projects owned by a user."""
        return int(
            await self._db.ascalar(
                "SELECT COUNT(*) FROM projects WHERE user_id = ?", (int(user_id),)
            )
            or 0
        )

    async def search(self, user_id: int, term: str, limit: int = 25) -> List[ProjectRecord]:
        """Search a user's projects by name, description or entry file."""
        needle = f"%{term.strip().lower()}%"
        rows = await self._db.afetchall(
            """
            SELECT * FROM projects
             WHERE user_id = ?
               AND (LOWER(project_name) LIKE ?
                 OR LOWER(description) LIKE ?
                 OR LOWER(main_file) LIKE ?)
             ORDER BY updated_at DESC
             LIMIT ?
            """,
            (int(user_id), needle, needle, needle, max(1, int(limit))),
        )
        return [p for p in (ProjectRecord.from_row(r) for r in rows) if p is not None]

    # ----------------------------------------------------------------- write
    async def update_fields(self, project_id: str, **fields: Any) -> bool:
        """
        Update whitelisted columns on a project row.

        Unknown columns are dropped with a warning rather than interpolated
        into SQL.  ``updated_at`` is always refreshed.
        """
        assignments: List[str] = []
        params: List[Any] = []
        for key, value in fields.items():
            if key not in self._UPDATABLE:
                log.warning("Rejected project update for column %r", key)
                continue
            assignments.append(f"{key} = ?")
            if isinstance(value, ProjectStatus):
                params.append(value.value)
            elif isinstance(value, bool):
                params.append(1 if value else 0)
            else:
                params.append(value)
        if not assignments:
            return False
        assignments.append("updated_at = ?")
        params.append(utc_now_iso())
        params.append(str(project_id))
        await self._db.aexecute(
            f"UPDATE projects SET {', '.join(assignments)} WHERE project_id = ?",  # noqa: S608
            tuple(params),
        )
        return True

    async def set_status(
        self,
        project_id: str,
        status: ProjectStatus,
        *,
        pid: Optional[int] = None,
        pgid: Optional[int] = None,
    ) -> bool:
        """Transition a project's status, clearing stale PIDs when it stops."""
        fields: Dict[str, Any] = {"status": status.value}
        if pid is not None:
            fields["pid"] = int(pid)
        if pgid is not None:
            fields["pgid"] = int(pgid)
        if status in {
            ProjectStatus.STOPPED,
            ProjectStatus.CRASHED,
            ProjectStatus.ERROR,
            ProjectStatus.SUSPENDED,
        }:
            fields.setdefault("pid", 0)
            fields.setdefault("pgid", 0)
            fields["last_stopped"] = utc_now_iso()
        if status is ProjectStatus.RUNNING:
            fields["last_deployed"] = utc_now_iso()
        return await self.update_fields(project_id, **fields)

    async def mark_deployed(self, project_id: str, pid: int, pgid: int = 0) -> None:
        """Record a successful deploy: live status, fresh PID, counters bumped."""
        await self._db.aexecute(
            """
            UPDATE projects
               SET status = 'running', pid = ?, pgid = ?,
                   deploy_count = deploy_count + 1,
                   last_deployed = ?, updated_at = ?
             WHERE project_id = ?
            """,
            (int(pid), int(pgid), utc_now_iso(), utc_now_iso(), str(project_id)),
        )

    async def record_runtime(self, project_id: str, seconds: float) -> None:
        """Accrue elapsed runtime onto the project and the owner's quota."""
        if seconds <= 0:
            return
        await self._db.aexecute(
            """
            UPDATE projects
               SET total_runtime = total_runtime + ?, updated_at = ?
             WHERE project_id = ?
            """,
            (round(float(seconds), 3), utc_now_iso(), str(project_id)),
        )
        record = await self.get(project_id)
        if record is not None:
            await quotas.add_runtime(record.user_id, seconds / 60.0)

    async def record_crash(self, project_id: str, detail: str = "") -> int:
        """Increment the error counter and return the new restart count."""
        await self._db.aexecute(
            """
            UPDATE projects
               SET error_count = error_count + 1, status = 'crashed',
                   pid = 0, pgid = 0, last_stopped = ?, updated_at = ?
             WHERE project_id = ?
            """,
            (utc_now_iso(), utc_now_iso(), str(project_id)),
        )
        if detail:
            await audit.record(
                0, AUDIT_ACTIONS["PROJECT_CRASH"], target=project_id, detail=detail[:400]
            )
        return int(
            await self._db.ascalar(
                "SELECT restart_count FROM projects WHERE project_id = ?",
                (str(project_id),),
            )
            or 0
        )

    async def bump_restarts(self, project_id: str) -> int:
        """Increment and return the auto-restart counter."""
        await self._db.aexecute(
            """
            UPDATE projects
               SET restart_count = restart_count + 1, updated_at = ?
             WHERE project_id = ?
            """,
            (utc_now_iso(), str(project_id)),
        )
        return int(
            await self._db.ascalar(
                "SELECT restart_count FROM projects WHERE project_id = ?",
                (str(project_id),),
            )
            or 0
        )

    async def reset_restarts(self, project_id: str) -> None:
        """Clear the restart counter after a sustained healthy period."""
        await self.update_fields(project_id, restart_count=0)

    async def rename(self, project_id: str, new_name: str) -> Optional[str]:
        """Rename a project, de-duplicating against the owner's other names."""
        record = await self.get(project_id)
        if record is None:
            return None
        unique = await self.unique_name(record.user_id, new_name)
        await self.update_fields(project_id, project_name=unique)
        await audit.record(
            record.user_id,
            AUDIT_ACTIONS["PROJECT_RENAME"],
            target=project_id,
            detail=f"{record.name} -> {unique}",
        )
        return unique

    async def merge_config(self, project_id: str, patch: Mapping[str, Any]) -> Dict[str, Any]:
        """Shallow-merge *patch* into the project's config blob."""
        record = await self.get(project_id)
        config = dict(record.config) if record else {}
        config.update(dict(patch))
        await self.update_fields(
            project_id, config_json=json.dumps(config, ensure_ascii=False)
        )
        return config

    async def delete(self, project_id: str, *, actor_id: int) -> bool:
        """
        Delete a project row plus every dependent row.

        The on-disk directory is *not* removed here — the caller decides,
        because filesystem deletion is irreversible and needs confirmation.
        """
        record = await self.get(project_id)
        if record is None:
            return False
        pid = str(project_id)
        with self._db.transaction() as conn:
            for table in (
                "deployment_logs",
                "process_logs",
                "file_operations",
                "scheduled_tasks",
                "backups",
                "uptime_events",
                "git_repos",
                "deploy_queue",
                "health_probes",
                "crash_reports",
                "port_allocations",
                "project_shares",
                "env_vault",
            ):
                conn.execute(f"DELETE FROM {table} WHERE project_id = ?", (pid,))
            conn.execute("DELETE FROM projects WHERE project_id = ?", (pid,))
        quotas.invalidate_storage(record.user_id)
        ports.release(pid)
        await audit.record(
            actor_id,
            AUDIT_ACTIONS["PROJECT_DELETE"],
            target=pid,
            detail=record.name,
        )
        return True

    # ------------------------------------------------------- env var helpers
    async def env_vars(self, project_id: str, *, reveal: bool = False) -> Dict[str, str]:
        """
        Return the project's environment variables.

        Values are decrypted on read; when *reveal* is false they are masked so
        they can be shown in chat without leaking secrets.
        """
        rows = await self._db.afetchall(
            "SELECT var_key, var_value FROM env_vault WHERE project_id = ? "
            "ORDER BY var_key ASC",
            (str(project_id),),
        )
        result: Dict[str, str] = {}
        for row in rows:
            key = str(row["var_key"])
            try:
                plain = vault.decrypt(str(row["var_value"]))
            except Exception as exc:  # noqa: BLE001 - never break the menu
                log.error("Failed to decrypt env %s/%s: %s", project_id, key, exc)
                plain = ""
            result[key] = plain if reveal else vault.mask(plain)
        return result

    async def set_env(self, project_id: str, key: str, value: str) -> bool:
        """Store one encrypted environment variable."""
        clean = key.strip()
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{0,63}", clean):
            return False
        await self._db.aexecute(
            """
            INSERT INTO env_vault (project_id, var_key, var_value, updated_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(project_id, var_key) DO UPDATE SET
                var_value  = excluded.var_value,
                updated_at = excluded.updated_at
            """,
            (str(project_id), clean, vault.encrypt(value), utc_now_iso()),
        )
        return True

    async def delete_env(self, project_id: str, key: str) -> bool:
        """Remove one environment variable; returns whether a row was deleted."""
        before = int(
            await self._db.ascalar(
                "SELECT COUNT(*) FROM env_vault WHERE project_id = ? AND var_key = ?",
                (str(project_id), key.strip()),
            )
            or 0
        )
        if not before:
            return False
        await self._db.aexecute(
            "DELETE FROM env_vault WHERE project_id = ? AND var_key = ?",
            (str(project_id), key.strip()),
        )
        return True

    async def import_env_file(self, project_id: str, text: str) -> Tuple[int, int]:
        """Bulk-import a ``.env`` document; returns ``(imported, rejected)``."""
        pairs = vault.parse_env(text)
        imported = rejected = 0
        for key, value in pairs.items():
            if await self.set_env(project_id, key, value):
                imported += 1
            else:
                rejected += 1
        return imported, rejected

    async def export_env_file(self, project_id: str) -> str:
        """Render the project's variables as a ``.env`` document."""
        return vault.render_env(await self.env_vars(project_id, reveal=True))

    async def runtime_env(self, project_id: str) -> Dict[str, str]:
        """
        Build the full environment dictionary handed to a child process.

        Starts from a sanitised copy of the bot's own environment so the child
        never inherits ``BOT_TOKEN`` — a real secret leak in the legacy build.
        """
        base = {
            k: v
            for k, v in os.environ.items()
            if k not in cfg.ENV_BLOCKLIST and not k.startswith("RUHI_")
        }
        record = await self.get(project_id)
        if record is not None:
            base["PROJECT_ID"] = record.project_id
            base["PROJECT_NAME"] = record.name
            base["PROJECT_DIR"] = record.directory
            if record.port:
                base["PORT"] = str(record.port)
        base.update(await self.env_vars(project_id, reveal=True))
        return base

    # --------------------------------------------------------------- metrics
    async def stats(self) -> Dict[str, Any]:
        """Aggregate project metrics for dashboards."""
        by_status: Dict[str, int] = {}
        for row in await self._db.afetchall(
            "SELECT status, COUNT(*) AS n FROM projects GROUP BY status"
        ):
            by_status[str(row["status"])] = int(row["n"])
        by_type: Dict[str, int] = {}
        for row in await self._db.afetchall(
            "SELECT project_type, COUNT(*) AS n FROM projects GROUP BY project_type"
        ):
            by_type[str(row["project_type"])] = int(row["n"])
        totals = await self._db.afetchone(
            """
            SELECT COUNT(*)                          AS total,
                   COALESCE(SUM(deploy_count), 0)    AS deploys,
                   COALESCE(SUM(error_count), 0)     AS errors,
                   COALESCE(SUM(total_runtime), 0.0) AS runtime,
                   COALESCE(SUM(restart_count), 0)   AS restarts
              FROM projects
            """
        )
        return {
            "total": int(totals["total"]) if totals else 0,
            "deploys": int(totals["deploys"]) if totals else 0,
            "errors": int(totals["errors"]) if totals else 0,
            "runtime_seconds": float(totals["runtime"]) if totals else 0.0,
            "restarts": int(totals["restarts"]) if totals else 0,
            "by_status": by_status,
            "by_type": by_type,
        }


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 15 — PROJECT SHARING & COLLABORATION
# ══════════════════════════════════════════════════════════════════════════════


SHARE_LEVELS: Dict[str, int] = {"read": 10, "operate": 20, "write": 30, "admin": 40}
SHARE_LEVEL_LABELS: Dict[str, str] = {
    "read": "👁 Read only",
    "operate": "▶️ Start / stop",
    "write": "✏️ Edit files",
    "admin": "🛠 Full control",
}


@dataclasses.dataclass(slots=True)
class ShareRecord:
    """One collaborator grant on a project."""

    project_id: str
    user_id: int
    level: str = "read"
    granted_by: int = 0
    created_at: str = ""
    expires_at: str = ""

    @property
    def rank(self) -> int:
        """Numeric weight of this grant's level."""
        return SHARE_LEVELS.get(self.level, 0)

    @property
    def label(self) -> str:
        """Human-readable level label."""
        return SHARE_LEVEL_LABELS.get(self.level, self.level)

    @property
    def expired(self) -> bool:
        """True when the grant has an expiry in the past."""
        if not self.expires_at:
            return False
        try:
            when = datetime.datetime.fromisoformat(self.expires_at)
        except ValueError:
            return False
        if when.tzinfo is None:
            when = when.replace(tzinfo=datetime.timezone.utc)
        return when <= datetime.datetime.now(datetime.timezone.utc)

    @classmethod
    def from_row(cls, row: Optional[Mapping[str, Any]]) -> Optional["ShareRecord"]:
        """Build a record from a database row."""
        if row is None:
            return None
        return cls(
            project_id=str(row["project_id"]),
            user_id=int(row["user_id"]),
            level=str(row["share_level"] or "read"),
            granted_by=int(row["granted_by"] or 0),
            created_at=str(row["created_at"] or ""),
            expires_at=str(row["expires_at"] or ""),
        )


class ShareRepository:
    """Manages the ``project_shares`` table and access resolution."""

    def __init__(self, database: "DatabaseManager") -> None:
        self._db = database

    async def grant(
        self,
        project_id: str,
        user_id: int,
        level: str,
        *,
        granted_by: int,
        days: int = 0,
    ) -> bool:
        """Grant or upgrade a collaborator's access level."""
        if level not in SHARE_LEVELS:
            return False
        expires = ""
        if days > 0:
            expires = (
                datetime.datetime.now(datetime.timezone.utc)
                + datetime.timedelta(days=int(days))
            ).isoformat()
        await self._db.aexecute(
            """
            INSERT INTO project_shares (
                project_id, user_id, share_level, granted_by, created_at, expires_at
            ) VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(project_id, user_id) DO UPDATE SET
                share_level = excluded.share_level,
                granted_by  = excluded.granted_by,
                expires_at  = excluded.expires_at
            """,
            (
                str(project_id),
                int(user_id),
                level,
                int(granted_by),
                utc_now_iso(),
                expires,
            ),
        )
        await audit.record(
            granted_by,
            AUDIT_ACTIONS["SHARE_GRANT"],
            target=str(project_id),
            detail=f"user={user_id} level={level}",
        )
        project = await projects.get(project_id)
        if project is not None:
            await notifier.push(
                int(user_id),
                NOTIF_EVENTS["SHARE"],
                "Project shared with you",
                f"You now have <b>{esc(SHARE_LEVEL_LABELS[level])}</b> access to "
                f"<b>{esc(project.name)}</b>.",
                level="info",
            )
        return True

    async def revoke(self, project_id: str, user_id: int, *, actor_id: int) -> bool:
        """Remove a collaborator grant."""
        existing = await self.get(project_id, user_id)
        if existing is None:
            return False
        await self._db.aexecute(
            "DELETE FROM project_shares WHERE project_id = ? AND user_id = ?",
            (str(project_id), int(user_id)),
        )
        await audit.record(
            actor_id,
            AUDIT_ACTIONS["SHARE_REVOKE"],
            target=str(project_id),
            detail=f"user={user_id}",
        )
        return True

    async def get(self, project_id: str, user_id: int) -> Optional[ShareRecord]:
        """Fetch a single grant, or ``None``."""
        row = await self._db.afetchone(
            "SELECT * FROM project_shares WHERE project_id = ? AND user_id = ?",
            (str(project_id), int(user_id)),
        )
        return ShareRecord.from_row(row)

    async def collaborators(self, project_id: str) -> List[ShareRecord]:
        """Every non-expired grant on a project."""
        rows = await self._db.afetchall(
            "SELECT * FROM project_shares WHERE project_id = ? ORDER BY share_level DESC",
            (str(project_id),),
        )
        records = [s for s in (ShareRecord.from_row(r) for r in rows) if s is not None]
        return [s for s in records if not s.expired]

    async def shared_with(self, user_id: int) -> List[Tuple[ShareRecord, ProjectRecord]]:
        """Projects shared *with* a user, paired with their grant."""
        rows = await self._db.afetchall(
            "SELECT * FROM project_shares WHERE user_id = ? ORDER BY created_at DESC",
            (int(user_id),),
        )
        out: List[Tuple[ShareRecord, ProjectRecord]] = []
        for row in rows:
            share = ShareRecord.from_row(row)
            if share is None or share.expired:
                continue
            project = await projects.get(share.project_id)
            if project is not None:
                out.append((share, project))
        return out

    async def can_access(self, user_id: int, project_id: str, level: str) -> bool:
        """
        Return whether *user_id* holds at least *level* on *project_id*.

        Ownership and admin role short-circuit the share lookup.
        """
        needed = SHARE_LEVELS.get(level, 0)
        project = await projects.get(project_id)
        if project is None:
            return False
        if project.user_id == int(user_id):
            return True
        actor = await users.get(user_id)
        if actor is not None and actor.is_admin:
            return True
        share = await self.get(project_id, user_id)
        if share is None or share.expired:
            return False
        return share.rank >= needed

    async def purge_expired(self) -> int:
        """Delete every expired grant; returns the number removed."""
        now = utc_now_iso()
        rows = await self._db.afetchall(
            "SELECT project_id, user_id FROM project_shares "
            "WHERE expires_at != '' AND expires_at < ?",
            (now,),
        )
        for row in rows:
            await self._db.aexecute(
                "DELETE FROM project_shares WHERE project_id = ? AND user_id = ?",
                (str(row["project_id"]), int(row["user_id"])),
            )
        if rows:
            log.info("Purged %d expired project share(s)", len(rows))
        return len(rows)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 16 — AUDIT TRAIL
# ══════════════════════════════════════════════════════════════════════════════


class AuditLogger:
    """
    Append-only action log.

    Writes are fire-and-forget from the caller's perspective but still awaited
    so a failing insert surfaces in the log rather than vanishing.  Every
    privileged mutation in this bot records an entry here.
    """

    def __init__(self, database: "DatabaseManager") -> None:
        self._db = database
        self._buffer: Deque[Dict[str, Any]] = collections.deque(maxlen=512)

    async def record(
        self,
        actor_id: int,
        action: str,
        *,
        target: str = "",
        detail: str = "",
        success: bool = True,
        ip: str = "",
    ) -> None:
        """Append one audit entry."""
        entry = {
            "actor_id": int(actor_id),
            "action": str(action)[:64],
            "target": str(target)[:128],
            "detail": str(detail)[:2000],
            "success": 1 if success else 0,
            "source": ip[:64],
            "created_at": utc_now_iso(),
        }
        self._buffer.append(entry)
        try:
            await self._db.aexecute(
                """
                INSERT INTO audit_log (
                    actor_id, action, target, detail, success, source, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    entry["actor_id"],
                    entry["action"],
                    entry["target"],
                    entry["detail"],
                    entry["success"],
                    entry["source"],
                    entry["created_at"],
                ),
            )
        except Exception as exc:  # noqa: BLE001 - auditing must never crash a flow
            log.error("Audit write failed (%s): %s", action, exc)

    async def query(
        self,
        *,
        actor_id: Optional[int] = None,
        action: str = "",
        target: str = "",
        since: str = "",
        limit: int = 50,
        offset: int = 0,
    ) -> List[Dict[str, Any]]:
        """Filtered, newest-first audit query."""
        clauses: List[str] = []
        params: List[Any] = []
        if actor_id is not None:
            clauses.append("actor_id = ?")
            params.append(int(actor_id))
        if action:
            clauses.append("action = ?")
            params.append(action)
        if target:
            clauses.append("target = ?")
            params.append(target)
        if since:
            clauses.append("created_at >= ?")
            params.append(since)
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        params.extend([max(1, int(limit)), max(0, int(offset))])
        rows = await self._db.afetchall(
            f"SELECT * FROM audit_log {where} ORDER BY id DESC LIMIT ? OFFSET ?",
            tuple(params),
        )
        return [dict(row) for row in rows]

    async def count(self, *, since: str = "") -> int:
        """Number of audit rows, optionally restricted to *since*."""
        if since:
            return int(
                await self._db.ascalar(
                    "SELECT COUNT(*) FROM audit_log WHERE created_at >= ?", (since,)
                )
                or 0
            )
        return int(await self._db.ascalar("SELECT COUNT(*) FROM audit_log") or 0)

    async def top_actions(self, *, since: str = "", limit: int = 10) -> List[Tuple[str, int]]:
        """Most frequent actions, descending."""
        params: List[Any] = []
        where = ""
        if since:
            where = "WHERE created_at >= ?"
            params.append(since)
        params.append(max(1, int(limit)))
        rows = await self._db.afetchall(
            f"SELECT action, COUNT(*) AS n FROM audit_log {where} "
            f"GROUP BY action ORDER BY n DESC LIMIT ?",
            tuple(params),
        )
        return [(str(row["action"]), int(row["n"])) for row in rows]

    async def render_page(self, rows: Sequence[Mapping[str, Any]], tz: str = "UTC") -> str:
        """Render audit rows as an HTML block for the admin panel."""
        if not rows:
            return UI.muted("No audit entries for this filter.")
        lines: List[str] = []
        for row in rows:
            icon = "✅" if int(row["success"]) else "❌"
            stamp = UI.fmt_ts(str(row["created_at"]), tz=tz, short=True)
            actor = int(row["actor_id"])
            actor_txt = "system" if actor == 0 else str(actor)
            head = f"{icon} <code>{esc(stamp)}</code> <b>{esc(str(row['action']))}</b>"
            body = f"   ↳ actor <code>{esc(actor_txt)}</code>"
            if row["target"]:
                body += f" · target <code>{esc(str(row['target']))}</code>"
            lines.append(head)
            lines.append(body)
            detail = str(row["detail"] or "").strip()
            if detail:
                lines.append(f"   ↳ {esc(UI.truncate(detail, 120))}")
        return "\n".join(lines)

    async def export_csv(self, *, limit: int = 5000) -> str:
        """Export the newest *limit* rows as CSV text."""
        rows = await self._db.afetchall(
            "SELECT * FROM audit_log ORDER BY id DESC LIMIT ?", (max(1, int(limit)),)
        )
        out = ["id,created_at,actor_id,action,target,success,detail"]

        def _cell(value: Any) -> str:
            text = str(value if value is not None else "").replace('"', '""')
            return f'"{text}"'

        for row in rows:
            out.append(
                ",".join(
                    _cell(row[key])
                    for key in (
                        "id",
                        "created_at",
                        "actor_id",
                        "action",
                        "target",
                        "success",
                        "detail",
                    )
                )
            )
        return "\n".join(out)

    def recent(self, limit: int = 20) -> List[Dict[str, Any]]:
        """Return the in-memory tail without touching the database."""
        return list(self._buffer)[-max(1, int(limit)) :]

    async def purge(self, days: int) -> int:
        """Delete entries older than *days*; returns rows removed."""
        cutoff = (
            datetime.datetime.now(datetime.timezone.utc)
            - datetime.timedelta(days=max(1, int(days)))
        ).isoformat()
        before = await self.count()
        await self._db.aexecute("DELETE FROM audit_log WHERE created_at < ?", (cutoff,))
        return max(0, before - await self.count())


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 17 — NOTIFICATION CENTRE
# ══════════════════════════════════════════════════════════════════════════════


NOTIF_LEVEL_ICONS: Dict[str, str] = {
    "success": "✅",
    "info": "ℹ️",
    "warning": "⚠️",
    "error": "❌",
    "critical": "💀",
}


@dataclasses.dataclass(slots=True)
class Notification:
    """A single stored notification."""

    notif_id: int
    user_id: int
    event: str
    title: str
    body: str
    level: str = "info"
    is_read: bool = False
    project_id: str = ""
    created_at: str = ""

    @property
    def icon(self) -> str:
        """Level icon."""
        return NOTIF_LEVEL_ICONS.get(self.level, "ℹ️")

    def render(self, tz: str = "UTC") -> str:
        """Render as an HTML block for the notification list."""
        dot = "" if self.is_read else " 🔵"
        stamp = UI.fmt_ts(self.created_at, tz=tz, short=True)
        return (
            f"{self.icon} <b>{esc(self.title)}</b>{dot}\n"
            f"<i>{esc(stamp)}</i>\n{self.body}"
        )

    @classmethod
    def from_row(cls, row: Optional[Mapping[str, Any]]) -> Optional["Notification"]:
        """Build a notification from a database row."""
        if row is None:
            return None
        return cls(
            notif_id=int(row["id"]),
            user_id=int(row["user_id"]),
            event=str(row["event"] or ""),
            title=str(row["title"] or ""),
            body=str(row["message"] or ""),
            level=str(row["notif_type"] or "info"),
            is_read=bool(row["is_read"]),
            project_id=str(row["project_id"] or ""),
            created_at=str(row["created_at"] or ""),
        )


class NotificationCentre:
    """
    Stores notifications and pushes them to Telegram.

    Delivery is decoupled from creation via an :class:`asyncio.Queue`, so a slow
    or rate-limited Telegram API can never stall the watchdog.  The legacy build
    awaited ``send_message`` inline inside the monitor loop, which is exactly how
    a single 429 froze all health checks (bug B13).
    """

    def __init__(self, database: "DatabaseManager") -> None:
        self._db = database
        self._queue: "asyncio.Queue[Tuple[int, str, str]]" = asyncio.Queue(
            maxsize=cfg.NOTIF_QUEUE_SIZE
        )
        self._worker: Optional[asyncio.Task] = None
        self._bot: Any = None
        self._sent = 0
        self._dropped = 0
        self._failed = 0

    # -------------------------------------------------------------- plumbing
    def attach(self, bot: Any) -> None:
        """Bind the Telegram bot instance used for delivery."""
        self._bot = bot

    async def start(self) -> None:
        """Spawn the delivery worker if it is not already running."""
        if self._worker is None or self._worker.done():
            self._worker = asyncio.create_task(
                self._drain(), name="notification-worker"
            )
            log.info("Notification worker started")

    async def stop(self) -> None:
        """Cancel the delivery worker and wait for it to unwind."""
        if self._worker is not None and not self._worker.done():
            self._worker.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await self._worker
        self._worker = None

    async def _drain(self) -> None:
        """Worker loop: pop queued messages and deliver them politely."""
        while True:
            try:
                chat_id, text, parse_mode = await self._queue.get()
            except asyncio.CancelledError:
                raise
            try:
                if self._bot is not None:
                    await safe_send(self._bot, chat_id, text, parse_mode=parse_mode)
                    self._sent += 1
            except Exception as exc:  # noqa: BLE001 - keep the worker alive
                self._failed += 1
                log.warning("Notification delivery to %s failed: %s", chat_id, exc)
            finally:
                self._queue.task_done()
            await asyncio.sleep(cfg.NOTIF_SEND_INTERVAL)

    def _enqueue(self, chat_id: int, text: str) -> None:
        """Queue a message, dropping it (with a counter) when saturated."""
        try:
            self._queue.put_nowait((int(chat_id), text, "HTML"))
        except asyncio.QueueFull:
            self._dropped += 1
            log.warning("Notification queue full; dropped message for %s", chat_id)

    # ------------------------------------------------------------------ push
    async def push(
        self,
        user_id: int,
        event: str,
        title: str,
        body: str,
        *,
        level: str = "info",
        project_id: str = "",
        deliver: bool = True,
    ) -> Optional[int]:
        """
        Store a notification and optionally queue it for delivery.

        Returns the new row id, or ``None`` when the user has muted *event*.
        """
        uid = int(user_id)
        if not await prefs.accepts_event(uid, event):
            return None
        now = utc_now_iso()
        await self._db.aexecute(
            """
            INSERT INTO notifications (
                user_id, event, title, message, notif_type, is_read,
                project_id, created_at
            ) VALUES (?, ?, ?, ?, ?, 0, ?, ?)
            """,
            (uid, event, title[:200], body[:4000], level, project_id, now),
        )
        notif_id = int(
            await self._db.ascalar(
                "SELECT id FROM notifications WHERE user_id = ? "
                "ORDER BY id DESC LIMIT 1",
                (uid,),
            )
            or 0
        )
        if deliver:
            icon = NOTIF_LEVEL_ICONS.get(level, "ℹ️")
            self._enqueue(
                uid,
                f"{icon} <b>{esc(title)}</b>\n{UI.RULE}\n{body}",
            )
        return notif_id

    async def push_many(
        self,
        user_ids: Iterable[int],
        event: str,
        title: str,
        body: str,
        *,
        level: str = "info",
    ) -> int:
        """Push the same notification to many users; returns the count stored."""
        stored = 0
        for uid in user_ids:
            if await self.push(uid, event, title, body, level=level) is not None:
                stored += 1
        return stored

    async def push_owner(self, title: str, body: str, *, level: str = "warning") -> None:
        """Send an operator-only alert to the configured owner."""
        icon = NOTIF_LEVEL_ICONS.get(level, "⚠️")
        self._enqueue(
            int(cfg.OWNER_ID), f"{icon} <b>{esc(title)}</b>\n{UI.RULE}\n{body}"
        )

    # ------------------------------------------------------------------ read
    async def unread_count(self, user_id: int) -> int:
        """Number of unread notifications for a user."""
        return int(
            await self._db.ascalar(
                "SELECT COUNT(*) FROM notifications WHERE user_id = ? AND is_read = 0",
                (int(user_id),),
            )
            or 0
        )

    async def list(
        self,
        user_id: int,
        *,
        unread_only: bool = False,
        limit: int = 15,
        offset: int = 0,
    ) -> List[Notification]:
        """Newest-first notification list for a user."""
        clauses = ["user_id = ?"]
        params: List[Any] = [int(user_id)]
        if unread_only:
            clauses.append("is_read = 0")
        params.extend([max(1, int(limit)), max(0, int(offset))])
        rows = await self._db.afetchall(
            f"SELECT * FROM notifications WHERE {' AND '.join(clauses)} "
            f"ORDER BY id DESC LIMIT ? OFFSET ?",
            tuple(params),
        )
        return [n for n in (Notification.from_row(r) for r in rows) if n is not None]

    async def total(self, user_id: int) -> int:
        """Total notifications stored for a user."""
        return int(
            await self._db.ascalar(
                "SELECT COUNT(*) FROM notifications WHERE user_id = ?",
                (int(user_id),),
            )
            or 0
        )

    async def mark_read(self, notif_id: int, user_id: int) -> bool:
        """Mark one notification read, scoped to its owner."""
        await self._db.aexecute(
            "UPDATE notifications SET is_read = 1 WHERE id = ? AND user_id = ?",
            (int(notif_id), int(user_id)),
        )
        return True

    async def mark_all_read(self, user_id: int) -> int:
        """Mark every notification read; returns how many were unread."""
        pending = await self.unread_count(user_id)
        await self._db.aexecute(
            "UPDATE notifications SET is_read = 1 WHERE user_id = ? AND is_read = 0",
            (int(user_id),),
        )
        return pending

    async def clear(self, user_id: int) -> int:
        """Delete every notification for a user; returns rows removed."""
        total = await self.total(user_id)
        await self._db.aexecute(
            "DELETE FROM notifications WHERE user_id = ?", (int(user_id),)
        )
        return total

    async def purge(self, days: int) -> int:
        """Delete read notifications older than *days*."""
        cutoff = (
            datetime.datetime.now(datetime.timezone.utc)
            - datetime.timedelta(days=max(1, int(days)))
        ).isoformat()
        await self._db.aexecute(
            "DELETE FROM notifications WHERE is_read = 1 AND created_at < ?", (cutoff,)
        )
        return int(await self._db.ascalar("SELECT changes()") or 0)

    def stats(self) -> Dict[str, Any]:
        """Delivery counters for the diagnostics panel."""
        return {
            "queued": self._queue.qsize(),
            "capacity": cfg.NOTIF_QUEUE_SIZE,
            "sent": self._sent,
            "failed": self._failed,
            "dropped": self._dropped,
            "worker_alive": bool(self._worker and not self._worker.done()),
        }


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 18 — RATE LIMITER & FLOOD CONTROL
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class TokenBucket:
    """
    Classic token bucket.

    *capacity* tokens refill linearly over *window* seconds.  Storing a float
    token count (rather than a timestamp list, as the legacy build did) keeps
    memory flat regardless of traffic.
    """

    capacity: float
    window: float
    tokens: float = 0.0
    last: float = dataclasses.field(default_factory=time.monotonic)

    def __post_init__(self) -> None:
        """Start full so a first request is never penalised."""
        self.tokens = float(self.capacity)

    @property
    def rate(self) -> float:
        """Tokens replenished per second."""
        return self.capacity / self.window if self.window > 0 else self.capacity

    def _refill(self) -> None:
        """Add tokens accrued since the last observation."""
        now = time.monotonic()
        elapsed = now - self.last
        if elapsed > 0:
            self.tokens = min(self.capacity, self.tokens + elapsed * self.rate)
            self.last = now

    def take(self, amount: float = 1.0) -> bool:
        """Consume *amount* tokens; returns False when insufficient."""
        self._refill()
        if self.tokens >= amount:
            self.tokens -= amount
            return True
        return False

    def peek(self) -> float:
        """Current token count without consuming."""
        self._refill()
        return self.tokens

    def retry_after(self, amount: float = 1.0) -> float:
        """Seconds until *amount* tokens will be available."""
        self._refill()
        if self.tokens >= amount:
            return 0.0
        deficit = amount - self.tokens
        return deficit / self.rate if self.rate > 0 else self.window


@dataclasses.dataclass(slots=True)
class RateVerdict:
    """Outcome of a rate-limit consultation."""

    allowed: bool
    reason: str = ""
    retry_after: float = 0.0
    blocked_until: float = 0.0
    warnings: int = 0

    @property
    def retry_text(self) -> str:
        """Human phrasing of the wait, e.g. ``"12s"``."""
        return UI.fmt_duration(max(1.0, self.retry_after))


class RateLimiter:
    """
    Per-user, per-action flood control with escalating blocks.

    Buckets live in memory (they are worthless after a restart) while *hits* are
    persisted to ``rate_limit_hits`` so an operator can spot abuse patterns.
    The owner is always exempt: locking the operator out of their own recovery
    tooling during an incident is worse than any flood.
    """

    LIMITS: Dict[str, Tuple[int, int]] = {
        "message": (cfg.RATE_MESSAGES_PER_MIN, 60),
        "callback": (cfg.RATE_CALLBACKS_PER_MIN, 60),
        "command": (cfg.RATE_COMMANDS_PER_MIN, 60),
        "upload": (cfg.RATE_UPLOADS_PER_HOUR, 3600),
        "deploy": (cfg.RATE_DEPLOYS_PER_MIN, 60),
        "terminal": (cfg.RATE_TERMINAL_PER_MIN, 60),
        "heavy": (cfg.RATE_HEAVY_PER_MIN, 60),
    }

    def __init__(self) -> None:
        self._buckets: Dict[Tuple[int, str], TokenBucket] = {}
        self._global = TokenBucket(cfg.RATE_GLOBAL_PER_SEC, 1.0)
        self._warnings: Dict[int, int] = collections.defaultdict(int)
        self._blocked: Dict[int, float] = {}
        self._last_seen: Dict[int, float] = {}
        self._hits: Dict[int, int] = collections.defaultdict(int)
        self._lock = threading.RLock()

    # ------------------------------------------------------------- internals
    def _bucket(self, user_id: int, action: str) -> TokenBucket:
        """Fetch (or lazily create) the bucket for a user/action pair."""
        key = (int(user_id), action)
        bucket = self._buckets.get(key)
        if bucket is None:
            capacity, window = self.LIMITS.get(action, self.LIMITS["message"])
            bucket = TokenBucket(float(capacity), float(window))
            self._buckets[key] = bucket
        return bucket

    def is_exempt(self, user_id: int) -> bool:
        """Owner and configured exempt ids bypass all limits."""
        uid = int(user_id)
        return uid == int(cfg.OWNER_ID) or uid in cfg.RATE_EXEMPT_USERS

    def blocked_for(self, user_id: int) -> float:
        """Seconds remaining on an active block, or ``0.0``."""
        with self._lock:
            until = self._blocked.get(int(user_id), 0.0)
        remaining = until - time.monotonic()
        return remaining if remaining > 0 else 0.0

    # ----------------------------------------------------------------- check
    def check(self, user_id: int, action: str = "message") -> RateVerdict:
        """
        Consult the limiter for one action.

        Purely synchronous and lock-guarded so it can be called from the very
        top of an update handler before any awaits.
        """
        uid = int(user_id)
        if self.is_exempt(uid):
            return RateVerdict(True)

        with self._lock:
            self._last_seen[uid] = time.monotonic()

            remaining = self.blocked_for(uid)
            if remaining > 0:
                return RateVerdict(
                    False,
                    reason="blocked",
                    retry_after=remaining,
                    blocked_until=self._blocked.get(uid, 0.0),
                    warnings=self._warnings.get(uid, 0),
                )

            if not self._global.take():
                return RateVerdict(
                    False,
                    reason="global",
                    retry_after=max(0.5, self._global.retry_after()),
                )

            bucket = self._bucket(uid, action)
            if bucket.take():
                return RateVerdict(True)

            self._hits[uid] += 1
            self._warnings[uid] += 1
            warnings = self._warnings[uid]
            if warnings >= cfg.RATE_WARN_THRESHOLD:
                duration = cfg.RATE_BLOCK_SECONDS * min(
                    cfg.RATE_BLOCK_MAX_MULTIPLIER,
                    1 + (warnings - cfg.RATE_WARN_THRESHOLD),
                )
                self._blocked[uid] = time.monotonic() + duration
                self._warnings[uid] = 0
                log.warning(
                    "Flood block: user=%s action=%s duration=%.0fs", uid, action, duration
                )
                return RateVerdict(
                    False,
                    reason="flood",
                    retry_after=duration,
                    blocked_until=self._blocked[uid],
                    warnings=warnings,
                )
            return RateVerdict(
                False,
                reason="rate",
                retry_after=max(0.5, bucket.retry_after()),
                warnings=warnings,
            )

    async def check_and_record(self, user_id: int, action: str = "message") -> RateVerdict:
        """:meth:`check`, additionally persisting rejections for analytics."""
        verdict = self.check(user_id, action)
        if not verdict.allowed and verdict.reason in {"rate", "flood"}:
            with contextlib.suppress(Exception):
                await db.aexecute(
                    """
                    INSERT INTO rate_limit_hits (user_id, action, reason, created_at)
                    VALUES (?, ?, ?, ?)
                    """,
                    (int(user_id), action, verdict.reason, utc_now_iso()),
                )
        return verdict

    # ---------------------------------------------------------- maintenance
    def reset_user(self, user_id: int) -> None:
        """Wipe all limiter state for one user."""
        uid = int(user_id)
        with self._lock:
            for key in [k for k in self._buckets if k[0] == uid]:
                self._buckets.pop(key, None)
            self._warnings.pop(uid, None)
            self._blocked.pop(uid, None)
            self._hits.pop(uid, None)

    def cleanup(self) -> int:
        """
        Drop expired blocks and buckets for idle users.

        Returns the number of entries reclaimed.  Without this the dictionaries
        grew without bound — a slow memory leak in the legacy build (bug B14).
        """
        now = time.monotonic()
        reclaimed = 0
        with self._lock:
            for uid, until in list(self._blocked.items()):
                if until <= now:
                    self._blocked.pop(uid, None)
                    self._warnings.pop(uid, None)
                    reclaimed += 1
            idle_cutoff = now - cfg.RATE_IDLE_EVICT_SECONDS
            stale = [
                uid for uid, seen in self._last_seen.items() if seen < idle_cutoff
            ]
            for uid in stale:
                self._last_seen.pop(uid, None)
                self._warnings.pop(uid, None)
                for key in [k for k in self._buckets if k[0] == uid]:
                    self._buckets.pop(key, None)
                    reclaimed += 1
        return reclaimed

    def user_stats(self, user_id: int) -> Dict[str, Any]:
        """Per-user limiter state for the admin user-inspector."""
        uid = int(user_id)
        with self._lock:
            buckets = {
                action: {
                    "tokens": round(self._bucket(uid, action).peek(), 2),
                    "capacity": capacity,
                    "window": window,
                }
                for action, (capacity, window) in self.LIMITS.items()
                if (uid, action) in self._buckets
            }
            return {
                "user_id": uid,
                "exempt": self.is_exempt(uid),
                "blocked_for": round(self.blocked_for(uid), 1),
                "warnings": self._warnings.get(uid, 0),
                "rejections": self._hits.get(uid, 0),
                "buckets": buckets,
            }

    def stats(self) -> Dict[str, Any]:
        """Global limiter metrics."""
        with self._lock:
            return {
                "tracked_buckets": len(self._buckets),
                "tracked_users": len(self._last_seen),
                "active_blocks": sum(
                    1 for until in self._blocked.values() if until > time.monotonic()
                ),
                "total_rejections": sum(self._hits.values()),
                "global_tokens": round(self._global.peek(), 2),
                "global_capacity": cfg.RATE_GLOBAL_PER_SEC,
            }


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 19 — PORT ALLOCATOR
# ══════════════════════════════════════════════════════════════════════════════


class PortAllocator:
    """
    Hands out TCP ports to projects that expose a web listener.

    Two independent checks are applied before a port is considered free: it must
    not be recorded in ``port_allocations``, and a real ``bind()`` must succeed.
    The legacy allocator only consulted its in-memory dictionary, so every bot
    restart happily re-issued ports that were still bound (bug B8).
    """

    def __init__(self, database: "DatabaseManager") -> None:
        self._db = database
        self._reserved: Dict[str, int] = {}
        self._lock = threading.RLock()

    # ---------------------------------------------------------------- probes
    @staticmethod
    def is_free(port: int, host: str = "127.0.0.1") -> bool:
        """Return whether *port* can currently be bound on *host*."""
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind((host, int(port)))
            except OSError:
                return False
        return True

    @staticmethod
    def is_listening(port: int, host: str = "127.0.0.1", timeout: float = 0.4) -> bool:
        """Return whether something is accepting connections on *port*."""
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            return sock.connect_ex((host, int(port))) == 0

    # ------------------------------------------------------------ allocation
    async def hydrate(self) -> int:
        """
        Reload persisted allocations into memory at startup.

        Returns the number of allocations restored.
        """
        rows = await self._db.afetchall(
            "SELECT project_id, port FROM port_allocations ORDER BY port ASC"
        )
        with self._lock:
            self._reserved = {
                str(row["project_id"]): int(row["port"]) for row in rows
            }
        log.info("Port allocator hydrated with %d reservation(s)", len(self._reserved))
        return len(self._reserved)

    async def allocate(self, project_id: str, *, preferred: int = 0) -> int:
        """
        Reserve and return a port for *project_id*.

        An existing reservation is returned unchanged so restarts keep a stable
        port.  Raises :class:`RuntimeError` when the configured range is full.
        """
        pid = str(project_id)
        with self._lock:
            existing = self._reserved.get(pid)
        if existing:
            return existing

        taken = set(self._reserved.values())
        rows = await self._db.afetchall("SELECT port FROM port_allocations")
        taken.update(int(row["port"]) for row in rows)

        candidates: List[int] = []
        if preferred and cfg.PORT_RANGE_START <= preferred <= cfg.PORT_RANGE_END:
            candidates.append(int(preferred))
        candidates.extend(range(cfg.PORT_RANGE_START, cfg.PORT_RANGE_END + 1))

        for port in candidates:
            if port in taken or port in cfg.PORT_BLACKLIST:
                continue
            if not await asyncio.to_thread(self.is_free, port):
                continue
            await self._db.aexecute(
                """
                INSERT INTO port_allocations (project_id, port, created_at)
                VALUES (?, ?, ?)
                ON CONFLICT(project_id) DO UPDATE SET
                    port = excluded.port, created_at = excluded.created_at
                """,
                (pid, port, utc_now_iso()),
            )
            with self._lock:
                self._reserved[pid] = port
            await projects.update_fields(pid, port=port)
            log.info("Allocated port %d to project %s", port, pid)
            return port

        raise RuntimeError(
            f"No free ports in range {cfg.PORT_RANGE_START}-{cfg.PORT_RANGE_END}"
        )

    def get(self, project_id: str) -> int:
        """Return the reserved port for a project, or ``0``."""
        with self._lock:
            return self._reserved.get(str(project_id), 0)

    def release(self, project_id: str) -> None:
        """Drop the in-memory reservation (DB row cleared by the caller)."""
        with self._lock:
            self._reserved.pop(str(project_id), None)

    async def release_async(self, project_id: str) -> None:
        """Release a reservation from both memory and the database."""
        pid = str(project_id)
        self.release(pid)
        await self._db.aexecute(
            "DELETE FROM port_allocations WHERE project_id = ?", (pid,)
        )
        await projects.update_fields(pid, port=0)

    async def reap_orphans(self) -> int:
        """
        Free reservations belonging to projects that no longer exist.

        Returns the number of ports reclaimed.
        """
        rows = await self._db.afetchall(
            """
            SELECT pa.project_id FROM port_allocations AS pa
             LEFT JOIN projects AS p ON p.project_id = pa.project_id
             WHERE p.project_id IS NULL
            """
        )
        for row in rows:
            await self.release_async(str(row["project_id"]))
        if rows:
            log.info("Reclaimed %d orphaned port reservation(s)", len(rows))
        return len(rows)

    async def report(self) -> Dict[str, Any]:
        """Utilisation summary for the diagnostics panel."""
        total = cfg.PORT_RANGE_END - cfg.PORT_RANGE_START + 1
        with self._lock:
            used = len(self._reserved)
            snapshot = dict(self._reserved)
        live = 0
        for port in snapshot.values():
            if await asyncio.to_thread(self.is_listening, port):
                live += 1
        return {
            "range": f"{cfg.PORT_RANGE_START}-{cfg.PORT_RANGE_END}",
            "total": total,
            "reserved": used,
            "listening": live,
            "free": max(0, total - used),
            "utilisation": round((used / total * 100.0) if total else 0.0, 2),
        }


# ══════════════════════════════════════════════════════════════════════════════
# GLOBAL SINGLETON WIRING FOR SECTIONS 11–19
# ------------------------------------------------------------------------------
# Instantiated in dependency order.  These names were reserved in the Chunk 1
# manifest under "GLOBAL SINGLETON NAMES"; nothing below re-imports or
# re-declares them later in the file.
# ══════════════════════════════════════════════════════════════════════════════

users: UserRepository = UserRepository(db)
prefs: PreferenceStore = PreferenceStore(db)
quotas: QuotaManager = QuotaManager(db)
projects: ProjectRepository = ProjectRepository(db)
shares: ShareRepository = ShareRepository(db)
audit: AuditLogger = AuditLogger(db)
notifier: NotificationCentre = NotificationCentre(db)
rate_limiter: RateLimiter = RateLimiter()
ports: PortAllocator = PortAllocator(db)


# ══ END OF CHUNK 3 ══ NEXT: SECTION 20 — RUNTIME DETECTION & LANGUAGE PROFILES ══
# ══════════════════════════════════════════════════════════════════════════════
# ══ CHUNK 4 ══
# ══════════════════════════════════════════════════════════════════════════════
# Continues immediately after the global singleton wiring for Sections 11–19.
# Sections delivered in this chunk:
#   SECTION 20 — RUNTIME DETECTION & LANGUAGE PROFILES
#   SECTION 21 — ENTRY POINT DISCOVERY
#   SECTION 22 — DEPENDENCY RESOLVER
#   SECTION 23 — DEPENDENCY INSTALLER
#   SECTION 24 — VIRTUAL ENVIRONMENT MANAGER
#   SECTION 25 — PATH GUARD & FILESYSTEM SANDBOX
#   SECTION 26 — ARCHIVE EXTRACTION (ZIP / TAR)
#   SECTION 27 — FILE SERVICE
# ══════════════════════════════════════════════════════════════════════════════


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 20 — RUNTIME DETECTION & LANGUAGE PROFILES
# ══════════════════════════════════════════════════════════════════════════════
# Legacy bug fixes addressed here:
#   B3  — legacy `detect_project_type()` assigned `ptype` inside an `if` branch
#         and returned it unconditionally, raising UnboundLocalError for any
#         directory that matched no marker.  Detection now always produces a
#         result object with an explicit UNKNOWN fallback.
#   B10 — legacy detection called `subprocess.check_output()` for interpreter
#         version probing directly inside an async handler, blocking the whole
#         event loop for up to 30 s.  All probes now go through
#         `asyncio.create_subprocess_exec` with a hard timeout.
# ══════════════════════════════════════════════════════════════════════════════


class RuntimeKind(str, enum.Enum):
    """Supported execution runtimes."""

    PYTHON = "python"
    NODE = "node"
    DENO = "deno"
    BUN = "bun"
    GO = "go"
    RUST = "rust"
    JAVA = "java"
    PHP = "php"
    RUBY = "ruby"
    SHELL = "shell"
    STATIC = "static"
    UNKNOWN = "unknown"

    @property
    def badge(self) -> str:
        """Emoji badge for this runtime."""
        return TYPE_BADGES.get(self.value, "📦")

    @property
    def label(self) -> str:
        """Human-readable runtime name."""
        profile = RUNTIME_PROFILES.get(self)
        return profile.label if profile else self.value.title()

    @classmethod
    def parse(cls, raw: object) -> "RuntimeKind":
        """Coerce a stored string into a member, defaulting to ``UNKNOWN``."""
        token = str(raw or "").strip().lower()
        for member in cls:
            if member.value == token:
                return member
        aliases = {
            "py": cls.PYTHON,
            "python3": cls.PYTHON,
            "js": cls.NODE,
            "javascript": cls.NODE,
            "nodejs": cls.NODE,
            "typescript": cls.NODE,
            "ts": cls.NODE,
            "golang": cls.GO,
            "rs": cls.RUST,
            "cargo": cls.RUST,
            "jar": cls.JAVA,
            "kotlin": cls.JAVA,
            "sh": cls.SHELL,
            "bash": cls.SHELL,
            "html": cls.STATIC,
        }
        return aliases.get(token, cls.UNKNOWN)


@dataclasses.dataclass(frozen=True, slots=True)
class RuntimeProfile:
    """
    Declarative description of how to detect, build and run one runtime.

    Keeping this data-driven means adding a language is a single tuple entry
    rather than another branch in a 400-line ``if/elif`` ladder (which is what
    the legacy build had grown into).
    """

    kind: RuntimeKind
    label: str
    interpreters: Tuple[str, ...]
    extensions: Tuple[str, ...]
    marker_files: Tuple[str, ...]
    entry_candidates: Tuple[str, ...]
    version_args: Tuple[str, ...] = ("--version",)
    manifest_files: Tuple[str, ...] = ()
    install_hint: str = ""
    build_args: Tuple[str, ...] = ()
    needs_build: bool = False
    compiled_output: str = ""
    supports_venv: bool = False
    supports_deps: bool = False
    port_env: str = "PORT"
    doc_url: str = ""

    def matches_extension(self, filename: str) -> bool:
        """Return whether *filename* carries one of this runtime's suffixes."""
        lowered = filename.lower()
        return any(lowered.endswith(ext) for ext in self.extensions)

    def run_argv(self, interpreter: str, entry: str) -> List[str]:
        """
        Build the ``argv`` list used to launch *entry*.

        Subclass-free dispatch: each runtime's quirks are encoded here rather
        than in the process manager, so the launcher stays runtime-agnostic.
        """
        if self.kind is RuntimeKind.PYTHON:
            return [interpreter, "-u", entry]
        if self.kind is RuntimeKind.NODE:
            return [interpreter, entry]
        if self.kind is RuntimeKind.DENO:
            return [
                interpreter,
                "run",
                "--allow-net",
                "--allow-read",
                "--allow-env",
                entry,
            ]
        if self.kind is RuntimeKind.BUN:
            return [interpreter, "run", entry]
        if self.kind is RuntimeKind.GO:
            return [interpreter, "run", entry]
        if self.kind is RuntimeKind.RUST:
            return [interpreter, "run", "--release", "--quiet"]
        if self.kind is RuntimeKind.JAVA:
            if entry.lower().endswith(".jar"):
                return [interpreter, "-jar", entry]
            return [interpreter, entry]
        if self.kind is RuntimeKind.PHP:
            return [interpreter, entry]
        if self.kind is RuntimeKind.RUBY:
            return [interpreter, entry]
        if self.kind is RuntimeKind.SHELL:
            return [interpreter, entry]
        return [interpreter, entry]


RUNTIME_PROFILES: Dict[RuntimeKind, RuntimeProfile] = {
    RuntimeKind.PYTHON: RuntimeProfile(
        kind=RuntimeKind.PYTHON,
        label="Python",
        interpreters=("python3", "python", "python3.12", "python3.11", "python3.10"),
        extensions=(".py", ".pyw"),
        marker_files=(
            "requirements.txt",
            "pyproject.toml",
            "Pipfile",
            "setup.py",
            "setup.cfg",
            "poetry.lock",
            "environment.yml",
        ),
        entry_candidates=(
            "main.py",
            "bot.py",
            "app.py",
            "run.py",
            "start.py",
            "server.py",
            "index.py",
            "__main__.py",
            "manage.py",
            "wsgi.py",
        ),
        manifest_files=("requirements.txt", "pyproject.toml", "Pipfile"),
        install_hint="pip install -r requirements.txt",
        supports_venv=True,
        supports_deps=True,
        doc_url="https://docs.python.org/3/",
    ),
    RuntimeKind.NODE: RuntimeProfile(
        kind=RuntimeKind.NODE,
        label="Node.js",
        interpreters=("node", "nodejs"),
        extensions=(".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx"),
        marker_files=("package.json", "package-lock.json", "yarn.lock", "pnpm-lock.yaml"),
        entry_candidates=(
            "index.js",
            "main.js",
            "app.js",
            "bot.js",
            "server.js",
            "start.js",
            "src/index.js",
            "src/main.js",
            "dist/index.js",
        ),
        manifest_files=("package.json",),
        install_hint="npm install",
        supports_deps=True,
        doc_url="https://nodejs.org/docs/",
    ),
    RuntimeKind.DENO: RuntimeProfile(
        kind=RuntimeKind.DENO,
        label="Deno",
        interpreters=("deno",),
        extensions=(".ts", ".js", ".tsx"),
        marker_files=("deno.json", "deno.jsonc", "deno.lock", "import_map.json"),
        entry_candidates=("main.ts", "mod.ts", "index.ts", "server.ts", "app.ts"),
        manifest_files=("deno.json", "deno.jsonc"),
        install_hint="deno cache",
        supports_deps=False,
        doc_url="https://docs.deno.com/",
    ),
    RuntimeKind.BUN: RuntimeProfile(
        kind=RuntimeKind.BUN,
        label="Bun",
        interpreters=("bun",),
        extensions=(".ts", ".js", ".tsx", ".jsx"),
        marker_files=("bun.lockb", "bunfig.toml"),
        entry_candidates=("index.ts", "main.ts", "index.js", "server.ts"),
        manifest_files=("package.json",),
        install_hint="bun install",
        supports_deps=True,
        doc_url="https://bun.sh/docs",
    ),
    RuntimeKind.GO: RuntimeProfile(
        kind=RuntimeKind.GO,
        label="Go",
        interpreters=("go",),
        extensions=(".go",),
        marker_files=("go.mod", "go.sum"),
        entry_candidates=("main.go", "cmd/main.go", "server.go", "app.go"),
        manifest_files=("go.mod",),
        install_hint="go mod download",
        build_args=("build", "-o", "app"),
        needs_build=False,
        supports_deps=True,
        doc_url="https://go.dev/doc/",
    ),
    RuntimeKind.RUST: RuntimeProfile(
        kind=RuntimeKind.RUST,
        label="Rust",
        interpreters=("cargo",),
        extensions=(".rs",),
        marker_files=("Cargo.toml", "Cargo.lock"),
        entry_candidates=("src/main.rs", "main.rs"),
        manifest_files=("Cargo.toml",),
        install_hint="cargo fetch",
        build_args=("build", "--release"),
        needs_build=True,
        compiled_output="target/release",
        supports_deps=True,
        doc_url="https://doc.rust-lang.org/",
    ),
    RuntimeKind.JAVA: RuntimeProfile(
        kind=RuntimeKind.JAVA,
        label="Java",
        interpreters=("java",),
        extensions=(".java", ".jar", ".class"),
        marker_files=("pom.xml", "build.gradle", "build.gradle.kts", "gradlew"),
        entry_candidates=("Main.java", "App.java", "app.jar", "bot.jar", "main.jar"),
        manifest_files=("pom.xml", "build.gradle"),
        install_hint="mvn dependency:resolve",
        version_args=("-version",),
        needs_build=False,
        doc_url="https://docs.oracle.com/en/java/",
    ),
    RuntimeKind.PHP: RuntimeProfile(
        kind=RuntimeKind.PHP,
        label="PHP",
        interpreters=("php", "php8", "php8.2"),
        extensions=(".php",),
        marker_files=("composer.json", "composer.lock"),
        entry_candidates=("index.php", "main.php", "app.php", "bot.php", "server.php"),
        manifest_files=("composer.json",),
        install_hint="composer install",
        supports_deps=True,
        doc_url="https://www.php.net/docs.php",
    ),
    RuntimeKind.RUBY: RuntimeProfile(
        kind=RuntimeKind.RUBY,
        label="Ruby",
        interpreters=("ruby",),
        extensions=(".rb",),
        marker_files=("Gemfile", "Gemfile.lock", ".ruby-version"),
        entry_candidates=("main.rb", "app.rb", "bot.rb", "server.rb", "config.ru"),
        manifest_files=("Gemfile",),
        install_hint="bundle install",
        supports_deps=True,
        doc_url="https://www.ruby-lang.org/en/documentation/",
    ),
    RuntimeKind.SHELL: RuntimeProfile(
        kind=RuntimeKind.SHELL,
        label="Shell",
        interpreters=("bash", "sh"),
        extensions=(".sh", ".bash"),
        marker_files=("start.sh", "run.sh", "entrypoint.sh"),
        entry_candidates=("start.sh", "run.sh", "main.sh", "entrypoint.sh", "app.sh"),
        install_hint="",
        doc_url="https://www.gnu.org/software/bash/manual/",
    ),
    RuntimeKind.STATIC: RuntimeProfile(
        kind=RuntimeKind.STATIC,
        label="Static site",
        interpreters=("python3",),
        extensions=(".html", ".htm", ".css"),
        marker_files=("index.html", "public/index.html", "site.webmanifest"),
        entry_candidates=("index.html", "public/index.html", "dist/index.html"),
        install_hint="",
        doc_url="",
    ),
    RuntimeKind.UNKNOWN: RuntimeProfile(
        kind=RuntimeKind.UNKNOWN,
        label="Unknown",
        interpreters=(),
        extensions=(),
        marker_files=(),
        entry_candidates=(),
    ),
}


@dataclasses.dataclass(slots=True)
class DetectionResult:
    """
    Outcome of a runtime detection pass.

    Always constructible — an empty directory yields ``RuntimeKind.UNKNOWN``
    with zero confidence rather than an exception (legacy bug B3).
    """

    kind: RuntimeKind = RuntimeKind.UNKNOWN
    confidence: float = 0.0
    entry: str = ""
    interpreter: str = ""
    version: str = ""
    evidence: List[str] = dataclasses.field(default_factory=list)
    alternatives: List[Tuple[RuntimeKind, float]] = dataclasses.field(
        default_factory=list
    )
    file_count: int = 0
    manifest: str = ""

    @property
    def profile(self) -> RuntimeProfile:
        """The profile for the detected runtime."""
        return RUNTIME_PROFILES[self.kind]

    @property
    def is_confident(self) -> bool:
        """True when detection is reliable enough to deploy without asking."""
        return self.confidence >= cfg.DETECT_CONFIDENCE_THRESHOLD

    @property
    def is_runnable(self) -> bool:
        """True when both a runtime and an entry point were resolved."""
        return self.kind is not RuntimeKind.UNKNOWN and bool(self.entry)

    def render(self) -> str:
        """Render an HTML detection report."""
        lines = [
            UI.kv("Runtime", f"{self.kind.badge} {self.kind.label}"),
            UI.kv("Confidence", f"{UI.bar(self.confidence, 12)} {UI.pct(self.confidence)}"),
            UI.kv("Entry point", code(self.entry) if self.entry else UI.muted("none")),
        ]
        if self.interpreter:
            lines.append(UI.kv("Interpreter", code(self.interpreter)))
        if self.version:
            lines.append(UI.kv("Version", esc(self.version)))
        if self.manifest:
            lines.append(UI.kv("Manifest", code(self.manifest)))
        lines.append(UI.kv("Files scanned", str(self.file_count)))
        if self.evidence:
            lines.append("")
            lines.append(UI.muted("Evidence:"))
            for item in self.evidence[:8]:
                lines.append(f"  • {esc(item)}")
        if self.alternatives:
            alts = ", ".join(
                f"{k.label} ({UI.pct(c)})" for k, c in self.alternatives[:3]
            )
            lines.append("")
            lines.append(UI.kv("Also possible", esc(alts)))
        return "\n".join(lines)

    def to_dict(self) -> Dict[str, Any]:
        """JSON-safe projection."""
        return {
            "kind": self.kind.value,
            "confidence": round(self.confidence, 3),
            "entry": self.entry,
            "interpreter": self.interpreter,
            "version": self.version,
            "evidence": list(self.evidence),
            "alternatives": [(k.value, round(c, 3)) for k, c in self.alternatives],
            "file_count": self.file_count,
            "manifest": self.manifest,
        }


class RuntimeDetector:
    """
    Identifies which runtime a project directory needs.

    Scoring is additive across three signal classes: marker files (strongest),
    file-extension census (moderate) and shebang lines (weak but decisive for
    shell scripts).  Interpreter availability is verified asynchronously and
    cached, because probing five interpreters on every deploy was measurably
    slow in the legacy build.
    """

    MARKER_WEIGHT = 0.55
    EXTENSION_WEIGHT = 0.30
    ENTRY_WEIGHT = 0.10
    SHEBANG_WEIGHT = 0.05

    def __init__(self) -> None:
        self._interpreter_cache: Dict[str, Tuple[float, Tuple[str, str]]] = {}
        self._lock = threading.RLock()

    # ------------------------------------------------------------ interpreter
    async def which(self, name: str) -> str:
        """Return the absolute path of *name* on ``PATH``, or an empty string."""
        return await asyncio.to_thread(lambda: shutil.which(name) or "")

    async def probe_interpreter(self, name: str) -> Tuple[str, str]:
        """
        Resolve an interpreter's path and version string.

        Results are memoised for :data:`cfg.INTERPRETER_CACHE_TTL` seconds.
        Returns ``("", "")`` when the interpreter is absent or unresponsive.
        """
        with self._lock:
            entry = self._interpreter_cache.get(name)
            if entry and (time.monotonic() - entry[0]) < cfg.INTERPRETER_CACHE_TTL:
                return entry[1]

        path = await self.which(name)
        if not path:
            result = ("", "")
            with self._lock:
                self._interpreter_cache[name] = (time.monotonic(), result)
            return result

        profile = next(
            (p for p in RUNTIME_PROFILES.values() if name in p.interpreters),
            RUNTIME_PROFILES[RuntimeKind.PYTHON],
        )
        version = ""
        try:
            proc = await asyncio.create_subprocess_exec(
                path,
                *profile.version_args,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.STDOUT,
            )
            try:
                raw, _ = await asyncio.wait_for(
                    proc.communicate(), timeout=cfg.VERSION_PROBE_TIMEOUT
                )
            except asyncio.TimeoutError:
                with contextlib.suppress(ProcessLookupError):
                    proc.kill()
                await proc.wait()
                raw = b""
            version = raw.decode("utf-8", "replace").strip().splitlines()[0][:120] if raw else ""
        except (OSError, IndexError) as exc:
            log.debug("Version probe for %s failed: %s", name, exc)

        result = (path, version)
        with self._lock:
            self._interpreter_cache[name] = (time.monotonic(), result)
        return result

    async def resolve_interpreter(self, kind: RuntimeKind) -> Tuple[str, str]:
        """Return the first available interpreter for *kind* and its version."""
        profile = RUNTIME_PROFILES.get(kind)
        if profile is None:
            return "", ""
        for name in profile.interpreters:
            path, version = await self.probe_interpreter(name)
            if path:
                return path, version
        return "", ""

    async def available_runtimes(self) -> Dict[str, Dict[str, str]]:
        """Report which runtimes are installed on this host."""
        report: Dict[str, Dict[str, str]] = {}
        for kind, profile in RUNTIME_PROFILES.items():
            if kind is RuntimeKind.UNKNOWN or not profile.interpreters:
                continue
            path, version = await self.resolve_interpreter(kind)
            report[kind.value] = {
                "label": profile.label,
                "badge": kind.badge,
                "path": path,
                "version": version,
                "available": "1" if path else "0",
            }
        return report

    # -------------------------------------------------------------- scanning
    @staticmethod
    def _scan_tree(root: pathlib.Path) -> Tuple[Set[str], Counter, int, List[str]]:
        """
        Blocking directory walk.

        Returns ``(relative_file_set, extension_counter, file_count, shebangs)``.
        Depth and file count are bounded so a pathological upload cannot pin a
        worker thread forever.
        """
        found: Set[str] = set()
        extensions: Counter = collections.Counter()
        shebangs: List[str] = []
        count = 0
        root = root.resolve()

        for dirpath, dirnames, filenames in os.walk(root, onerror=lambda _e: None):
            current = pathlib.Path(dirpath)
            try:
                depth = len(current.relative_to(root).parts)
            except ValueError:
                continue
            if depth >= cfg.DETECT_MAX_DEPTH:
                dirnames[:] = []
            dirnames[:] = [d for d in dirnames if d not in cfg.STORAGE_SKIP_DIRS]

            for name in filenames:
                count += 1
                if count > cfg.DETECT_MAX_FILES:
                    return found, extensions, count, shebangs
                rel = str((current / name).relative_to(root)).replace(os.sep, "/")
                found.add(rel)
                suffix = pathlib.Path(name).suffix.lower()
                if suffix:
                    extensions[suffix] += 1
                if len(shebangs) < 24 and suffix in {"", ".sh", ".bash", ".py", ".rb"}:
                    line = RuntimeDetector._read_shebang(current / name)
                    if line:
                        shebangs.append(line)
        return found, extensions, count, shebangs

    @staticmethod
    def _read_shebang(path: pathlib.Path) -> str:
        """Read the first line of *path* when it is a shebang, else ``""``."""
        try:
            with path.open("rb") as handle:
                head = handle.readline(256)
        except OSError:
            return ""
        if not head.startswith(b"#!"):
            return ""
        return head.decode("utf-8", "replace").strip()

    async def detect(self, root: pathlib.Path) -> DetectionResult:
        """
        Detect the runtime for the project rooted at *root*.

        Never raises for a missing or empty directory; callers can rely on
        always receiving a populated :class:`DetectionResult`.
        """
        root = pathlib.Path(root)
        if not root.is_dir():
            return DetectionResult(
                evidence=[f"Directory does not exist: {root}"],
            )

        found, extensions, count, shebangs = await asyncio.to_thread(
            self._scan_tree, root
        )
        if not found:
            return DetectionResult(evidence=["Directory is empty"], file_count=0)

        lowered = {name.lower() for name in found}
        scores: Dict[RuntimeKind, float] = collections.defaultdict(float)
        evidence: Dict[RuntimeKind, List[str]] = collections.defaultdict(list)
        manifests: Dict[RuntimeKind, str] = {}

        # --- signal 1: marker files ---------------------------------------
        for kind, profile in RUNTIME_PROFILES.items():
            if kind is RuntimeKind.UNKNOWN:
                continue
            for marker in profile.marker_files:
                if marker.lower() in lowered:
                    scores[kind] += self.MARKER_WEIGHT
                    evidence[kind].append(f"marker file {marker}")
                    if marker in profile.manifest_files:
                        manifests.setdefault(kind, marker)
                    break

        # --- signal 2: extension census -----------------------------------
        source_total = sum(
            n
            for ext, n in extensions.items()
            if any(
                ext in p.extensions
                for k, p in RUNTIME_PROFILES.items()
                if k is not RuntimeKind.UNKNOWN
            )
        )
        if source_total:
            for kind, profile in RUNTIME_PROFILES.items():
                if kind is RuntimeKind.UNKNOWN:
                    continue
                owned = sum(extensions.get(ext, 0) for ext in profile.extensions)
                if owned:
                    share = owned / source_total
                    scores[kind] += self.EXTENSION_WEIGHT * share
                    evidence[kind].append(
                        f"{owned} {profile.label} source file(s) ({UI.pct(share)})"
                    )

        # --- signal 3: canonical entry names ------------------------------
        for kind, profile in RUNTIME_PROFILES.items():
            if kind is RuntimeKind.UNKNOWN:
                continue
            for candidate in profile.entry_candidates:
                if candidate.lower() in lowered:
                    scores[kind] += self.ENTRY_WEIGHT
                    evidence[kind].append(f"entry candidate {candidate}")
                    break

        # --- signal 4: shebangs -------------------------------------------
        for line in shebangs:
            token = line.lower()
            for kind, profile in RUNTIME_PROFILES.items():
                if kind is RuntimeKind.UNKNOWN:
                    continue
                if any(interp in token for interp in profile.interpreters):
                    scores[kind] += self.SHEBANG_WEIGHT
                    evidence[kind].append(f"shebang {UI.truncate(line, 48)}")
                    break

        # TypeScript with a package.json is Node, not Deno, unless Deno's own
        # manifest is present — an ambiguity the legacy build always got wrong.
        if "package.json" in lowered and RuntimeKind.DENO in scores:
            if not any(m in lowered for m in ("deno.json", "deno.jsonc", "deno.lock")):
                scores[RuntimeKind.DENO] *= 0.35
                evidence[RuntimeKind.NODE].append("package.json outranks Deno guess")

        if not scores:
            return DetectionResult(
                evidence=["No recognised runtime markers found"],
                file_count=count,
            )

        ranked = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
        best_kind, best_score = ranked[0]
        confidence = clamp(best_score, 0.0, 1.0)

        interpreter, version = await self.resolve_interpreter(best_kind)
        entry = await entry_finder.find(root, best_kind, known_files=found)

        result = DetectionResult(
            kind=best_kind,
            confidence=round(confidence, 3),
            entry=entry,
            interpreter=interpreter,
            version=version,
            evidence=evidence.get(best_kind, []),
            alternatives=[(k, round(clamp(s, 0.0, 1.0), 3)) for k, s in ranked[1:4]],
            file_count=count,
            manifest=manifests.get(best_kind, ""),
        )
        log.info(
            "Detected %s (%.0f%%) entry=%r in %s",
            best_kind.value,
            confidence * 100,
            entry,
            root.name,
        )
        return result


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 21 — ENTRY POINT DISCOVERY
# ══════════════════════════════════════════════════════════════════════════════


class EntryPointFinder:
    """
    Locates the file that should be executed for a project.

    Resolution order, strongest first: an explicit manifest declaration
    (``package.json`` ``main``/``scripts.start``, ``pyproject`` script, Procfile
    web line), then the runtime's canonical filename list, then a heuristic
    content scan for ``__main__`` guards and framework bootstraps, then finally
    the largest source file of the right extension.
    """

    _MAIN_GUARD = re.compile(r"if\s+__name__\s*==\s*['\"]__main__['\"]")
    _PY_SERVER = re.compile(
        r"\b(app\.run|uvicorn\.run|run_polling|start_polling|application\.run|"
        r"serve_forever|asyncio\.run)\b"
    )
    _JS_SERVER = re.compile(
        r"\b(app\.listen|server\.listen|client\.login|createServer|bot\.launch)\b"
    )

    def __init__(self) -> None:
        self._cache: Dict[str, Tuple[float, str]] = {}
        self._lock = threading.RLock()

    async def find(
        self,
        root: pathlib.Path,
        kind: RuntimeKind,
        *,
        known_files: Optional[Set[str]] = None,
    ) -> str:
        """
        Return the project-relative entry path, or ``""`` when undeterminable.

        Results are cached briefly keyed on directory mtime so repeated menu
        renders do not re-walk the tree.
        """
        root = pathlib.Path(root)
        if not root.is_dir():
            return ""

        cache_key = f"{root}:{kind.value}"
        try:
            stamp = root.stat().st_mtime
        except OSError:
            stamp = 0.0
        with self._lock:
            entry = self._cache.get(cache_key)
            if entry and entry[0] == stamp:
                return entry[1]

        files = known_files
        if files is None:
            found, _ext, _count, _sb = await asyncio.to_thread(
                RuntimeDetector._scan_tree, root
            )
            files = found

        resolved = (
            await self._from_manifest(root, kind, files)
            or self._from_candidates(root, kind, files)
            or await self._from_content(root, kind, files)
            or self._largest_source(root, kind, files)
        )
        with self._lock:
            self._cache[cache_key] = (stamp, resolved)
        return resolved

    def invalidate(self, root: Optional[pathlib.Path] = None) -> None:
        """Drop cached entry points for one directory, or all of them."""
        with self._lock:
            if root is None:
                self._cache.clear()
                return
            prefix = f"{pathlib.Path(root)}:"
            for key in [k for k in self._cache if k.startswith(prefix)]:
                self._cache.pop(key, None)

    # ---------------------------------------------------------- strategy one
    async def _from_manifest(
        self, root: pathlib.Path, kind: RuntimeKind, files: Set[str]
    ) -> str:
        """Read an explicit entry declaration out of a manifest file."""
        # Procfile is runtime-agnostic and always wins when present.
        if "Procfile" in files:
            declared = await asyncio.to_thread(self._read_procfile, root / "Procfile")
            if declared and declared in files:
                return declared

        if kind in {RuntimeKind.NODE, RuntimeKind.BUN} and "package.json" in files:
            declared = await asyncio.to_thread(
                self._read_package_json, root / "package.json"
            )
            if declared:
                if declared in files:
                    return declared
                stripped = declared.lstrip("./")
                if stripped in files:
                    return stripped

        if kind is RuntimeKind.DENO:
            for manifest in ("deno.json", "deno.jsonc"):
                if manifest in files:
                    declared = await asyncio.to_thread(
                        self._read_deno_json, root / manifest
                    )
                    if declared and declared.lstrip("./") in files:
                        return declared.lstrip("./")

        if kind is RuntimeKind.PYTHON and "pyproject.toml" in files:
            declared = await asyncio.to_thread(
                self._read_pyproject_entry, root / "pyproject.toml"
            )
            if declared and declared in files:
                return declared
        return ""

    @staticmethod
    def _read_procfile(path: pathlib.Path) -> str:
        """Extract the script path from a Procfile ``web:``/``worker:`` line."""
        try:
            text = path.read_text("utf-8", errors="replace")
        except OSError:
            return ""
        for line in text.splitlines():
            if ":" not in line:
                continue
            label, _, command = line.partition(":")
            if label.strip().lower() not in {"web", "worker", "bot", "app"}:
                continue
            for token in shlex.split(command.strip()):
                if "." in token and not token.startswith("-"):
                    return token.lstrip("./")
        return ""

    @staticmethod
    def _read_package_json(path: pathlib.Path) -> str:
        """Extract ``main`` or a script path from ``package.json``."""
        try:
            data = json.loads(path.read_text("utf-8", errors="replace"))
        except (OSError, ValueError):
            return ""
        if not isinstance(data, dict):
            return ""
        scripts = data.get("scripts")
        if isinstance(scripts, dict):
            for key in ("start", "serve", "dev", "main"):
                command = scripts.get(key)
                if not isinstance(command, str):
                    continue
                for token in shlex.split(command):
                    if token.endswith((".js", ".mjs", ".cjs", ".ts")):
                        return token.lstrip("./")
        main = data.get("main")
        if isinstance(main, str) and main.strip():
            return main.strip().lstrip("./")
        return ""

    @staticmethod
    def _read_deno_json(path: pathlib.Path) -> str:
        """Extract a task entry from ``deno.json``."""
        try:
            raw = path.read_text("utf-8", errors="replace")
            # Tolerate JSONC by stripping full-line comments.
            cleaned = "\n".join(
                line for line in raw.splitlines() if not line.strip().startswith("//")
            )
            data = json.loads(cleaned)
        except (OSError, ValueError):
            return ""
        if not isinstance(data, dict):
            return ""
        tasks = data.get("tasks")
        if isinstance(tasks, dict):
            for key in ("start", "dev", "serve"):
                command = tasks.get(key)
                if isinstance(command, str):
                    for token in shlex.split(command):
                        if token.endswith((".ts", ".js", ".tsx")):
                            return token
        return ""

    @staticmethod
    def _read_pyproject_entry(path: pathlib.Path) -> str:
        """Best-effort extraction of a module path from ``pyproject.toml``."""
        try:
            text = path.read_text("utf-8", errors="replace")
        except OSError:
            return ""
        match = re.search(
            r"^\s*\[project\.scripts\]\s*$(.*?)(^\s*\[|\Z)",
            text,
            re.MULTILINE | re.DOTALL,
        )
        if match:
            block = match.group(1)
            first = re.search(r'=\s*"([^":]+)', block)
            if first:
                module = first.group(1).strip()
                return module.replace(".", "/") + ".py"
        return ""

    # ---------------------------------------------------------- strategy two
    @staticmethod
    def _from_candidates(
        root: pathlib.Path, kind: RuntimeKind, files: Set[str]
    ) -> str:
        """Match against the runtime's canonical entry filenames."""
        profile = RUNTIME_PROFILES.get(kind)
        if profile is None:
            return ""
        lookup = {name.lower(): name for name in files}
        for candidate in profile.entry_candidates:
            hit = lookup.get(candidate.lower())
            if hit and (root / hit).is_file():
                return hit
        # Root-level match on basename, e.g. "src/bot.py" for candidate "bot.py".
        basenames = {c.lower() for c in profile.entry_candidates if "/" not in c}
        depth_sorted = sorted(files, key=lambda p: (p.count("/"), len(p)))
        for rel in depth_sorted:
            if rel.rsplit("/", 1)[-1].lower() in basenames:
                return rel
        return ""

    # -------------------------------------------------------- strategy three
    async def _from_content(
        self, root: pathlib.Path, kind: RuntimeKind, files: Set[str]
    ) -> str:
        """Score candidate sources by looking for bootstrap patterns."""
        profile = RUNTIME_PROFILES.get(kind)
        if profile is None or not profile.extensions:
            return ""
        candidates = [
            rel
            for rel in files
            if profile.matches_extension(rel) and rel.count("/") <= 2
        ]
        if not candidates:
            return ""
        candidates.sort(key=lambda p: (p.count("/"), len(p)))
        scored = await asyncio.to_thread(
            self._score_contents, root, candidates[: cfg.DETECT_CONTENT_SCAN_LIMIT], kind
        )
        if not scored:
            return ""
        best, score = max(scored.items(), key=lambda kv: kv[1])
        return best if score > 0 else ""

    @classmethod
    def _score_contents(
        cls, root: pathlib.Path, candidates: Sequence[str], kind: RuntimeKind
    ) -> Dict[str, int]:
        """Blocking helper: grade each candidate on bootstrap heuristics."""
        scores: Dict[str, int] = {}
        for rel in candidates:
            path = root / rel
            try:
                if path.stat().st_size > cfg.DETECT_CONTENT_MAX_BYTES:
                    continue
                text = path.read_text("utf-8", errors="replace")
            except OSError:
                continue
            score = 0
            if kind is RuntimeKind.PYTHON:
                if cls._MAIN_GUARD.search(text):
                    score += 5
                if cls._PY_SERVER.search(text):
                    score += 4
                if "def main(" in text:
                    score += 2
            elif kind in {RuntimeKind.NODE, RuntimeKind.BUN, RuntimeKind.DENO}:
                if cls._JS_SERVER.search(text):
                    score += 5
                if "require(" in text or "import " in text:
                    score += 1
            elif kind is RuntimeKind.GO:
                if re.search(r"func\s+main\s*\(", text):
                    score += 6
                if "package main" in text:
                    score += 3
            elif kind is RuntimeKind.RUST:
                if re.search(r"fn\s+main\s*\(", text):
                    score += 6
            elif kind is RuntimeKind.JAVA:
                if "public static void main" in text:
                    score += 6
            elif kind is RuntimeKind.PHP:
                if "<?php" in text:
                    score += 2
            elif kind is RuntimeKind.RUBY:
                if "__FILE__ == $0" in text:
                    score += 5
            if rel.count("/") == 0:
                score += 1
            if score:
                scores[rel] = score
        return scores

    # --------------------------------------------------------- strategy four
    @staticmethod
    def _largest_source(
        root: pathlib.Path, kind: RuntimeKind, files: Set[str]
    ) -> str:
        """Last resort: the biggest source file of the correct extension."""
        profile = RUNTIME_PROFILES.get(kind)
        if profile is None or not profile.extensions:
            return ""
        best = ""
        best_size = -1
        for rel in files:
            if not profile.matches_extension(rel):
                continue
            if any(part in cfg.STORAGE_SKIP_DIRS for part in rel.split("/")):
                continue
            try:
                size = (root / rel).stat().st_size
            except OSError:
                continue
            if size > best_size:
                best, best_size = rel, size
        return best

    async def validate(self, root: pathlib.Path, entry: str) -> Tuple[bool, str]:
        """
        Verify that *entry* is a usable, in-sandbox, non-empty file.

        Returns ``(ok, message)``.
        """
        if not entry:
            return False, "No entry point selected."
        try:
            target = path_guard.resolve(root, entry)
        except PathViolation as exc:
            return False, str(exc)
        if not target.is_file():
            return False, f"Entry file not found: {entry}"
        try:
            if target.stat().st_size == 0:
                return False, f"Entry file is empty: {entry}"
        except OSError as exc:
            return False, f"Cannot stat entry file: {exc}"
        return True, "Entry point looks good."


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 22 — DEPENDENCY RESOLVER
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class DependencyPlan:
    """A resolved set of packages to install for one project."""

    kind: RuntimeKind
    declared: List[str] = dataclasses.field(default_factory=list)
    inferred: List[str] = dataclasses.field(default_factory=list)
    skipped: List[str] = dataclasses.field(default_factory=list)
    manifest: str = ""
    manifest_path: str = ""
    use_manifest: bool = False

    @property
    def packages(self) -> List[str]:
        """Every package to install, de-duplicated, declaration order first."""
        seen: Set[str] = set()
        ordered: List[str] = []
        for name in [*self.declared, *self.inferred]:
            key = name.lower().strip()
            if key and key not in seen:
                seen.add(key)
                ordered.append(name.strip())
        return ordered

    @property
    def is_empty(self) -> bool:
        """True when there is nothing to install."""
        return not self.packages and not self.use_manifest

    def render(self) -> str:
        """Render an HTML plan summary."""
        lines = [UI.kv("Runtime", f"{self.kind.badge} {self.kind.label}")]
        if self.manifest:
            lines.append(UI.kv("Manifest", code(self.manifest)))
        lines.append(UI.kv("Declared", str(len(self.declared))))
        lines.append(UI.kv("Auto-detected", str(len(self.inferred))))
        if self.inferred:
            preview = ", ".join(self.inferred[:10])
            if len(self.inferred) > 10:
                preview += f" +{len(self.inferred) - 10} more"
            lines.append(f"  {UI.muted(esc(preview))}")
        if self.skipped:
            lines.append(UI.kv("Skipped (stdlib/local)", str(len(self.skipped))))
        return "\n".join(lines)


class DependencyResolver:
    """
    Works out what a project needs installed before it can run.

    For Python the resolver parses the AST of every source file and maps import
    names onto PyPI distribution names via :data:`IMPORT_TO_PACKAGE`, filtering
    out the standard library and first-party modules.  The legacy build used a
    regular expression over raw text, which happily tried to ``pip install os``
    and, worse, treated commented-out imports as real (bug B5).
    """

    _STDLIB: FrozenSet[str] = frozenset(sys.stdlib_module_names) | frozenset(
        {"__future__", "__main__", "builtins", "test"}
    )

    _REQ_LINE = re.compile(
        r"^\s*(?P<name>[A-Za-z0-9][A-Za-z0-9._-]*)\s*"
        r"(?P<extras>\[[^\]]+\])?\s*"
        r"(?P<spec>(==|>=|<=|~=|!=|>|<).*)?\s*$"
    )

    def __init__(self) -> None:
        self._lock = threading.RLock()

    # -------------------------------------------------------------- planning
    async def plan(
        self,
        root: pathlib.Path,
        kind: RuntimeKind,
        *,
        include_inferred: bool = True,
    ) -> DependencyPlan:
        """Build a :class:`DependencyPlan` for the project at *root*."""
        root = pathlib.Path(root)
        profile = RUNTIME_PROFILES.get(kind, RUNTIME_PROFILES[RuntimeKind.UNKNOWN])
        plan = DependencyPlan(kind=kind)

        for manifest in profile.manifest_files:
            candidate = root / manifest
            if candidate.is_file():
                plan.manifest = manifest
                plan.manifest_path = str(candidate)
                plan.use_manifest = True
                break

        if kind is RuntimeKind.PYTHON:
            if plan.manifest == "requirements.txt":
                plan.declared = await asyncio.to_thread(
                    self.parse_requirements, root / "requirements.txt"
                )
            elif plan.manifest == "pyproject.toml":
                plan.declared = await asyncio.to_thread(
                    self.parse_pyproject, root / "pyproject.toml"
                )
            if include_inferred:
                inferred, skipped = await self.infer_python(root, set(plan.declared))
                plan.inferred = inferred
                plan.skipped = skipped
        elif kind in {RuntimeKind.NODE, RuntimeKind.BUN}:
            if plan.manifest == "package.json":
                plan.declared = await asyncio.to_thread(
                    self.parse_package_json, root / "package.json"
                )
        elif kind is RuntimeKind.GO:
            plan.declared = await asyncio.to_thread(self.parse_go_mod, root / "go.mod")
        elif kind is RuntimeKind.RUST:
            plan.declared = await asyncio.to_thread(
                self.parse_cargo_toml, root / "Cargo.toml"
            )
        elif kind is RuntimeKind.PHP:
            plan.declared = await asyncio.to_thread(
                self.parse_composer_json, root / "composer.json"
            )
        elif kind is RuntimeKind.RUBY:
            plan.declared = await asyncio.to_thread(self.parse_gemfile, root / "Gemfile")

        return plan

    # ----------------------------------------------------- manifest parsers
    @classmethod
    def parse_requirements(cls, path: pathlib.Path) -> List[str]:
        """
        Parse ``requirements.txt`` into a list of requirement strings.

        Comments, blank lines, ``-r`` includes and options are handled; editable
        installs and VCS URLs are passed through untouched.
        """
        try:
            text = path.read_text("utf-8", errors="replace")
        except OSError:
            return []
        out: List[str] = []
        for raw in text.splitlines():
            line = raw.split("#", 1)[0].strip()
            if not line:
                continue
            if line.startswith("-r") or line.startswith("--requirement"):
                nested = line.split(maxsplit=1)
                if len(nested) == 2:
                    child = path.parent / nested[1].strip()
                    if child.is_file() and child != path:
                        out.extend(cls.parse_requirements(child))
                continue
            if line.startswith("-"):
                continue
            if line.startswith(("git+", "http://", "https://")) or "://" in line:
                out.append(line)
                continue
            if cls._REQ_LINE.match(line):
                out.append(line)
        return out

    @staticmethod
    def parse_pyproject(path: pathlib.Path) -> List[str]:
        """Extract ``project.dependencies`` entries from ``pyproject.toml``."""
        try:
            text = path.read_text("utf-8", errors="replace")
        except OSError:
            return []
        out: List[str] = []
        match = re.search(
            r"dependencies\s*=\s*\[(?P<body>.*?)\]", text, re.DOTALL
        )
        if match:
            for item in re.findall(r'["\']([^"\']+)["\']', match.group("body")):
                cleaned = item.strip()
                if cleaned:
                    out.append(cleaned)
        # Poetry-style table.
        poetry = re.search(
            r"^\s*\[tool\.poetry\.dependencies\]\s*$(?P<body>.*?)(^\s*\[|\Z)",
            text,
            re.MULTILINE | re.DOTALL,
        )
        if poetry:
            for line in poetry.group("body").splitlines():
                if "=" not in line or line.strip().startswith("#"):
                    continue
                name = line.split("=", 1)[0].strip().strip('"')
                if name and name.lower() != "python":
                    out.append(name)
        return out

    @staticmethod
    def parse_package_json(path: pathlib.Path) -> List[str]:
        """Extract runtime dependency names from ``package.json``."""
        try:
            data = json.loads(path.read_text("utf-8", errors="replace"))
        except (OSError, ValueError):
            return []
        if not isinstance(data, dict):
            return []
        out: List[str] = []
        for section in ("dependencies", "devDependencies"):
            block = data.get(section)
            if isinstance(block, dict):
                for name, version in block.items():
                    if isinstance(name, str) and name:
                        spec = version if isinstance(version, str) else ""
                        out.append(f"{name}@{spec}" if spec else name)
        return out

    @staticmethod
    def parse_go_mod(path: pathlib.Path) -> List[str]:
        """Extract module requirements from ``go.mod``."""
        try:
            text = path.read_text("utf-8", errors="replace")
        except OSError:
            return []
        out: List[str] = []
        block = False
        for raw in text.splitlines():
            line = raw.strip()
            if line.startswith("require ("):
                block = True
                continue
            if block and line == ")":
                block = False
                continue
            if block and line and not line.startswith("//"):
                out.append(line.split()[0])
            elif line.startswith("require ") and not line.endswith("("):
                parts = line.split()
                if len(parts) >= 2:
                    out.append(parts[1])
        return out

    @staticmethod
    def parse_cargo_toml(path: pathlib.Path) -> List[str]:
        """Extract crate names from ``Cargo.toml``."""
        try:
            text = path.read_text("utf-8", errors="replace")
        except OSError:
            return []
        match = re.search(
            r"^\s*\[dependencies\]\s*$(?P<body>.*?)(^\s*\[|\Z)",
            text,
            re.MULTILINE | re.DOTALL,
        )
        if not match:
            return []
        out: List[str] = []
        for line in match.group("body").splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or "=" not in stripped:
                continue
            out.append(stripped.split("=", 1)[0].strip())
        return out

    @staticmethod
    def parse_composer_json(path: pathlib.Path) -> List[str]:
        """Extract package names from ``composer.json``."""
        try:
            data = json.loads(path.read_text("utf-8", errors="replace"))
        except (OSError, ValueError):
            return []
        require = data.get("require") if isinstance(data, dict) else None
        if not isinstance(require, dict):
            return []
        return [name for name in require if isinstance(name, str) and name != "php"]

    @staticmethod
    def parse_gemfile(path: pathlib.Path) -> List[str]:
        """Extract gem names from a ``Gemfile``."""
        try:
            text = path.read_text("utf-8", errors="replace")
        except OSError:
            return []
        return re.findall(r"^\s*gem\s+['\"]([^'\"]+)['\"]", text, re.MULTILINE)

    # -------------------------------------------------------- python imports
    async def infer_python(
        self, root: pathlib.Path, declared: Set[str]
    ) -> Tuple[List[str], List[str]]:
        """
        Infer missing PyPI packages from the project's ``import`` statements.

        Returns ``(packages_to_install, skipped_module_names)``.
        """
        imports, local = await asyncio.to_thread(self._collect_python_imports, root)
        declared_norm = {self._normalise(d) for d in declared}
        install: List[str] = []
        skipped: List[str] = []

        for module in sorted(imports):
            top = module.split(".", 1)[0]
            if not top or top.startswith("_"):
                skipped.append(module)
                continue
            if top in self._STDLIB:
                skipped.append(module)
                continue
            if top in local:
                skipped.append(module)
                continue
            package = IMPORT_TO_PACKAGE.get(top, top)
            if self._normalise(package) in declared_norm:
                skipped.append(module)
                continue
            if package not in install:
                install.append(package)
        return install, skipped

    @staticmethod
    def _normalise(requirement: str) -> str:
        """Reduce a requirement string to a comparable distribution name."""
        name = re.split(r"[<>=!~\[;@]", requirement, 1)[0].strip()
        return name.lower().replace("_", "-")

    @classmethod
    def _collect_python_imports(
        cls, root: pathlib.Path
    ) -> Tuple[Set[str], Set[str]]:
        """
        Blocking helper: AST-parse every ``.py`` file under *root*.

        Returns ``(imported_module_names, first_party_module_names)``.  Files
        that fail to parse are skipped with a debug log rather than aborting the
        whole scan — a half-broken upload should still deploy its good parts.
        """
        imports: Set[str] = set()
        local: Set[str] = set()
        root = pathlib.Path(root)
        scanned = 0

        for dirpath, dirnames, filenames in os.walk(root, onerror=lambda _e: None):
            dirnames[:] = [d for d in dirnames if d not in cfg.STORAGE_SKIP_DIRS]
            current = pathlib.Path(dirpath)
            if (current / "__init__.py").exists() and current != root:
                local.add(current.name)
            for name in filenames:
                if not name.endswith(".py"):
                    continue
                local.add(name[:-3])
                if scanned >= cfg.DEPS_MAX_SCAN_FILES:
                    continue
                path = current / name
                try:
                    if path.stat().st_size > cfg.DEPS_MAX_FILE_BYTES:
                        continue
                    source = path.read_text("utf-8", errors="replace")
                except OSError:
                    continue
                scanned += 1
                try:
                    tree = ast.parse(source, filename=str(path))
                except (SyntaxError, ValueError) as exc:
                    log.debug("Skipping unparsable %s: %s", path.name, exc)
                    continue
                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        for alias in node.names:
                            imports.add(alias.name)
                    elif isinstance(node, ast.ImportFrom):
                        if node.level and node.level > 0:
                            continue  # relative import — always first-party
                        if node.module:
                            imports.add(node.module)
        return imports, local

    async def write_requirements(
        self, root: pathlib.Path, packages: Sequence[str], *, merge: bool = True
    ) -> Tuple[int, str]:
        """
        Write or extend ``requirements.txt``.

        Returns ``(lines_added, absolute_path)``.  Existing pins are preserved
        when *merge* is true.
        """
        target = pathlib.Path(root) / "requirements.txt"
        existing: List[str] = []
        if merge and target.is_file():
            existing = await asyncio.to_thread(self.parse_requirements, target)
        have = {self._normalise(item) for item in existing}
        added: List[str] = []
        for package in packages:
            if self._normalise(package) not in have:
                added.append(package)
                have.add(self._normalise(package))

        if not added and target.is_file():
            return 0, str(target)

        body = "\n".join([*existing, *added]).strip() + "\n"
        header = (
            "# Generated by RUHI X HOSTING — auto-detected dependencies\n"
            f"# {utc_now_iso()}\n"
        )
        await asyncio.to_thread(
            target.write_text, header + body, "utf-8"
        )
        entry_finder.invalidate(root)
        return len(added), str(target)

    def extract_missing_module(self, log_text: str) -> str:
        """
        Pull the module name out of a ``ModuleNotFoundError`` traceback.

        This is what powers auto-healing: a crashed project's log tail is fed
        in, and the missing distribution is installed automatically.
        """
        patterns = (
            r"ModuleNotFoundError:\s*No module named ['\"]([A-Za-z0-9_.]+)['\"]",
            r"ImportError:\s*No module named ['\"]?([A-Za-z0-9_.]+)['\"]?",
            r"ImportError:\s*cannot import name ['\"][^'\"]+['\"] from ['\"]([A-Za-z0-9_.]+)['\"]",
        )
        for pattern in patterns:
            match = re.search(pattern, log_text)
            if match:
                top = match.group(1).split(".", 1)[0]
                if top and top not in self._STDLIB:
                    return IMPORT_TO_PACKAGE.get(top, top)
        return ""

    def extract_missing_node_module(self, log_text: str) -> str:
        """Pull a package name out of a Node ``MODULE_NOT_FOUND`` error."""
        match = re.search(r"Cannot find module ['\"]([^'\"]+)['\"]", log_text)
        if not match:
            return ""
        name = match.group(1)
        if name.startswith((".", "/")):
            return ""
        parts = name.split("/")
        if name.startswith("@") and len(parts) >= 2:
            return "/".join(parts[:2])
        return parts[0]


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 23 — DEPENDENCY INSTALLER
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class InstallResult:
    """Outcome of one dependency installation run."""

    ok: bool = False
    installed: List[str] = dataclasses.field(default_factory=list)
    failed: List[str] = dataclasses.field(default_factory=list)
    output: str = ""
    duration: float = 0.0
    command: str = ""
    exit_code: int = -1
    timed_out: bool = False

    def render(self) -> str:
        """Render an HTML installation report."""
        icon = "✅" if self.ok else ("⏱" if self.timed_out else "❌")
        lines = [
            f"{icon} <b>{'Installed' if self.ok else 'Installation failed'}</b>",
            UI.kv("Command", code(UI.truncate(self.command, 90))),
            UI.kv("Exit code", str(self.exit_code)),
            UI.kv("Duration", UI.fmt_duration(self.duration)),
        ]
        if self.installed:
            lines.append(UI.kv("Packages", str(len(self.installed))))
            lines.append(f"  {UI.muted(esc(', '.join(self.installed[:12])))}")
        if self.failed:
            lines.append(UI.kv("Failed", esc(", ".join(self.failed[:8]))))
        tail = "\n".join(self.output.strip().splitlines()[-12:])
        if tail:
            lines.append("")
            lines.append(pre_block(tail))
        return "\n".join(lines)


class DependencyInstaller:
    """
    Runs package managers on behalf of a project.

    Every invocation goes through :meth:`_run` which enforces a timeout, caps
    captured output and never uses ``shell=True``.  The legacy build built a
    shell string by concatenating package names straight from a crash log,
    which is precisely the kind of thing that turns a missing-module autofix
    into arbitrary command execution.
    """

    def __init__(self) -> None:
        self._active: Dict[str, float] = {}
        self._lock = threading.RLock()

    def is_busy(self, project_id: str) -> bool:
        """Return whether an install is already running for this project."""
        with self._lock:
            return str(project_id) in self._active

    def active_installs(self) -> Dict[str, float]:
        """Return ``{project_id: elapsed_seconds}`` for running installs."""
        now = time.monotonic()
        with self._lock:
            return {pid: round(now - started, 1) for pid, started in self._active.items()}

    @contextlib.contextmanager
    def _claim(self, project_id: str) -> Iterator[None]:
        """Mark a project as installing for the duration of the block."""
        pid = str(project_id)
        with self._lock:
            self._active[pid] = time.monotonic()
        try:
            yield
        finally:
            with self._lock:
                self._active.pop(pid, None)

    # ------------------------------------------------------------- execution
    async def _run(
        self,
        argv: Sequence[str],
        *,
        cwd: pathlib.Path,
        timeout: float,
        env: Optional[Mapping[str, str]] = None,
        on_output: Optional[Callable[[str], Awaitable[None]]] = None,
    ) -> Tuple[int, str, bool]:
        """
        Execute *argv* and capture its combined output.

        Returns ``(exit_code, output, timed_out)``.  Output is streamed line by
        line so *on_output* can drive a live progress message, and truncated to
        :data:`cfg.INSTALL_MAX_OUTPUT_BYTES` to protect the database.
        """
        merged = dict(os.environ)
        merged.update(
            {
                "PIP_DISABLE_PIP_VERSION_CHECK": "1",
                "PIP_NO_INPUT": "1",
                "PYTHONUNBUFFERED": "1",
                "NO_COLOR": "1",
                "CI": "1",
            }
        )
        for blocked in cfg.ENV_BLOCKLIST:
            merged.pop(blocked, None)
        if env:
            merged.update(dict(env))

        log.info("Installer exec: %s (cwd=%s)", " ".join(argv[:6]), cwd)
        try:
            proc = await asyncio.create_subprocess_exec(
                *argv,
                cwd=str(cwd),
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.STDOUT,
                stdin=asyncio.subprocess.DEVNULL,
                env=merged,
                start_new_session=True,
            )
        except (OSError, ValueError) as exc:
            return -1, f"Failed to launch {argv[0]}: {exc}", False

        chunks: List[str] = []
        total = 0
        timed_out = False

        async def _pump() -> None:
            nonlocal total
            assert proc.stdout is not None
            while True:
                raw = await proc.stdout.readline()
                if not raw:
                    break
                line = raw.decode("utf-8", "replace").rstrip()
                if total < cfg.INSTALL_MAX_OUTPUT_BYTES:
                    chunks.append(line)
                    total += len(line) + 1
                if on_output is not None and line:
                    with contextlib.suppress(Exception):
                        await on_output(line)

        try:
            await asyncio.wait_for(_pump(), timeout=timeout)
            await asyncio.wait_for(proc.wait(), timeout=15)
        except asyncio.TimeoutError:
            timed_out = True
            log.warning("Installer timed out after %.0fs: %s", timeout, argv[0])
            await terminate_process_tree(proc)
        finally:
            if proc.returncode is None:
                await terminate_process_tree(proc)

        return int(proc.returncode or -1), "\n".join(chunks), timed_out

    # ------------------------------------------------------------- entry API
    async def install(
        self,
        project: ProjectRecord,
        plan: DependencyPlan,
        *,
        on_output: Optional[Callable[[str], Awaitable[None]]] = None,
    ) -> InstallResult:
        """Install everything in *plan* for *project*, dispatching by runtime."""
        if self.is_busy(project.project_id):
            return InstallResult(
                ok=False,
                output="An installation is already running for this project.",
                command="(none)",
            )
        if plan.is_empty:
            return InstallResult(
                ok=True, output="Nothing to install.", command="(none)", exit_code=0
            )

        root = project.path
        started = time.monotonic()
        with self._claim(project.project_id):
            if plan.kind is RuntimeKind.PYTHON:
                result = await self._install_python(project, plan, on_output=on_output)
            elif plan.kind in {RuntimeKind.NODE, RuntimeKind.BUN}:
                result = await self._install_node(project, plan, on_output=on_output)
            elif plan.kind is RuntimeKind.GO:
                result = await self._install_generic(
                    root, ["go", "mod", "download"], plan, on_output=on_output
                )
            elif plan.kind is RuntimeKind.RUST:
                result = await self._install_generic(
                    root, ["cargo", "fetch"], plan, on_output=on_output
                )
            elif plan.kind is RuntimeKind.PHP:
                result = await self._install_generic(
                    root,
                    ["composer", "install", "--no-interaction", "--no-progress"],
                    plan,
                    on_output=on_output,
                )
            elif plan.kind is RuntimeKind.RUBY:
                result = await self._install_generic(
                    root, ["bundle", "install"], plan, on_output=on_output
                )
            else:
                result = InstallResult(
                    ok=True,
                    output=f"{plan.kind.label} needs no dependency step.",
                    command="(none)",
                    exit_code=0,
                )

        result.duration = time.monotonic() - started
        await self._record(project, result, plan)
        return result

    async def _install_python(
        self,
        project: ProjectRecord,
        plan: DependencyPlan,
        *,
        on_output: Optional[Callable[[str], Awaitable[None]]] = None,
    ) -> InstallResult:
        """Install Python packages with ``pip``, preferring the project venv."""
        python = await venvs.python_for(project)
        argv: List[str] = [python, "-m", "pip", "install", "--no-cache-dir"]
        if not await venvs.exists(project):
            argv.append("--user")
        if cfg.PIP_INDEX_URL:
            argv.extend(["--index-url", cfg.PIP_INDEX_URL])
        if cfg.PIP_EXTRA_ARGS:
            argv.extend(shlex.split(cfg.PIP_EXTRA_ARGS))

        targets: List[str] = []
        manifest = project.path / "requirements.txt"
        if plan.use_manifest and manifest.is_file():
            argv.extend(["-r", "requirements.txt"])
            targets = list(plan.declared)
        packages = [p for p in plan.packages if p not in plan.declared] if plan.use_manifest else plan.packages
        safe_packages = [p for p in packages if self._is_safe_spec(p)]
        rejected = [p for p in packages if not self._is_safe_spec(p)]
        argv.extend(safe_packages)
        targets.extend(safe_packages)

        if len(argv) <= 5:
            return InstallResult(
                ok=True, output="Nothing to install.", command="(none)", exit_code=0
            )

        code_, output, timed_out = await self._run(
            argv,
            cwd=project.path,
            timeout=cfg.INSTALL_TIMEOUT,
            on_output=on_output,
        )
        ok = code_ == 0 and not timed_out
        return InstallResult(
            ok=ok,
            installed=targets if ok else [],
            failed=([] if ok else targets) + rejected,
            output=output,
            command=" ".join(argv),
            exit_code=code_,
            timed_out=timed_out,
        )

    async def _install_node(
        self,
        project: ProjectRecord,
        plan: DependencyPlan,
        *,
        on_output: Optional[Callable[[str], Awaitable[None]]] = None,
    ) -> InstallResult:
        """Install Node packages, choosing the manager from the lockfile."""
        root = project.path
        if (root / "bun.lockb").is_file() and shutil.which("bun"):
            argv = ["bun", "install"]
        elif (root / "pnpm-lock.yaml").is_file() and shutil.which("pnpm"):
            argv = ["pnpm", "install", "--reporter=append-only"]
        elif (root / "yarn.lock").is_file() and shutil.which("yarn"):
            argv = ["yarn", "install", "--non-interactive"]
        elif (root / "package-lock.json").is_file():
            argv = ["npm", "ci", "--no-audit", "--no-fund"]
        else:
            argv = ["npm", "install", "--no-audit", "--no-fund"]

        if not (root / "package.json").is_file():
            extras = [p for p in plan.packages if self._is_safe_spec(p)]
            if not extras:
                return InstallResult(
                    ok=True,
                    output="No package.json and nothing to add.",
                    command="(none)",
                    exit_code=0,
                )
            argv = ["npm", "install", "--no-audit", "--no-fund", *extras]

        code_, output, timed_out = await self._run(
            argv, cwd=root, timeout=cfg.INSTALL_TIMEOUT, on_output=on_output
        )
        ok = code_ == 0 and not timed_out
        return InstallResult(
            ok=ok,
            installed=plan.declared if ok else [],
            failed=[] if ok else plan.declared,
            output=output,
            command=" ".join(argv),
            exit_code=code_,
            timed_out=timed_out,
        )

    async def _install_generic(
        self,
        root: pathlib.Path,
        argv: Sequence[str],
        plan: DependencyPlan,
        *,
        on_output: Optional[Callable[[str], Awaitable[None]]] = None,
    ) -> InstallResult:
        """Run a fixed dependency command, failing cleanly if it is absent."""
        if not shutil.which(argv[0]):
            return InstallResult(
                ok=False,
                output=f"{argv[0]} is not installed on this host.",
                command=" ".join(argv),
                exit_code=127,
            )
        code_, output, timed_out = await self._run(
            argv, cwd=root, timeout=cfg.INSTALL_TIMEOUT, on_output=on_output
        )
        ok = code_ == 0 and not timed_out
        return InstallResult(
            ok=ok,
            installed=plan.declared if ok else [],
            failed=[] if ok else plan.declared,
            output=output,
            command=" ".join(argv),
            exit_code=code_,
            timed_out=timed_out,
        )

    async def install_single(
        self, project: ProjectRecord, package: str
    ) -> InstallResult:
        """
        Install exactly one package — the auto-heal path.

        The specification is validated before it ever reaches ``argv``, so a
        crafted traceback cannot smuggle flags or paths into the command.
        """
        if not self._is_safe_spec(package):
            return InstallResult(
                ok=False,
                output=f"Rejected unsafe package specification: {package!r}",
                command="(none)",
            )
        kind = RuntimeKind.parse(project.project_type)
        plan = DependencyPlan(kind=kind, inferred=[package])
        return await self.install(project, plan)

    @staticmethod
    def _is_safe_spec(spec: str) -> bool:
        """
        Validate a package specification before shelling out.

        Accepts ``name``, ``name[extra]``, ``name==1.2.3``, ``name@^1.0`` and
        scoped npm names.  Rejects anything containing whitespace, shell
        metacharacters, path separators or a leading dash.
        """
        candidate = (spec or "").strip()
        if not candidate or len(candidate) > 160:
            return False
        if candidate.startswith("-"):
            return False
        if any(ch in candidate for ch in ' \t\n;|&$`><()\\"\''):
            return False
        if "/" in candidate and not candidate.startswith("@"):
            return False
        return bool(
            re.fullmatch(
                r"@?[A-Za-z0-9][A-Za-z0-9._/-]*"
                r"(\[[A-Za-z0-9,._-]+\])?"
                r"([<>=!~^@][A-Za-z0-9._*+-]*)*",
                candidate,
            )
        )

    async def _record(
        self, project: ProjectRecord, result: InstallResult, plan: DependencyPlan
    ) -> None:
        """Persist an install attempt to the deployment log and audit trail."""
        await db.aexecute(
            """
            INSERT INTO deployment_logs (
                project_id, user_id, action, status, message, duration, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                project.project_id,
                project.user_id,
                "install",
                "success" if result.ok else "failed",
                UI.truncate(result.output, 4000),
                round(result.duration, 3),
                utc_now_iso(),
            ),
        )
        await audit.record(
            project.user_id,
            AUDIT_ACTIONS["DEPS_INSTALL"],
            target=project.project_id,
            detail=f"{plan.kind.value}: {len(result.installed)} ok, {len(result.failed)} failed",
            success=result.ok,
        )
        quotas.invalidate_storage(project.user_id)

    async def freeze(self, project: ProjectRecord) -> List[str]:
        """Return ``pip freeze`` output for a project's environment."""
        python = await venvs.python_for(project)
        code_, output, _ = await self._run(
            [python, "-m", "pip", "freeze"],
            cwd=project.path,
            timeout=cfg.VERSION_PROBE_TIMEOUT * 4,
        )
        if code_ != 0:
            return []
        return [line.strip() for line in output.splitlines() if line.strip()]

    async def uninstall(self, project: ProjectRecord, package: str) -> InstallResult:
        """Remove one package from a project's environment."""
        if not self._is_safe_spec(package):
            return InstallResult(
                ok=False, output="Rejected unsafe package name.", command="(none)"
            )
        python = await venvs.python_for(project)
        argv = [python, "-m", "pip", "uninstall", "-y", package]
        started = time.monotonic()
        code_, output, timed_out = await self._run(
            argv, cwd=project.path, timeout=cfg.INSTALL_TIMEOUT
        )
        return InstallResult(
            ok=code_ == 0 and not timed_out,
            installed=[],
            failed=[] if code_ == 0 else [package],
            output=output,
            duration=time.monotonic() - started,
            command=" ".join(argv),
            exit_code=code_,
            timed_out=timed_out,
        )


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 24 — VIRTUAL ENVIRONMENT MANAGER
# ══════════════════════════════════════════════════════════════════════════════


class VenvManager:
    """
    Creates and tracks per-project Python virtual environments.

    Isolating each project stops one user's ``pip install`` from breaking every
    other project on the box — the single most common support complaint against
    the legacy build, which installed everything into the bot's own interpreter.
    """

    def __init__(self, database: "DatabaseManager") -> None:
        self._db = database
        self._creating: Set[str] = set()
        self._lock = threading.RLock()

    def path_for(self, project: ProjectRecord) -> pathlib.Path:
        """Return the venv directory for *project*."""
        if project.venv_path:
            return pathlib.Path(project.venv_path)
        return project.path / cfg.VENV_DIRNAME

    @staticmethod
    def _bin_dir(venv: pathlib.Path) -> pathlib.Path:
        """Return the platform-appropriate scripts directory of a venv."""
        return venv / ("Scripts" if os.name == "nt" else "bin")

    def python_path(self, venv: pathlib.Path) -> pathlib.Path:
        """Return the interpreter path inside *venv*."""
        return self._bin_dir(venv) / ("python.exe" if os.name == "nt" else "python")

    async def exists(self, project: ProjectRecord) -> bool:
        """Return whether a usable venv exists for *project*."""
        venv = self.path_for(project)
        return await asyncio.to_thread(self.python_path(venv).is_file)

    async def python_for(self, project: ProjectRecord) -> str:
        """
        Resolve the interpreter to use for *project*.

        Falls back to the host interpreter when no venv is present, so a deploy
        never hard-fails purely because venv creation was skipped.
        """
        venv = self.path_for(project)
        candidate = self.python_path(venv)
        if await asyncio.to_thread(candidate.is_file):
            return str(candidate)
        path, _version = await detector.resolve_interpreter(RuntimeKind.PYTHON)
        return path or sys.executable

    async def create(
        self,
        project: ProjectRecord,
        *,
        with_pip: bool = True,
        recreate: bool = False,
    ) -> Tuple[bool, str]:
        """
        Create a virtual environment for *project*.

        Returns ``(ok, message)``.  Concurrent calls for the same project are
        collapsed: the second caller is told to wait rather than corrupting a
        half-built environment.
        """
        pid = project.project_id
        with self._lock:
            if pid in self._creating:
                return False, "A virtual environment is already being created."
            self._creating.add(pid)

        try:
            venv = self.path_for(project)
            if await asyncio.to_thread(self.python_path(venv).is_file):
                if not recreate:
                    await projects.update_fields(pid, venv_path=str(venv))
                    return True, f"Virtual environment already present at {venv.name}."
                await asyncio.to_thread(safe_rmtree, venv)

            host_python, _version = await detector.resolve_interpreter(RuntimeKind.PYTHON)
            interpreter = host_python or sys.executable
            argv = [interpreter, "-m", "venv"]
            if not with_pip:
                argv.append("--without-pip")
            if cfg.VENV_SYSTEM_SITE_PACKAGES:
                argv.append("--system-site-packages")
            argv.append(str(venv))

            try:
                proc = await asyncio.create_subprocess_exec(
                    *argv,
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.STDOUT,
                    stdin=asyncio.subprocess.DEVNULL,
                )
                raw, _ = await asyncio.wait_for(
                    proc.communicate(), timeout=cfg.VENV_CREATE_TIMEOUT
                )
            except asyncio.TimeoutError:
                return False, "Virtual environment creation timed out."
            except (OSError, ValueError) as exc:
                return False, f"Could not launch venv module: {exc}"

            output = raw.decode("utf-8", "replace").strip()
            if proc.returncode != 0:
                log.error("venv creation failed for %s: %s", pid, output[-400:])
                return False, f"venv failed (exit {proc.returncode}): {output[-200:]}"

            await projects.update_fields(pid, venv_path=str(venv))
            quotas.invalidate_storage(project.user_id)
            await audit.record(
                project.user_id,
                AUDIT_ACTIONS["VENV_CREATE"],
                target=pid,
                detail=str(venv),
            )
            log.info("Created venv for project %s at %s", pid, venv)
            return True, f"Virtual environment created at {venv.name}."
        finally:
            with self._lock:
                self._creating.discard(pid)

    async def destroy(self, project: ProjectRecord) -> Tuple[bool, str]:
        """Delete a project's virtual environment."""
        venv = self.path_for(project)
        if not await asyncio.to_thread(venv.is_dir):
            return False, "No virtual environment to remove."
        removed = await asyncio.to_thread(safe_rmtree, venv)
        await projects.update_fields(project.project_id, venv_path="")
        quotas.invalidate_storage(project.user_id)
        return removed, (
            "Virtual environment removed." if removed else "Removal failed; see logs."
        )

    async def size_mb(self, project: ProjectRecord) -> float:
        """Return the on-disk size of a project's venv in megabytes."""
        venv = self.path_for(project)
        if not await asyncio.to_thread(venv.is_dir):
            return 0.0
        total = await asyncio.to_thread(QuotaManager._sum_paths, [str(venv)])
        return total / (1024 * 1024)

    async def info(self, project: ProjectRecord) -> Dict[str, Any]:
        """Return a descriptive summary of a project's environment."""
        venv = self.path_for(project)
        present = await self.exists(project)
        python = await self.python_for(project)
        version = ""
        if present:
            with contextlib.suppress(Exception):
                proc = await asyncio.create_subprocess_exec(
                    python,
                    "--version",
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.STDOUT,
                )
                raw, _ = await asyncio.wait_for(
                    proc.communicate(), timeout=cfg.VERSION_PROBE_TIMEOUT
                )
                version = raw.decode("utf-8", "replace").strip()
        packages = await installer.freeze(project) if present else []
        return {
            "present": present,
            "path": str(venv),
            "python": python,
            "version": version,
            "size_mb": round(await self.size_mb(project), 2),
            "package_count": len(packages),
            "packages": packages[:60],
        }

    async def prune_orphans(self) -> int:
        """
        Delete venvs whose owning project no longer exists.

        Returns megabytes reclaimed (rounded down).
        """
        rows = await self._db.afetchall(
            "SELECT project_id, venv_path FROM projects WHERE venv_path != ''"
        )
        known = {str(row["venv_path"]) for row in rows}
        reclaimed = 0
        if not cfg.PROJECTS_DIR.is_dir():
            return 0
        for user_dir in cfg.PROJECTS_DIR.iterdir():
            if not user_dir.is_dir():
                continue
            for project_dir in user_dir.iterdir():
                candidate = project_dir / cfg.VENV_DIRNAME
                if not candidate.is_dir() or str(candidate) in known:
                    continue
                still_tracked = await self._db.ascalar(
                    "SELECT 1 FROM projects WHERE project_id = ? LIMIT 1",
                    (project_dir.name,),
                )
                if still_tracked:
                    continue
                size = await asyncio.to_thread(
                    QuotaManager._sum_paths, [str(candidate)]
                )
                if await asyncio.to_thread(safe_rmtree, candidate):
                    reclaimed += size
                    log.info("Pruned orphaned venv %s", candidate)
        return reclaimed // (1024 * 1024)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 25 — PATH GUARD & FILESYSTEM SANDBOX
# ══════════════════════════════════════════════════════════════════════════════


class PathViolation(Exception):
    """Raised when a requested path escapes its project sandbox."""


def safe_rmtree(target: pathlib.Path) -> bool:
    """
    Recursively delete *target*, refusing to touch anything outside the sandbox.

    Returns whether the deletion succeeded.  The legacy build called
    ``shutil.rmtree(path)`` on an unvalidated, user-supplied path with no root
    check at all — one crafted project directory value away from deleting the
    bot's own data (bug B15).
    """
    try:
        resolved = pathlib.Path(target).resolve()
    except OSError as exc:
        log.error("safe_rmtree: cannot resolve %s: %s", target, exc)
        return False

    if resolved in cfg.PROTECTED_PATHS or str(resolved) in {"/", os.sep}:
        log.critical("safe_rmtree REFUSED protected path: %s", resolved)
        return False

    allowed_roots = (cfg.PROJECTS_DIR.resolve(), cfg.TEMP_DIR.resolve(),
                     cfg.BACKUP_DIR.resolve())
    if not any(resolved.is_relative_to(root) for root in allowed_roots):
        log.critical("safe_rmtree REFUSED out-of-sandbox path: %s", resolved)
        return False

    errors: List[str] = []

    def _onerror(_func: Any, path: str, exc_info: Any) -> None:
        errors.append(f"{path}: {exc_info[1]}")

    if resolved.is_dir():
        shutil.rmtree(resolved, onerror=_onerror)
    elif resolved.exists():
        with contextlib.suppress(OSError):
            resolved.unlink()
    if errors:
        log.warning("safe_rmtree partial failure on %s: %s", resolved, errors[:3])
    return not resolved.exists()


class PathGuard:
    """
    Validates every user-supplied path before it reaches the filesystem.

    Three rules are enforced: the resolved path must stay inside its project
    root, no component may be a symlink pointing outside that root, and the
    basename must not match a protected pattern.  Callers never build paths by
    concatenation; they always go through :meth:`resolve`.
    """

    _BAD_COMPONENTS: FrozenSet[str] = frozenset({"..", "~"})
    _WINDOWS_RESERVED: FrozenSet[str] = frozenset(
        {"con", "prn", "aux", "nul", *(f"com{i}" for i in range(1, 10)),
         *(f"lpt{i}" for i in range(1, 10))}
    )

    def resolve(
        self,
        root: pathlib.Path,
        relative: str,
        *,
        must_exist: bool = False,
        allow_dir: bool = True,
    ) -> pathlib.Path:
        """
        Resolve *relative* against *root* and return the absolute path.

        Raises :class:`PathViolation` when the path escapes the sandbox, and
        :class:`FileNotFoundError` when *must_exist* is set and it does not.
        """
        base = pathlib.Path(root).resolve()
        raw = str(relative or "").strip().replace("\\", "/")
        if raw.startswith("/"):
            raw = raw.lstrip("/")
        if not raw or raw == ".":
            return base

        parts: List[str] = []
        for part in raw.split("/"):
            if not part or part == ".":
                continue
            if part in self._BAD_COMPONENTS:
                raise PathViolation(f"Path component not allowed: {part!r}")
            if part.startswith("~"):
                raise PathViolation("Home-directory expansion is not allowed.")
            if "\x00" in part:
                raise PathViolation("Null byte in path.")
            parts.append(part)

        if len(parts) > cfg.PATH_MAX_DEPTH:
            raise PathViolation(f"Path is nested deeper than {cfg.PATH_MAX_DEPTH} levels.")

        candidate = base.joinpath(*parts)
        try:
            resolved = candidate.resolve()
        except OSError as exc:
            raise PathViolation(f"Cannot resolve path: {exc}") from exc

        if not resolved.is_relative_to(base):
            raise PathViolation("Path escapes the project directory.")

        # Reject symlinks whose target leaves the sandbox.
        probe = base
        for part in parts:
            probe = probe / part
            if probe.is_symlink():
                try:
                    link_target = probe.resolve()
                except OSError as exc:
                    raise PathViolation(f"Broken symlink: {part}") from exc
                if not link_target.is_relative_to(base):
                    raise PathViolation(f"Symlink leaves the sandbox: {part}")

        if must_exist and not resolved.exists():
            raise FileNotFoundError(f"Not found: {'/'.join(parts)}")
        if not allow_dir and resolved.is_dir():
            raise PathViolation("A directory was given where a file is required.")
        return resolved

    def relative(self, root: pathlib.Path, absolute: pathlib.Path) -> str:
        """Return the sandbox-relative, forward-slashed form of *absolute*."""
        base = pathlib.Path(root).resolve()
        try:
            return str(pathlib.Path(absolute).resolve().relative_to(base)).replace(
                os.sep, "/"
            )
        except ValueError:
            return pathlib.Path(absolute).name

    def validate_filename(self, name: str) -> Tuple[bool, str]:
        """
        Validate a single filename component.

        Returns ``(ok, message)``.  Used for uploads, renames and new files.
        """
        candidate = (name or "").strip()
        if not candidate:
            return False, "Filename cannot be empty."
        if len(candidate) > cfg.MAX_FILENAME_LENGTH:
            return False, f"Filename exceeds {cfg.MAX_FILENAME_LENGTH} characters."
        if "/" in candidate or "\\" in candidate:
            return False, "Filename cannot contain path separators."
        if candidate in {".", ".."}:
            return False, "Reserved filename."
        if "\x00" in candidate:
            return False, "Filename contains a null byte."
        if candidate.split(".")[0].lower() in self._WINDOWS_RESERVED:
            return False, f"{candidate} is a reserved device name."
        if any(ch in candidate for ch in '<>:"|?*'):
            return False, "Filename contains an illegal character."
        suffix = pathlib.Path(candidate).suffix.lower()
        if suffix in cfg.BLOCKED_EXTENSIONS:
            return False, f"Files of type {suffix} are not accepted."
        if candidate.lower() in cfg.PROTECTED_FILENAMES:
            return False, f"{candidate} is protected and cannot be modified."
        return True, "OK"

    def sanitise_filename(self, name: str) -> str:
        """Coerce an arbitrary string into a safe filename."""
        base = pathlib.Path(str(name or "")).name
        cleaned = re.sub(r'[<>:"|?*\x00-\x1f\\/]', "_", base).strip(" .")
        if not cleaned:
            cleaned = f"file_{short_id(6)}"
        if cleaned.split(".")[0].lower() in self._WINDOWS_RESERVED:
            cleaned = f"_{cleaned}"
        return cleaned[: cfg.MAX_FILENAME_LENGTH]

    def is_editable(self, path: pathlib.Path) -> bool:
        """Return whether a file is small enough and textual enough to edit."""
        try:
            if not path.is_file():
                return False
            if path.stat().st_size > cfg.MAX_EDIT_SIZE_BYTES:
                return False
        except OSError:
            return False
        return not self.is_binary(path)

    @staticmethod
    def is_binary(path: pathlib.Path, sample: int = 4096) -> bool:
        """Heuristically decide whether *path* holds binary content."""
        try:
            with path.open("rb") as handle:
                chunk = handle.read(sample)
        except OSError:
            return True
        if not chunk:
            return False
        if b"\x00" in chunk:
            return True
        printable = sum(
            1 for byte in chunk if 32 <= byte <= 126 or byte in (9, 10, 13)
        )
        return (printable / len(chunk)) < 0.75


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 26 — ARCHIVE EXTRACTION (ZIP / TAR)
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class ExtractionReport:
    """Result of extracting one archive."""

    ok: bool = False
    extracted: int = 0
    skipped: List[str] = dataclasses.field(default_factory=list)
    total_bytes: int = 0
    root_stripped: str = ""
    message: str = ""

    def render(self) -> str:
        """Render an HTML extraction summary."""
        icon = "✅" if self.ok else "❌"
        lines = [
            f"{icon} <b>{esc(self.message)}</b>",
            UI.kv("Files extracted", str(self.extracted)),
            UI.kv("Unpacked size", UI.fmt_bytes(self.total_bytes)),
        ]
        if self.root_stripped:
            lines.append(UI.kv("Stripped wrapper", code(self.root_stripped)))
        if self.skipped:
            lines.append(UI.kv("Skipped entries", str(len(self.skipped))))
            for item in self.skipped[:6]:
                lines.append(f"  • {UI.muted(esc(UI.truncate(item, 60)))}")
        return "\n".join(lines)


class ArchiveExtractor:
    """
    Safely unpacks user-uploaded archives.

    Every member is validated before extraction against path traversal
    (``../``), absolute paths, symlinks, device files, per-file size, total
    unpacked size and member count.  The legacy build called
    ``ZipFile.extractall()`` directly, which is the textbook Zip-Slip
    vulnerability: a member named ``../../main.py`` would overwrite the bot
    itself (bug B5).
    """

    ZIP_SUFFIXES: FrozenSet[str] = frozenset({".zip"})
    TAR_SUFFIXES: FrozenSet[str] = frozenset(
        {".tar", ".tar.gz", ".tgz", ".tar.bz2", ".tbz2", ".tar.xz", ".txz"}
    )

    @classmethod
    def is_archive(cls, filename: str) -> bool:
        """Return whether *filename* looks like a supported archive."""
        lowered = filename.lower()
        return lowered.endswith(tuple(cls.ZIP_SUFFIXES | cls.TAR_SUFFIXES))

    async def extract(
        self, archive: pathlib.Path, destination: pathlib.Path
    ) -> ExtractionReport:
        """Extract *archive* into *destination*, dispatching on its format."""
        archive = pathlib.Path(archive)
        destination = pathlib.Path(destination)
        if not archive.is_file():
            return ExtractionReport(message="Archive file not found.")
        destination.mkdir(parents=True, exist_ok=True)

        lowered = archive.name.lower()
        if lowered.endswith(tuple(self.ZIP_SUFFIXES)):
            report = await asyncio.to_thread(self._extract_zip, archive, destination)
        elif lowered.endswith(tuple(self.TAR_SUFFIXES)):
            report = await asyncio.to_thread(self._extract_tar, archive, destination)
        else:
            return ExtractionReport(message="Unsupported archive format.")

        if report.ok:
            stripped = await asyncio.to_thread(self._strip_single_root, destination)
            report.root_stripped = stripped
            entry_finder.invalidate(destination)
        return report

    # ------------------------------------------------------------ validation
    @staticmethod
    def _safe_member_path(
        name: str, destination: pathlib.Path
    ) -> Optional[pathlib.Path]:
        """
        Resolve an archive member name to a safe absolute path.

        Returns ``None`` when the member must be rejected.
        """
        cleaned = name.replace("\\", "/").strip()
        if not cleaned or cleaned.endswith("/"):
            return None
        if cleaned.startswith("/") or ntpath.isabs(cleaned) or ":" in cleaned[:3]:
            return None
        parts = [p for p in cleaned.split("/") if p not in ("", ".")]
        if any(p == ".." for p in parts):
            return None
        if not parts or len(parts) > cfg.PATH_MAX_DEPTH:
            return None
        if any(p in cfg.STORAGE_SKIP_DIRS for p in parts[:-1]):
            return None
        if pathlib.Path(parts[-1]).suffix.lower() in cfg.BLOCKED_EXTENSIONS:
            return None

        base = destination.resolve()
        candidate = base.joinpath(*parts)
        try:
            resolved = candidate.resolve()
        except OSError:
            return None
        if not resolved.is_relative_to(base):
            return None
        return candidate

    def _extract_zip(
        self, archive: pathlib.Path, destination: pathlib.Path
    ) -> ExtractionReport:
        """Blocking ZIP extraction with full member validation."""
        report = ExtractionReport()
        try:
            with zipfile.ZipFile(archive) as bundle:
                infos = bundle.infolist()
                if len(infos) > cfg.ARCHIVE_MAX_MEMBERS:
                    report.message = (
                        f"Archive has {len(infos)} entries; the limit is "
                        f"{cfg.ARCHIVE_MAX_MEMBERS}."
                    )
                    return report
                declared = sum(info.file_size for info in infos)
                if declared > cfg.ARCHIVE_MAX_UNPACKED_BYTES:
                    report.message = (
                        f"Unpacked size would be {UI.fmt_bytes(declared)}; the limit "
                        f"is {UI.fmt_bytes(cfg.ARCHIVE_MAX_UNPACKED_BYTES)}."
                    )
                    return report

                written = 0
                for info in infos:
                    if info.is_dir():
                        continue
                    if info.file_size > cfg.ARCHIVE_MAX_MEMBER_BYTES:
                        report.skipped.append(f"{info.filename} (too large)")
                        continue
                    # Reject symlinks encoded in the external attributes.
                    mode = info.external_attr >> 16
                    if mode and stat.S_ISLNK(mode):
                        report.skipped.append(f"{info.filename} (symlink)")
                        continue
                    target = self._safe_member_path(info.filename, destination)
                    if target is None:
                        report.skipped.append(f"{info.filename} (unsafe path)")
                        log.warning("Blocked unsafe zip member: %s", info.filename)
                        continue
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with bundle.open(info) as source, target.open("wb") as sink:
                        copied = self._stream_copy(
                            source, sink, cfg.ARCHIVE_MAX_MEMBER_BYTES
                        )
                    if copied < 0:
                        target.unlink(missing_ok=True)
                        report.skipped.append(f"{info.filename} (size mismatch)")
                        continue
                    written += copied
                    report.extracted += 1
                    if written > cfg.ARCHIVE_MAX_UNPACKED_BYTES:
                        report.message = "Aborted: unpacked size limit exceeded."
                        report.total_bytes = written
                        return report
                report.total_bytes = written
        except zipfile.BadZipFile:
            report.message = "The archive is corrupt or not a valid ZIP file."
            return report
        except OSError as exc:
            report.message = f"Extraction failed: {exc}"
            return report

        report.ok = report.extracted > 0
        report.message = (
            f"Extracted {report.extracted} file(s)."
            if report.ok
            else "No usable files found in the archive."
        )
        return report

    def _extract_tar(
        self, archive: pathlib.Path, destination: pathlib.Path
    ) -> ExtractionReport:
        """Blocking TAR extraction with full member validation."""
        report = ExtractionReport()
        try:
            with tarfile.open(archive, "r:*") as bundle:
                members = bundle.getmembers()
                if len(members) > cfg.ARCHIVE_MAX_MEMBERS:
                    report.message = (
                        f"Archive has {len(members)} entries; the limit is "
                        f"{cfg.ARCHIVE_MAX_MEMBERS}."
                    )
                    return report
                written = 0
                for member in members:
                    if member.isdir():
                        continue
                    if not member.isfile():
                        report.skipped.append(f"{member.name} (not a regular file)")
                        continue
                    if member.size > cfg.ARCHIVE_MAX_MEMBER_BYTES:
                        report.skipped.append(f"{member.name} (too large)")
                        continue
                    target = self._safe_member_path(member.name, destination)
                    if target is None:
                        report.skipped.append(f"{member.name} (unsafe path)")
                        log.warning("Blocked unsafe tar member: %s", member.name)
                        continue
                    source = bundle.extractfile(member)
                    if source is None:
                        report.skipped.append(f"{member.name} (unreadable)")
                        continue
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with source, target.open("wb") as sink:
                        copied = self._stream_copy(
                            source, sink, cfg.ARCHIVE_MAX_MEMBER_BYTES
                        )
                    if copied < 0:
                        target.unlink(missing_ok=True)
                        report.skipped.append(f"{member.name} (size mismatch)")
                        continue
                    written += copied
                    report.extracted += 1
                    if written > cfg.ARCHIVE_MAX_UNPACKED_BYTES:
                        report.message = "Aborted: unpacked size limit exceeded."
                        report.total_bytes = written
                        return report
                report.total_bytes = written
        except tarfile.TarError as exc:
            report.message = f"The archive is corrupt: {exc}"
            return report
        except OSError as exc:
            report.message = f"Extraction failed: {exc}"
            return report

        report.ok = report.extracted > 0
        report.message = (
            f"Extracted {report.extracted} file(s)."
            if report.ok
            else "No usable files found in the archive."
        )
        return report

    @staticmethod
    def _stream_copy(source: IO[bytes], sink: IO[bytes], limit: int) -> int:
        """
        Copy at most *limit* bytes, returning the count or ``-1`` on overflow.

        Streaming rather than ``read()`` is what makes a decompression bomb
        harmless: the limit is enforced on written bytes, not declared size.
        """
        written = 0
        while True:
            chunk = source.read(cfg.ARCHIVE_CHUNK_BYTES)
            if not chunk:
                return written
            written += len(chunk)
            if written > limit:
                return -1
            sink.write(chunk)

    @staticmethod
    def _strip_single_root(destination: pathlib.Path) -> str:
        """
        Flatten a single wrapper directory, as produced by GitHub ZIPs.

        Returns the name of the directory that was removed, or ``""``.
        """
        try:
            entries = [e for e in destination.iterdir() if e.name != "__MACOSX"]
        except OSError:
            return ""
        if len(entries) != 1 or not entries[0].is_dir():
            return ""
        wrapper = entries[0]
        try:
            for child in list(wrapper.iterdir()):
                shutil.move(str(child), str(destination / child.name))
            wrapper.rmdir()
        except (OSError, shutil.Error) as exc:
            log.debug("Could not flatten wrapper %s: %s", wrapper.name, exc)
            return ""
        return wrapper.name

    async def create_zip(
        self,
        source: pathlib.Path,
        target: pathlib.Path,
        *,
        exclude: Optional[Set[str]] = None,
    ) -> Tuple[bool, int, str]:
        """
        Zip *source* into *target*.

        Returns ``(ok, byte_size, message)``.  Used for both downloads and
        backups, so exclusions default to the standard skip set.
        """
        skip = set(exclude or cfg.STORAGE_SKIP_DIRS)
        return await asyncio.to_thread(self._zip_tree, source, target, skip)

    @staticmethod
    def _zip_tree(
        source: pathlib.Path, target: pathlib.Path, skip: Set[str]
    ) -> Tuple[bool, int, str]:
        """Blocking helper that writes a deflate-compressed archive."""
        source = pathlib.Path(source)
        target = pathlib.Path(target)
        if not source.is_dir():
            return False, 0, "Source directory does not exist."
        target.parent.mkdir(parents=True, exist_ok=True)
        count = 0
        try:
            with zipfile.ZipFile(
                target, "w", zipfile.ZIP_DEFLATED, compresslevel=6
            ) as bundle:
                for dirpath, dirnames, filenames in os.walk(
                    source, onerror=lambda _e: None
                ):
                    dirnames[:] = [d for d in dirnames if d not in skip]
                    for name in filenames:
                        full = pathlib.Path(dirpath) / name
                        if full.is_symlink():
                            continue
                        try:
                            arcname = full.relative_to(source)
                            bundle.write(full, arcname)
                            count += 1
                        except (OSError, ValueError):
                            continue
                        if count > cfg.ARCHIVE_MAX_MEMBERS:
                            break
        except OSError as exc:
            return False, 0, f"Could not write archive: {exc}"
        try:
            size = target.stat().st_size
        except OSError:
            size = 0
        return count > 0, size, f"Archived {count} file(s)."


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 27 — FILE SERVICE
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class FileEntry:
    """One row in a directory listing."""

    name: str
    relative: str
    is_dir: bool
    size: int = 0
    modified: float = 0.0
    is_symlink: bool = False
    is_binary: bool = False

    @property
    def icon(self) -> str:
        """Icon for this entry."""
        return "📁" if self.is_dir else file_icon(self.name)

    @property
    def sort_key(self) -> Tuple[int, str]:
        """Directories first, then case-insensitive name."""
        return (0 if self.is_dir else 1, self.name.lower())

    def render(self, *, compact: bool = False) -> str:
        """Render this entry as a single HTML line."""
        if compact:
            return f"{self.icon} {esc(self.name)}"
        if self.is_dir:
            return f"{self.icon} <b>{esc(self.name)}</b>/"
        meta = UI.fmt_bytes(self.size)
        if self.is_symlink:
            meta += " · link"
        return f"{self.icon} {esc(self.name)} {UI.muted(f'({meta})')}"


class FileService:
    """
    All project file manipulation flows through this class.

    Every public method takes a :class:`ProjectRecord` plus a *relative* path,
    resolves it through :class:`PathGuard`, performs the blocking I/O in a
    worker thread and records the operation in ``file_operations``.  Nothing
    else in the bot touches project files directly.
    """

    def __init__(self, database: "DatabaseManager") -> None:
        self._db = database

    # ---------------------------------------------------------------- listing
    async def listdir(
        self,
        project: ProjectRecord,
        relative: str = "",
        *,
        show_hidden: bool = False,
    ) -> Tuple[List[FileEntry], str]:
        """
        List a directory inside a project.

        Returns ``(entries, error_message)``; on success the message is empty.
        """
        try:
            target = path_guard.resolve(project.path, relative, must_exist=True)
        except (PathViolation, FileNotFoundError) as exc:
            return [], str(exc)
        if not target.is_dir():
            return [], "That path is a file, not a directory."

        entries = await asyncio.to_thread(
            self._scan_dir, project.path, target, show_hidden
        )
        entries.sort(key=lambda e: e.sort_key)
        return entries, ""

    @staticmethod
    def _scan_dir(
        root: pathlib.Path, target: pathlib.Path, show_hidden: bool
    ) -> List[FileEntry]:
        """Blocking helper that stats each child of *target*."""
        out: List[FileEntry] = []
        try:
            children = list(target.iterdir())
        except OSError as exc:
            log.warning("Cannot list %s: %s", target, exc)
            return out
        for child in children[: cfg.FILE_LIST_HARD_LIMIT]:
            if not show_hidden and child.name.startswith("."):
                continue
            try:
                stats = child.stat()
                is_dir = child.is_dir()
            except OSError:
                continue
            out.append(
                FileEntry(
                    name=child.name,
                    relative=path_guard.relative(root, child),
                    is_dir=is_dir,
                    size=0 if is_dir else stats.st_size,
                    modified=stats.st_mtime,
                    is_symlink=child.is_symlink(),
                )
            )
        return out

    async def tree(
        self, project: ProjectRecord, *, max_depth: int = 3, max_entries: int = 200
    ) -> str:
        """Render an ASCII tree of the project, truncated for chat delivery."""
        return await asyncio.to_thread(
            self._build_tree, project.path, max_depth, max_entries
        )

    @staticmethod
    def _build_tree(root: pathlib.Path, max_depth: int, max_entries: int) -> str:
        """Blocking helper producing the tree text."""
        lines: List[str] = [f"{root.name}/"]
        emitted = 0

        def walk(directory: pathlib.Path, prefix: str, depth: int) -> None:
            nonlocal emitted
            if depth > max_depth or emitted >= max_entries:
                return
            try:
                children = sorted(
                    (c for c in directory.iterdir() if c.name not in cfg.STORAGE_SKIP_DIRS),
                    key=lambda c: (not c.is_dir(), c.name.lower()),
                )
            except OSError:
                return
            for index, child in enumerate(children):
                if emitted >= max_entries:
                    lines.append(f"{prefix}└── … truncated")
                    return
                last = index == len(children) - 1
                connector = "└── " if last else "├── "
                if child.is_dir():
                    lines.append(f"{prefix}{connector}{child.name}/")
                    emitted += 1
                    walk(child, prefix + ("    " if last else "│   "), depth + 1)
                else:
                    try:
                        size = UI.fmt_bytes(child.stat().st_size)
                    except OSError:
                        size = "?"
                    lines.append(f"{prefix}{connector}{child.name} ({size})")
                    emitted += 1

        walk(root, "", 1)
        return "\n".join(lines)

    # ------------------------------------------------------------------ read
    async def read_text(
        self, project: ProjectRecord, relative: str, *, max_bytes: int = 0
    ) -> Tuple[str, str]:
        """
        Read a text file.

        Returns ``(content, error_message)``.  Binary and oversized files are
        refused with an explanatory message rather than a traceback.
        """
        limit = max_bytes or cfg.MAX_EDIT_SIZE_BYTES
        try:
            target = path_guard.resolve(
                project.path, relative, must_exist=True, allow_dir=False
            )
        except (PathViolation, FileNotFoundError) as exc:
            return "", str(exc)
        try:
            size = await asyncio.to_thread(lambda: target.stat().st_size)
        except OSError as exc:
            return "", f"Cannot stat file: {exc}"
        if size > limit:
            return "", (
                f"File is {UI.fmt_bytes(size)}; the viewer limit is "
                f"{UI.fmt_bytes(limit)}. Download it instead."
            )
        if await asyncio.to_thread(path_guard.is_binary, target):
            return "", "That looks like a binary file. Download it instead."
        try:
            content = await asyncio.to_thread(
                target.read_text, "utf-8", "replace"
            )
        except OSError as exc:
            return "", f"Read failed: {exc}"
        await self._record(project, "read", relative, size)
        return content, ""

    async def read_bytes(
        self, project: ProjectRecord, relative: str
    ) -> Tuple[Optional[bytes], str]:
        """Read a file as raw bytes, subject to the download size limit."""
        try:
            target = path_guard.resolve(
                project.path, relative, must_exist=True, allow_dir=False
            )
        except (PathViolation, FileNotFoundError) as exc:
            return None, str(exc)
        try:
            size = await asyncio.to_thread(lambda: target.stat().st_size)
            if size > cfg.MAX_DOWNLOAD_BYTES:
                return None, (
                    f"File is {UI.fmt_bytes(size)}; Telegram uploads are capped at "
                    f"{UI.fmt_bytes(cfg.MAX_DOWNLOAD_BYTES)}."
                )
            data = await asyncio.to_thread(target.read_bytes)
        except OSError as exc:
            return None, f"Read failed: {exc}"
        await self._record(project, "download", relative, size)
        return data, ""

    async def stat(self, project: ProjectRecord, relative: str) -> Dict[str, Any]:
        """Return a descriptive stat dictionary for one path."""
        try:
            target = path_guard.resolve(project.path, relative, must_exist=True)
        except (PathViolation, FileNotFoundError) as exc:
            return {"error": str(exc)}
        try:
            stats = await asyncio.to_thread(target.stat)
        except OSError as exc:
            return {"error": str(exc)}
        is_dir = await asyncio.to_thread(target.is_dir)
        digest = ""
        if not is_dir and stats.st_size <= cfg.HASH_MAX_BYTES:
            digest = await asyncio.to_thread(sha256_file, target)
        return {
            "name": target.name,
            "relative": path_guard.relative(project.path, target),
            "is_dir": is_dir,
            "size": stats.st_size,
            "size_human": UI.fmt_bytes(stats.st_size),
            "modified": datetime.datetime.fromtimestamp(
                stats.st_mtime, datetime.timezone.utc
            ).isoformat(),
            "mode": stat.filemode(stats.st_mode),
            "is_symlink": await asyncio.to_thread(target.is_symlink),
            "is_binary": (not is_dir)
            and await asyncio.to_thread(path_guard.is_binary, target),
            "sha256": digest,
            "editable": (not is_dir)
            and await asyncio.to_thread(path_guard.is_editable, target),
        }

    # ----------------------------------------------------------------- write
    async def write_text(
        self,
        project: ProjectRecord,
        relative: str,
        content: str,
        *,
        create_dirs: bool = True,
        backup: bool = True,
    ) -> Tuple[bool, str]:
        """
        Write text to a file, atomically and with an optional backup.

        The write goes to a sibling temporary file which is then renamed, so a
        crash mid-write can never leave a truncated source file behind — the
        legacy build wrote in place and did exactly that.
        """
        try:
            target = path_guard.resolve(project.path, relative, allow_dir=False)
        except PathViolation as exc:
            return False, str(exc)
        ok, message = path_guard.validate_filename(target.name)
        if not ok:
            return False, message

        payload = content.encode("utf-8")
        if len(payload) > cfg.MAX_EDIT_SIZE_BYTES:
            return False, (
                f"Content is {UI.fmt_bytes(len(payload))}; the editor limit is "
                f"{UI.fmt_bytes(cfg.MAX_EDIT_SIZE_BYTES)}."
            )
        try:
            await quotas.check_upload(project.user_id, len(payload))
        except QuotaDenied as exc:
            return False, exc.message

        if create_dirs:
            await asyncio.to_thread(
                lambda: target.parent.mkdir(parents=True, exist_ok=True)
            )
        if backup and await asyncio.to_thread(target.is_file):
            await self._snapshot(project, target)

        try:
            await asyncio.to_thread(self._atomic_write, target, payload)
        except OSError as exc:
            return False, f"Write failed: {exc}"

        quotas.invalidate_storage(project.user_id)
        entry_finder.invalidate(project.path)
        await self._record(project, "write", relative, len(payload))
        return True, f"Saved {UI.fmt_bytes(len(payload))} to {target.name}."

    @staticmethod
    def _atomic_write(target: pathlib.Path, payload: bytes) -> None:
        """Blocking helper: write via a temp file then atomically rename."""
        handle, temp_name = tempfile.mkstemp(
            dir=str(target.parent), prefix=".ruhi-", suffix=".tmp"
        )
        temp_path = pathlib.Path(temp_name)
        try:
            with os.fdopen(handle, "wb") as sink:
                sink.write(payload)
                sink.flush()
                os.fsync(sink.fileno())
            os.replace(temp_path, target)
        except BaseException:
            temp_path.unlink(missing_ok=True)
            raise

    async def write_bytes(
        self, project: ProjectRecord, relative: str, payload: bytes
    ) -> Tuple[bool, str]:
        """Write raw bytes to a file (the upload path)."""
        try:
            target = path_guard.resolve(project.path, relative, allow_dir=False)
        except PathViolation as exc:
            return False, str(exc)
        ok, message = path_guard.validate_filename(target.name)
        if not ok:
            return False, message
        try:
            await quotas.check_upload(project.user_id, len(payload))
        except QuotaDenied as exc:
            return False, exc.message
        try:
            await asyncio.to_thread(
                lambda: target.parent.mkdir(parents=True, exist_ok=True)
            )
            await asyncio.to_thread(self._atomic_write, target, payload)
        except OSError as exc:
            return False, f"Write failed: {exc}"
        quotas.invalidate_storage(project.user_id)
        entry_finder.invalidate(project.path)
        await self._record(project, "upload", relative, len(payload))
        return True, f"Uploaded {target.name} ({UI.fmt_bytes(len(payload))})."

    async def append_text(
        self, project: ProjectRecord, relative: str, content: str
    ) -> Tuple[bool, str]:
        """Append text to an existing file, creating it when absent."""
        existing, error = await self.read_text(project, relative)
        if error and "Not found" not in error:
            return False, error
        return await self.write_text(
            project, relative, (existing or "") + content, backup=False
        )

    async def mkdir(
        self, project: ProjectRecord, relative: str
    ) -> Tuple[bool, str]:
        """Create a directory inside the project."""
        try:
            target = path_guard.resolve(project.path, relative)
        except PathViolation as exc:
            return False, str(exc)
        if await asyncio.to_thread(target.exists):
            return False, "That path already exists."
        try:
            await asyncio.to_thread(lambda: target.mkdir(parents=True, exist_ok=True))
        except OSError as exc:
            return False, f"Could not create directory: {exc}"
        await self._record(project, "mkdir", relative, 0)
        return True, f"Created {target.name}/."

    async def delete(
        self, project: ProjectRecord, relative: str
    ) -> Tuple[bool, str]:
        """Delete a file or directory inside the project sandbox."""
        try:
            target = path_guard.resolve(project.path, relative, must_exist=True)
        except (PathViolation, FileNotFoundError) as exc:
            return False, str(exc)
        if target == project.path.resolve():
            return False, "Use project deletion to remove the whole project."
        if target.name.lower() in cfg.PROTECTED_FILENAMES:
            return False, f"{target.name} is protected."

        is_dir = await asyncio.to_thread(target.is_dir)
        size = 0
        with contextlib.suppress(OSError):
            size = (
                await asyncio.to_thread(QuotaManager._sum_paths, [str(target)])
                if is_dir
                else await asyncio.to_thread(lambda: target.stat().st_size)
            )
        if is_dir:
            removed = await asyncio.to_thread(safe_rmtree, target)
        else:
            try:
                await asyncio.to_thread(target.unlink)
                removed = True
            except OSError as exc:
                return False, f"Delete failed: {exc}"
        if not removed:
            return False, "Delete failed; the path may be protected."

        quotas.invalidate_storage(project.user_id)
        entry_finder.invalidate(project.path)
        await self._record(project, "delete", relative, size)
        return True, f"Deleted {target.name} ({UI.fmt_bytes(size)} reclaimed)."

    async def rename(
        self, project: ProjectRecord, relative: str, new_name: str
    ) -> Tuple[bool, str]:
        """Rename a file or directory in place."""
        ok, message = path_guard.validate_filename(new_name)
        if not ok:
            return False, message
        try:
            source = path_guard.resolve(project.path, relative, must_exist=True)
        except (PathViolation, FileNotFoundError) as exc:
            return False, str(exc)
        destination = source.parent / new_name
        try:
            path_guard.resolve(
                project.path, path_guard.relative(project.path, destination)
            )
        except PathViolation as exc:
            return False, str(exc)
        if await asyncio.to_thread(destination.exists):
            return False, f"{new_name} already exists."
        try:
            await asyncio.to_thread(source.rename, destination)
        except OSError as exc:
            return False, f"Rename failed: {exc}"
        entry_finder.invalidate(project.path)
        await self._record(project, "rename", f"{relative} -> {new_name}", 0)
        return True, f"Renamed to {new_name}."

    async def move(
        self, project: ProjectRecord, relative: str, destination_dir: str
    ) -> Tuple[bool, str]:
        """Move a file into another directory within the same project."""
        try:
            source = path_guard.resolve(project.path, relative, must_exist=True)
            folder = path_guard.resolve(project.path, destination_dir, must_exist=True)
        except (PathViolation, FileNotFoundError) as exc:
            return False, str(exc)
        if not await asyncio.to_thread(folder.is_dir):
            return False, "The destination is not a directory."
        target = folder / source.name
        if await asyncio.to_thread(target.exists):
            return False, f"{source.name} already exists in the destination."
        try:
            await asyncio.to_thread(shutil.move, str(source), str(target))
        except (OSError, shutil.Error) as exc:
            return False, f"Move failed: {exc}"
        entry_finder.invalidate(project.path)
        await self._record(project, "move", f"{relative} -> {destination_dir}", 0)
        return True, f"Moved {source.name}."

    async def copy(
        self, project: ProjectRecord, relative: str, new_name: str = ""
    ) -> Tuple[bool, str]:
        """Duplicate a file inside its own directory."""
        try:
            source = path_guard.resolve(
                project.path, relative, must_exist=True, allow_dir=False
            )
        except (PathViolation, FileNotFoundError) as exc:
            return False, str(exc)
        stem = pathlib.Path(source.name).stem
        suffix = pathlib.Path(source.name).suffix
        candidate = new_name or f"{stem}_copy{suffix}"
        ok, message = path_guard.validate_filename(candidate)
        if not ok:
            return False, message
        target = source.parent / candidate
        counter = 2
        while await asyncio.to_thread(target.exists):
            target = source.parent / f"{stem}_copy{counter}{suffix}"
            counter += 1
            if counter > 50:
                return False, "Too many copies of that file already exist."
        try:
            size = await asyncio.to_thread(lambda: source.stat().st_size)
            await quotas.check_upload(project.user_id, size)
            await asyncio.to_thread(shutil.copy2, str(source), str(target))
        except QuotaDenied as exc:
            return False, exc.message
        except (OSError, shutil.Error) as exc:
            return False, f"Copy failed: {exc}"
        quotas.invalidate_storage(project.user_id)
        await self._record(project, "copy", f"{relative} -> {target.name}", size)
        return True, f"Copied to {target.name}."

    async def search(
        self,
        project: ProjectRecord,
        needle: str,
        *,
        content: bool = False,
        limit: int = 40,
    ) -> List[Tuple[str, str]]:
        """
        Search the project by filename, or by content when *content* is set.

        Returns ``(relative_path, context)`` pairs; *context* is the matching
        line for content searches and an empty string for name searches.
        """
        term = needle.strip()
        if not term:
            return []
        return await asyncio.to_thread(
            self._search_tree, project.path, term, content, limit
        )

    @staticmethod
    def _search_tree(
        root: pathlib.Path, term: str, content: bool, limit: int
    ) -> List[Tuple[str, str]]:
        """Blocking search helper."""
        results: List[Tuple[str, str]] = []
        lowered = term.lower()
        scanned = 0
        for dirpath, dirnames, filenames in os.walk(root, onerror=lambda _e: None):
            dirnames[:] = [d for d in dirnames if d not in cfg.STORAGE_SKIP_DIRS]
            for name in filenames:
                if len(results) >= limit:
                    return results
                full = pathlib.Path(dirpath) / name
                rel = str(full.relative_to(root)).replace(os.sep, "/")
                if not content:
                    if lowered in name.lower():
                        results.append((rel, ""))
                    continue
                scanned += 1
                if scanned > cfg.SEARCH_MAX_FILES:
                    return results
                try:
                    if full.stat().st_size > cfg.SEARCH_MAX_FILE_BYTES:
                        continue
                    if path_guard.is_binary(full):
                        continue
                    with full.open("r", encoding="utf-8", errors="replace") as handle:
                        for number, line in enumerate(handle, start=1):
                            if lowered in line.lower():
                                results.append(
                                    (rel, f"{number}: {line.strip()[:120]}")
                                )
                                break
                except OSError:
                    continue
        return results

    # ------------------------------------------------------------- internals
    async def _snapshot(self, project: ProjectRecord, target: pathlib.Path) -> None:
        """Keep a rolling pre-edit copy of a file under the project's history."""
        history = project.path / cfg.EDIT_HISTORY_DIRNAME
        try:
            await asyncio.to_thread(lambda: history.mkdir(parents=True, exist_ok=True))
            stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d-%H%M%S")
            copy_to = history / f"{target.name}.{stamp}.bak"
            await asyncio.to_thread(shutil.copy2, str(target), str(copy_to))
            await asyncio.to_thread(
                purge_old_files, history, cfg.EDIT_HISTORY_KEEP_DAYS
            )
        except (OSError, shutil.Error) as exc:
            log.debug("Snapshot of %s skipped: %s", target.name, exc)

    async def _record(
        self, project: ProjectRecord, operation: str, relative: str, size: int
    ) -> None:
        """Persist a file operation for the audit and analytics surfaces."""
        with contextlib.suppress(Exception):
            await self._db.aexecute(
                """
                INSERT INTO file_operations (
                    project_id, user_id, operation, file_path, file_size, created_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    project.project_id,
                    project.user_id,
                    operation,
                    str(relative)[:500],
                    int(size),
                    utc_now_iso(),
                ),
            )

    async def operation_history(
        self, project_id: str, limit: int = 25
    ) -> List[Dict[str, Any]]:
        """Return the most recent file operations for a project."""
        rows = await self._db.afetchall(
            "SELECT * FROM file_operations WHERE project_id = ? "
            "ORDER BY id DESC LIMIT ?",
            (str(project_id), max(1, int(limit))),
        )
        return [dict(row) for row in rows]


# ══════════════════════════════════════════════════════════════════════════════
# GLOBAL SINGLETON WIRING FOR SECTIONS 20–27
# ══════════════════════════════════════════════════════════════════════════════

path_guard: PathGuard = PathGuard()
detector: RuntimeDetector = RuntimeDetector()
entry_finder: EntryPointFinder = EntryPointFinder()
resolver: DependencyResolver = DependencyResolver()
installer: DependencyInstaller = DependencyInstaller()
venvs: VenvManager = VenvManager(db)
archives: ArchiveExtractor = ArchiveExtractor()
files: FileService = FileService(db)


# ══ END OF CHUNK 4 ══ NEXT: SECTION 28 — PROCESS MANAGER & LAUNCH PIPELINE ══
# ══════════════════════════════════════════════════════════════════════════════
# ══ CHUNK 5 ══
# ══════════════════════════════════════════════════════════════════════════════
# Continues immediately after the global singleton wiring for Sections 20–27.
# Sections delivered in this chunk:
#   SECTION 28 — PROCESS PRIMITIVES & SIGNAL HANDLING
#   SECTION 29 — RESOURCE PROBES
#   SECTION 30 — LOG RING, CAPTURE & PERSISTENCE
#   SECTION 31 — PROCESS MANAGER
#   SECTION 32 — DEPLOYMENT PIPELINE
#   SECTION 33 — DEPLOY QUEUE
#   SECTION 34 — WATCHDOG & AUTO-HEAL ENGINE
# ══════════════════════════════════════════════════════════════════════════════


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 28 — PROCESS PRIMITIVES & SIGNAL HANDLING
# ══════════════════════════════════════════════════════════════════════════════
# Legacy bug fixes addressed here:
#   B1  — legacy `stop_project()` called `os.kill(pid, SIGKILL)` on the recorded
#         PID only.  Child processes (a Flask reloader, an npm wrapper, a shell
#         `exec`) survived, kept the port bound, and the next deploy failed with
#         "address already in use".  Termination now walks the process group.
#   B12 — legacy code stored a PID and later signalled it with no liveness or
#         identity check.  After a reboot that PID belonged to something else
#         entirely, so the bot could signal an unrelated system process.  Every
#         signal path now verifies the PID is alive *and* still ours.
# ══════════════════════════════════════════════════════════════════════════════


def _psutil() -> Optional[Any]:
    """
    Return the ``psutil`` module when it was importable, else ``None``.

    Looked up through :data:`sys.modules` rather than a fresh import so this
    file keeps the frozen import block declared in the Chunk 1 manifest.  Every
    caller must tolerate ``None``; the fallbacks below use ``/proc`` and plain
    POSIX signals so the bot remains fully functional without the dependency.
    """
    return sys.modules.get("psutil")


IS_POSIX: bool = os.name == "posix"


def pid_alive(pid: int) -> bool:
    """
    Return whether *pid* refers to a live process.

    Uses ``signal 0`` on POSIX, which tests for existence and permission
    without delivering anything.  A zombie counts as alive here because it
    still occupies a PID slot and must be reaped.
    """
    if pid <= 0:
        return False
    ps = _psutil()
    if ps is not None:
        try:
            return ps.pid_exists(int(pid))
        except Exception:  # noqa: BLE001 - fall through to the POSIX probe
            pass
    if not IS_POSIX:
        return False
    try:
        os.kill(int(pid), 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except OSError:
        return False
    return True


def process_start_time(pid: int) -> float:
    """
    Return the boot-relative start time of *pid*, or ``0.0`` when unknown.

    Comparing this against the value captured at launch is what distinguishes
    "our process" from "some unrelated process that inherited the same PID
    after a reboot" (legacy bug B12).
    """
    if pid <= 0:
        return 0.0
    ps = _psutil()
    if ps is not None:
        with contextlib.suppress(Exception):
            return float(ps.Process(int(pid)).create_time())
    if IS_POSIX:
        try:
            with open(f"/proc/{int(pid)}/stat", "rb") as handle:
                fields = handle.read().split()
            # Field 22 (1-indexed) is starttime in clock ticks since boot.
            return float(fields[21]) / os.sysconf("SC_CLK_TCK")
        except (OSError, IndexError, ValueError):
            return 0.0
    return 0.0


def process_command(pid: int) -> str:
    """Return the command line of *pid* for identity verification."""
    if pid <= 0:
        return ""
    ps = _psutil()
    if ps is not None:
        with contextlib.suppress(Exception):
            return " ".join(ps.Process(int(pid)).cmdline())[:400]
    if IS_POSIX:
        try:
            with open(f"/proc/{int(pid)}/cmdline", "rb") as handle:
                raw = handle.read()
            return raw.replace(b"\x00", b" ").decode("utf-8", "replace").strip()[:400]
        except OSError:
            return ""
    return ""


def process_children(pid: int, *, recursive: bool = True) -> List[int]:
    """
    Return the child PIDs of *pid*.

    Falls back to scanning ``/proc/*/stat`` for a matching PPID when ``psutil``
    is unavailable, so process-tree termination works on a bare install.
    """
    if pid <= 0:
        return []
    ps = _psutil()
    if ps is not None:
        with contextlib.suppress(Exception):
            parent = ps.Process(int(pid))
            return [child.pid for child in parent.children(recursive=recursive)]
    if not IS_POSIX:
        return []

    parents: Dict[int, int] = {}
    try:
        for entry in os.listdir("/proc"):
            if not entry.isdigit():
                continue
            try:
                with open(f"/proc/{entry}/stat", "rb") as handle:
                    fields = handle.read().rsplit(b")", 1)[-1].split()
                parents[int(entry)] = int(fields[1])
            except (OSError, IndexError, ValueError):
                continue
    except OSError:
        return []

    direct = [child for child, ppid in parents.items() if ppid == int(pid)]
    if not recursive:
        return direct
    collected: List[int] = []
    frontier = list(direct)
    seen: Set[int] = set()
    while frontier:
        current = frontier.pop()
        if current in seen:
            continue
        seen.add(current)
        collected.append(current)
        frontier.extend(
            child for child, ppid in parents.items() if ppid == current
        )
    return collected


def signal_group(pgid: int, sig: int) -> bool:
    """
    Deliver *sig* to an entire process group.

    Returns whether the signal was delivered.  A missing group is treated as
    success: the goal is "nothing of ours is running", which is already true.
    """
    if pgid <= 0 or not IS_POSIX:
        return False
    try:
        os.killpg(int(pgid), sig)
        return True
    except ProcessLookupError:
        return True
    except PermissionError:
        log.warning("Not permitted to signal process group %s", pgid)
        return False
    except OSError as exc:
        log.warning("killpg(%s, %s) failed: %s", pgid, sig, exc)
        return False


def signal_pid(pid: int, sig: int) -> bool:
    """Deliver *sig* to a single PID, tolerating a race with its exit."""
    if pid <= 0:
        return False
    try:
        os.kill(int(pid), sig)
        return True
    except ProcessLookupError:
        return True
    except (PermissionError, OSError) as exc:
        log.debug("kill(%s, %s) failed: %s", pid, sig, exc)
        return False


async def terminate_process_tree(
    proc: Any,
    *,
    timeout: float = 0.0,
    kill_timeout: float = 0.0,
) -> bool:
    """
    Stop an :class:`asyncio.subprocess.Process` and everything it spawned.

    Escalation is deliberate and ordered: ``SIGTERM`` to the process group so
    the application can flush and close sockets, a grace period, then
    ``SIGKILL`` to the group, then a final sweep of any surviving descendants
    by PID.  Returns whether the tree is confirmed gone.
    """
    if proc is None:
        return True
    grace = timeout or cfg.STOP_TIMEOUT
    hard = kill_timeout or cfg.KILL_TIMEOUT

    pid = int(getattr(proc, "pid", 0) or 0)
    if pid <= 0 or proc.returncode is not None:
        return True

    pgid = 0
    if IS_POSIX:
        with contextlib.suppress(OSError):
            pgid = os.getpgid(pid)

    descendants = await asyncio.to_thread(process_children, pid)

    # --- phase 1: polite ---------------------------------------------------
    if pgid > 0:
        signal_group(pgid, signal.SIGTERM)
    else:
        with contextlib.suppress(ProcessLookupError, OSError):
            proc.terminate()
    try:
        await asyncio.wait_for(proc.wait(), timeout=grace)
    except asyncio.TimeoutError:
        log.warning("PID %s ignored SIGTERM after %.1fs; escalating", pid, grace)
    except (ProcessLookupError, OSError):
        pass

    # --- phase 2: forceful -------------------------------------------------
    if proc.returncode is None:
        if pgid > 0:
            signal_group(pgid, signal.SIGKILL)
        else:
            with contextlib.suppress(ProcessLookupError, OSError):
                proc.kill()
        try:
            await asyncio.wait_for(proc.wait(), timeout=hard)
        except asyncio.TimeoutError:
            log.error("PID %s survived SIGKILL; it may be in uninterruptible I/O", pid)
        except (ProcessLookupError, OSError):
            pass

    # --- phase 3: sweep orphans -------------------------------------------
    survivors = [child for child in descendants if await asyncio.to_thread(pid_alive, child)]
    for child in survivors:
        signal_pid(child, signal.SIGKILL)
    if survivors:
        await asyncio.sleep(0.2)
        log.info("Swept %d orphaned child process(es) of PID %s", len(survivors), pid)

    return proc.returncode is not None


async def terminate_by_pid(
    pid: int,
    *,
    pgid: int = 0,
    timeout: float = 0.0,
    expected_start: float = 0.0,
) -> Tuple[bool, str]:
    """
    Stop a process the bot no longer holds a handle for.

    This is the recovery path used after a bot restart, where the PID came from
    the database rather than a live object.  *expected_start* guards against PID
    reuse: when supplied and mismatched, the signal is refused.

    Returns ``(stopped, message)``.
    """
    if pid <= 0:
        return True, "No PID recorded."
    if not await asyncio.to_thread(pid_alive, pid):
        return True, "Process was already gone."

    if expected_start > 0.0:
        actual = await asyncio.to_thread(process_start_time, pid)
        if actual > 0.0 and abs(actual - expected_start) > 2.0:
            log.warning(
                "Refusing to signal PID %s: start time %.2f != expected %.2f",
                pid,
                actual,
                expected_start,
            )
            return False, "PID has been reused by another process; not signalling."

    grace = timeout or cfg.STOP_TIMEOUT
    descendants = await asyncio.to_thread(process_children, pid)
    group = pgid if pgid > 0 else 0
    if group <= 0 and IS_POSIX:
        with contextlib.suppress(OSError):
            group = os.getpgid(pid)

    if group > 0:
        signal_group(group, signal.SIGTERM)
    else:
        signal_pid(pid, signal.SIGTERM)

    deadline = time.monotonic() + grace
    while time.monotonic() < deadline:
        if not await asyncio.to_thread(pid_alive, pid):
            break
        await asyncio.sleep(0.15)

    if await asyncio.to_thread(pid_alive, pid):
        if group > 0:
            signal_group(group, signal.SIGKILL)
        else:
            signal_pid(pid, signal.SIGKILL)
        await asyncio.sleep(0.3)

    for child in descendants:
        if await asyncio.to_thread(pid_alive, child):
            signal_pid(child, signal.SIGKILL)

    gone = not await asyncio.to_thread(pid_alive, pid)
    return gone, "Process stopped." if gone else "Process could not be stopped."


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 29 — RESOURCE PROBES
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class ResourceSample:
    """A single point-in-time measurement of one process tree."""

    pid: int = 0
    cpu_percent: float = 0.0
    memory_mb: float = 0.0
    memory_percent: float = 0.0
    threads: int = 0
    children: int = 0
    open_files: int = 0
    connections: int = 0
    io_read_mb: float = 0.0
    io_write_mb: float = 0.0
    status: str = ""
    sampled_at: float = dataclasses.field(default_factory=time.time)

    @property
    def is_valid(self) -> bool:
        """True when the sample actually reached a live process."""
        return self.pid > 0 and bool(self.status)

    def render(self) -> str:
        """Render a compact HTML resource block."""
        return "\n".join(
            [
                UI.kv("CPU", f"{UI.bar(self.cpu_percent / 100.0, 10)} {self.cpu_percent:.1f}%"),
                UI.kv("Memory", f"{UI.fmt_mb(self.memory_mb)} ({self.memory_percent:.1f}%)"),
                UI.kv("Threads", str(self.threads)),
                UI.kv("Children", str(self.children)),
                UI.kv("State", esc(self.status or "unknown")),
            ]
        )

    def to_dict(self) -> Dict[str, Any]:
        """JSON-safe projection."""
        return dataclasses.asdict(self)


class ResourceProbe:
    """
    Samples CPU and memory for a process tree.

    With ``psutil`` present this is a straightforward aggregation over the
    parent and its children.  Without it, ``/proc/<pid>/stat`` is read directly
    and CPU percentage is derived from the delta between two samples — which is
    why the previous jiffy count is cached per PID.
    """

    def __init__(self) -> None:
        self._cpu_state: Dict[int, Tuple[float, float]] = {}
        self._lock = threading.RLock()
        self._total_ram_mb = self._detect_total_ram_mb()

    @staticmethod
    def _detect_total_ram_mb() -> float:
        """Return total system RAM in megabytes, best effort."""
        ps = _psutil()
        if ps is not None:
            with contextlib.suppress(Exception):
                return float(ps.virtual_memory().total) / (1024 * 1024)
        if IS_POSIX:
            with contextlib.suppress(OSError, ValueError, AttributeError):
                pages = os.sysconf("SC_PHYS_PAGES")
                page_size = os.sysconf("SC_PAGE_SIZE")
                return (pages * page_size) / (1024 * 1024)
        return 0.0

    async def sample(self, pid: int, *, include_children: bool = True) -> ResourceSample:
        """Measure *pid* (and optionally its descendants) without blocking."""
        return await asyncio.to_thread(self._sample_blocking, pid, include_children)

    def _sample_blocking(self, pid: int, include_children: bool) -> ResourceSample:
        """Blocking implementation of :meth:`sample`."""
        if pid <= 0 or not pid_alive(pid):
            return ResourceSample(pid=pid)
        ps = _psutil()
        if ps is not None:
            return self._sample_psutil(ps, pid, include_children)
        return self._sample_proc(pid, include_children)

    def _sample_psutil(self, ps: Any, pid: int, include_children: bool) -> ResourceSample:
        """Aggregate a process tree using ``psutil``."""
        try:
            parent = ps.Process(pid)
        except Exception:  # noqa: BLE001 - process vanished mid-probe
            return ResourceSample(pid=pid)

        members = [parent]
        if include_children:
            with contextlib.suppress(Exception):
                members.extend(parent.children(recursive=True))

        cpu = memory = 0.0
        threads = files_open = connections = 0
        read_mb = write_mb = 0.0
        for member in members:
            with contextlib.suppress(Exception):
                cpu += member.cpu_percent(interval=None)
                memory += member.memory_info().rss / (1024 * 1024)
                threads += member.num_threads()
            with contextlib.suppress(Exception):
                files_open += len(member.open_files())
            with contextlib.suppress(Exception):
                connections += len(member.net_connections(kind="inet"))
            with contextlib.suppress(Exception):
                counters = member.io_counters()
                read_mb += counters.read_bytes / (1024 * 1024)
                write_mb += counters.write_bytes / (1024 * 1024)

        status = ""
        with contextlib.suppress(Exception):
            status = str(parent.status())
        percent = (memory / self._total_ram_mb * 100.0) if self._total_ram_mb else 0.0
        return ResourceSample(
            pid=pid,
            cpu_percent=round(cpu, 2),
            memory_mb=round(memory, 2),
            memory_percent=round(percent, 2),
            threads=threads,
            children=max(0, len(members) - 1),
            open_files=files_open,
            connections=connections,
            io_read_mb=round(read_mb, 2),
            io_write_mb=round(write_mb, 2),
            status=status or "running",
        )

    def _sample_proc(self, pid: int, include_children: bool) -> ResourceSample:
        """Aggregate a process tree by reading ``/proc`` directly."""
        if not IS_POSIX:
            return ResourceSample(pid=pid, status="unknown")
        targets = [pid]
        if include_children:
            targets.extend(process_children(pid))

        memory = 0.0
        threads = 0
        jiffies = 0.0
        status = ""
        clock = os.sysconf("SC_CLK_TCK")
        page_size = os.sysconf("SC_PAGE_SIZE")

        for target in targets:
            try:
                with open(f"/proc/{target}/stat", "rb") as handle:
                    raw = handle.read().decode("utf-8", "replace")
                head, _, tail = raw.rpartition(")")
                fields = tail.split()
                if target == pid:
                    status = fields[0]
                jiffies += (float(fields[11]) + float(fields[12])) / clock
                threads += int(fields[17])
            except (OSError, IndexError, ValueError):
                continue
            try:
                with open(f"/proc/{target}/statm", "rb") as handle:
                    pages = handle.read().split()
                memory += (int(pages[1]) * page_size) / (1024 * 1024)
            except (OSError, IndexError, ValueError):
                continue

        now = time.monotonic()
        with self._lock:
            previous = self._cpu_state.get(pid)
            self._cpu_state[pid] = (now, jiffies)
        cpu = 0.0
        if previous is not None:
            elapsed = now - previous[0]
            if elapsed > 0.05:
                cpu = max(0.0, (jiffies - previous[1]) / elapsed * 100.0)

        state_names = {
            "R": "running",
            "S": "sleeping",
            "D": "disk-sleep",
            "Z": "zombie",
            "T": "stopped",
            "t": "tracing-stop",
            "I": "idle",
        }
        percent = (memory / self._total_ram_mb * 100.0) if self._total_ram_mb else 0.0
        return ResourceSample(
            pid=pid,
            cpu_percent=round(cpu, 2),
            memory_mb=round(memory, 2),
            memory_percent=round(percent, 2),
            threads=threads,
            children=max(0, len(targets) - 1),
            status=state_names.get(status, status or "running"),
        )

    def forget(self, pid: int) -> None:
        """Drop cached CPU state for a PID that has exited."""
        with self._lock:
            self._cpu_state.pop(int(pid), None)

    async def system_snapshot(self) -> Dict[str, Any]:
        """Return a whole-host resource snapshot for the analytics panel."""
        return await asyncio.to_thread(self._system_blocking)

    def _system_blocking(self) -> Dict[str, Any]:
        """Blocking implementation of :meth:`system_snapshot`."""
        ps = _psutil()
        payload: Dict[str, Any] = {
            "cpu_percent": 0.0,
            "cpu_count": os.cpu_count() or 1,
            "load_avg": [0.0, 0.0, 0.0],
            "mem_total_mb": round(self._total_ram_mb, 1),
            "mem_used_mb": 0.0,
            "mem_percent": 0.0,
            "swap_percent": 0.0,
            "disk_total_gb": 0.0,
            "disk_used_gb": 0.0,
            "disk_percent": 0.0,
            "boot_time": "",
            "uptime_seconds": 0.0,
        }
        with contextlib.suppress(OSError, AttributeError):
            payload["load_avg"] = [round(v, 2) for v in os.getloadavg()]

        if ps is not None:
            with contextlib.suppress(Exception):
                payload["cpu_percent"] = round(ps.cpu_percent(interval=0.15), 2)
                memory = ps.virtual_memory()
                payload["mem_used_mb"] = round(
                    (memory.total - memory.available) / (1024 * 1024), 1
                )
                payload["mem_percent"] = round(memory.percent, 2)
                payload["swap_percent"] = round(ps.swap_memory().percent, 2)
                boot = datetime.datetime.fromtimestamp(
                    ps.boot_time(), datetime.timezone.utc
                )
                payload["boot_time"] = boot.isoformat()
                payload["uptime_seconds"] = round(
                    (datetime.datetime.now(datetime.timezone.utc) - boot).total_seconds(), 1
                )
        else:
            cores = payload["cpu_count"] or 1
            payload["cpu_percent"] = round(
                min(100.0, payload["load_avg"][0] / cores * 100.0), 2
            )
            with contextlib.suppress(OSError, ValueError, IndexError):
                with open("/proc/meminfo", "rb") as handle:
                    info = {
                        line.split(b":")[0].decode(): int(line.split()[1])
                        for line in handle
                        if b":" in line
                    }
                total = info.get("MemTotal", 0) / 1024.0
                available = info.get("MemAvailable", 0) / 1024.0
                payload["mem_used_mb"] = round(total - available, 1)
                payload["mem_percent"] = round(
                    ((total - available) / total * 100.0) if total else 0.0, 2
                )
            with contextlib.suppress(OSError, ValueError):
                with open("/proc/uptime", "rb") as handle:
                    payload["uptime_seconds"] = round(
                        float(handle.read().split()[0]), 1
                    )

        with contextlib.suppress(OSError):
            usage = shutil.disk_usage(str(cfg.BASE_DIR))
            payload["disk_total_gb"] = round(usage.total / (1024**3), 2)
            payload["disk_used_gb"] = round(usage.used / (1024**3), 2)
            payload["disk_percent"] = round(usage.used / usage.total * 100.0, 2)
        return payload


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 30 — LOG RING, CAPTURE & PERSISTENCE
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class LogLine:
    """One captured line of process output."""

    text: str
    stream: str = "stdout"
    level: str = "info"
    at: float = dataclasses.field(default_factory=time.time)

    @property
    def icon(self) -> str:
        """Level icon for chat rendering."""
        return LOG_LEVEL_ICONS.get(self.level, "▫️")

    @property
    def clock(self) -> str:
        """``HH:MM:SS`` timestamp."""
        return datetime.datetime.fromtimestamp(
            self.at, datetime.timezone.utc
        ).strftime("%H:%M:%S")

    def render(self, *, with_time: bool = True) -> str:
        """Render as a single plain-text line for a ``<pre>`` block."""
        prefix = f"[{self.clock}] " if with_time else ""
        return f"{prefix}{self.text}"


class LogRing:
    """
    Fixed-size in-memory tail of a project's output.

    A :class:`collections.deque` with ``maxlen`` gives O(1) append and bounded
    memory regardless of how chatty a project is.  The legacy build accumulated
    output in a plain list, so one noisy project could exhaust the host's RAM.
    """

    def __init__(self, capacity: int = 0) -> None:
        self._lines: Deque[LogLine] = collections.deque(
            maxlen=capacity or cfg.LOG_RING_LINES
        )
        self._lock = threading.RLock()
        self._written = 0
        self._dropped = 0

    def append(self, line: LogLine) -> None:
        """Append one line, evicting the oldest when full."""
        with self._lock:
            if self._lines.maxlen and len(self._lines) == self._lines.maxlen:
                self._dropped += 1
            self._lines.append(line)
            self._written += 1

    def tail(self, count: int = 40, *, level: str = "") -> List[LogLine]:
        """Return the newest *count* lines, optionally filtered by level."""
        with self._lock:
            items = list(self._lines)
        if level:
            items = [line for line in items if line.level == level]
        return items[-max(1, int(count)) :]

    def search(self, needle: str, limit: int = 40) -> List[LogLine]:
        """Return lines containing *needle*, newest first."""
        lowered = needle.lower()
        with self._lock:
            items = list(self._lines)
        hits = [line for line in reversed(items) if lowered in line.text.lower()]
        return hits[: max(1, int(limit))]

    def clear(self) -> None:
        """Discard every buffered line."""
        with self._lock:
            self._lines.clear()

    def counts(self) -> Dict[str, int]:
        """Return a per-level tally of buffered lines."""
        with self._lock:
            items = list(self._lines)
        tally: Dict[str, int] = collections.Counter(line.level for line in items)
        return dict(tally)

    @property
    def size(self) -> int:
        """Number of lines currently buffered."""
        with self._lock:
            return len(self._lines)

    def stats(self) -> Dict[str, int]:
        """Buffer diagnostics."""
        with self._lock:
            return {
                "buffered": len(self._lines),
                "capacity": self._lines.maxlen or 0,
                "written": self._written,
                "evicted": self._dropped,
            }


class LogStore:
    """
    Persists process output to disk and to the ``process_logs`` table.

    Disk is the source of truth for full history (rotated and gzipped by
    :func:`rotate_project_log`); the database holds only classified lines —
    warnings, errors and tracebacks — so the analytics and crash-report screens
    can query them without scanning gigabytes of plain output.
    """

    _LEVEL_PATTERNS: Tuple[Tuple[str, "re.Pattern[str]"], ...] = (
        (
            "critical",
            re.compile(
                r"\b(CRITICAL|FATAL|PANIC|Segmentation fault|core dumped)\b", re.I
            ),
        ),
        (
            "error",
            re.compile(
                r"\b(ERROR|Traceback \(most recent call last\)|Exception|"
                r"\w+Error\b|failed|FAIL)\b"
            ),
        ),
        ("warning", re.compile(r"\b(WARNING|WARN|deprecat\w+)\b", re.I)),
        ("debug", re.compile(r"\b(DEBUG|TRACE)\b")),
    )

    def __init__(self, database: "DatabaseManager") -> None:
        self._db = database
        self._pending: Deque[Tuple[str, int, str, str, str]] = collections.deque(
            maxlen=cfg.LOG_DB_QUEUE_MAX
        )
        self._lock = threading.RLock()
        self._flusher: Optional[asyncio.Task] = None
        self._persisted = 0

    # ------------------------------------------------------------- utilities
    @classmethod
    def classify(cls, text: str) -> str:
        """
        Infer a severity level from a raw output line.

        Ordering matters: ``critical`` is tested before ``error`` so a fatal
        line is not merely flagged as an error.
        """
        for level, pattern in cls._LEVEL_PATTERNS:
            if pattern.search(text):
                return level
        return "info"

    @staticmethod
    def log_path(project: ProjectRecord) -> pathlib.Path:
        """Return the on-disk log file path for *project*."""
        return cfg.LOGS_DIR / f"{project.project_id}.log"

    # -------------------------------------------------------------- lifecycle
    async def start(self) -> None:
        """Start the periodic database flusher."""
        if self._flusher is None or self._flusher.done():
            self._flusher = asyncio.create_task(self._flush_loop(), name="log-flusher")

    async def stop(self) -> None:
        """Flush pending rows and stop the flusher task."""
        if self._flusher is not None and not self._flusher.done():
            self._flusher.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await self._flusher
        self._flusher = None
        await self.flush()

    async def _flush_loop(self) -> None:
        """Flush buffered log rows to SQLite at a fixed interval."""
        while True:
            try:
                await asyncio.sleep(cfg.LOG_DB_FLUSH_INTERVAL)
                await self.flush()
            except asyncio.CancelledError:
                raise
            except Exception as exc:  # noqa: BLE001 - never kill the flusher
                log.error("Log flush failed: %s", exc)

    def enqueue(self, project: ProjectRecord, line: LogLine) -> None:
        """
        Buffer a classified line for database persistence.

        Info-level lines are intentionally not persisted; they live on disk and
        in the ring buffer only.  Writing every line was the single largest
        source of database growth in the legacy build.
        """
        if line.level in {"info", "debug"}:
            return
        with self._lock:
            self._pending.append(
                (
                    project.project_id,
                    project.user_id,
                    line.level,
                    line.text[:2000],
                    datetime.datetime.fromtimestamp(
                        line.at, datetime.timezone.utc
                    ).isoformat(),
                )
            )

    async def flush(self) -> int:
        """Write buffered rows in one transaction; returns rows written."""
        with self._lock:
            if not self._pending:
                return 0
            batch = list(self._pending)
            self._pending.clear()
        try:
            await self._db.aexecutemany(
                """
                INSERT INTO process_logs (
                    project_id, user_id, log_level, message, created_at
                ) VALUES (?, ?, ?, ?, ?)
                """,
                batch,
            )
        except Exception as exc:  # noqa: BLE001 - re-queue and retry next tick
            log.error("Could not persist %d log row(s): %s", len(batch), exc)
            with self._lock:
                self._pending.extendleft(reversed(batch))
            return 0
        self._persisted += len(batch)
        return len(batch)

    # ------------------------------------------------------------------ reads
    async def disk_tail(
        self, project: ProjectRecord, lines: int = 40, *, grep: str = ""
    ) -> List[str]:
        """Read the tail of a project's log file from disk."""
        return await asyncio.to_thread(
            self._tail_blocking, self.log_path(project), lines, grep
        )

    @staticmethod
    def _tail_blocking(path: pathlib.Path, lines: int, grep: str) -> List[str]:
        """
        Blocking tail that reads backwards in blocks.

        Reading the whole file to take the last forty lines is fine at 4 KB and
        catastrophic at 400 MB, which is why this seeks from the end.
        """
        if not path.is_file():
            return []
        want = max(1, int(lines))
        needle = grep.lower()
        try:
            with path.open("rb") as handle:
                handle.seek(0, os.SEEK_END)
                size = handle.tell()
                block = 8192
                data = b""
                found = 0
                position = size
                while position > 0 and found <= want * (4 if needle else 1):
                    step = min(block, position)
                    position -= step
                    handle.seek(position)
                    data = handle.read(step) + data
                    found = data.count(b"\n")
                    if len(data) > cfg.LOG_TAIL_MAX_BYTES:
                        break
        except OSError as exc:
            return [f"[log unreadable: {exc}]"]

        text = data.decode("utf-8", "replace")
        rows = [row for row in text.splitlines() if row.strip()]
        if needle:
            rows = [row for row in rows if needle in row.lower()]
        return rows[-want:]

    async def db_tail(
        self,
        project_id: str,
        *,
        level: str = "",
        limit: int = 40,
        offset: int = 0,
    ) -> List[Dict[str, Any]]:
        """Read classified log rows from the database."""
        clauses = ["project_id = ?"]
        params: List[Any] = [str(project_id)]
        if level:
            clauses.append("log_level = ?")
            params.append(level)
        params.extend([max(1, int(limit)), max(0, int(offset))])
        rows = await self._db.afetchall(
            f"SELECT * FROM process_logs WHERE {' AND '.join(clauses)} "
            f"ORDER BY id DESC LIMIT ? OFFSET ?",
            tuple(params),
        )
        return [dict(row) for row in rows]

    async def level_counts(self, project_id: str) -> Dict[str, int]:
        """Return a per-level tally of persisted rows for a project."""
        rows = await self._db.afetchall(
            "SELECT log_level, COUNT(*) AS n FROM process_logs "
            "WHERE project_id = ? GROUP BY log_level",
            (str(project_id),),
        )
        return {str(row["log_level"]): int(row["n"]) for row in rows}

    async def clear(self, project: ProjectRecord) -> Tuple[bool, str]:
        """Truncate a project's log file and delete its database rows."""
        path = self.log_path(project)
        try:
            await asyncio.to_thread(path.write_text, "", "utf-8")
        except OSError as exc:
            return False, f"Could not truncate log file: {exc}"
        await self._db.aexecute(
            "DELETE FROM process_logs WHERE project_id = ?", (project.project_id,)
        )
        for archive in sorted(cfg.LOGS_DIR.glob(f"{project.project_id}.log.*")):
            with contextlib.suppress(OSError):
                await asyncio.to_thread(archive.unlink)
        return True, "Logs cleared."

    async def export(self, project: ProjectRecord) -> Tuple[Optional[pathlib.Path], str]:
        """Bundle a project's logs into a gzip file for download."""
        source = self.log_path(project)
        if not await asyncio.to_thread(source.is_file):
            return None, "This project has no log file yet."
        target = cfg.TEMP_DIR / f"{project.name}-{short_id(6)}.log.gz"

        def _compress() -> None:
            with source.open("rb") as raw, gzip.open(target, "wb", compresslevel=6) as sink:
                shutil.copyfileobj(raw, sink, length=65536)

        try:
            await asyncio.to_thread(_compress)
        except OSError as exc:
            return None, f"Could not compress log: {exc}"
        return target, "Log archive ready."

    def stats(self) -> Dict[str, Any]:
        """Persistence diagnostics."""
        with self._lock:
            pending = len(self._pending)
        return {
            "pending_rows": pending,
            "persisted_rows": self._persisted,
            "flusher_alive": bool(self._flusher and not self._flusher.done()),
        }


class LogCapture:
    """
    Reads a child process's output and fans it out to every consumer.

    One task per stream reads lines, classifies them, appends to the ring
    buffer, writes to disk and enqueues interesting ones for the database.
    Live-stream subscribers receive lines through weakly-held queues so a
    disconnected viewer cannot leak memory or block the writer.
    """

    def __init__(self, project: ProjectRecord, store: LogStore) -> None:
        self.project = project
        self._store = store
        self.ring = LogRing()
        self._path = store.log_path(project)
        self._handle: Optional[IO[bytes]] = None
        self._tasks: List[asyncio.Task] = []
        self._subscribers: List["asyncio.Queue[LogLine]"] = []
        self._lock = threading.RLock()
        self._bytes_written = 0

    # ------------------------------------------------------------- streaming
    def subscribe(self) -> "asyncio.Queue[LogLine]":
        """Register a live-stream consumer and return its queue."""
        queue: "asyncio.Queue[LogLine]" = asyncio.Queue(maxsize=cfg.LOG_STREAM_QUEUE)
        with self._lock:
            self._subscribers.append(queue)
        return queue

    def unsubscribe(self, queue: "asyncio.Queue[LogLine]") -> None:
        """Deregister a live-stream consumer."""
        with self._lock:
            if queue in self._subscribers:
                self._subscribers.remove(queue)

    @property
    def subscriber_count(self) -> int:
        """Number of active live-stream consumers."""
        with self._lock:
            return len(self._subscribers)

    def _fanout(self, line: LogLine) -> None:
        """Deliver *line* to every subscriber, dropping for slow consumers."""
        with self._lock:
            targets = list(self._subscribers)
        for queue in targets:
            try:
                queue.put_nowait(line)
            except asyncio.QueueFull:
                with contextlib.suppress(asyncio.QueueEmpty):
                    queue.get_nowait()
                with contextlib.suppress(asyncio.QueueFull):
                    queue.put_nowait(line)

    # -------------------------------------------------------------- lifecycle
    async def open(self) -> None:
        """Open the log file for appending and write a session banner."""
        await asyncio.to_thread(
            lambda: self._path.parent.mkdir(parents=True, exist_ok=True)
        )
        await asyncio.to_thread(rotate_project_log, self._path)
        try:
            self._handle = await asyncio.to_thread(self._path.open, "ab")
        except OSError as exc:
            log.error("Cannot open log file %s: %s", self._path, exc)
            self._handle = None
        banner = (
            f"\n{'=' * 72}\n"
            f"SESSION START {utc_now_iso()}  project={self.project.name}\n"
            f"{'=' * 72}\n"
        )
        await self._write_raw(banner)

    async def attach(self, proc: Any) -> None:
        """Spawn reader tasks for the process's stdout and stderr."""
        if proc.stdout is not None:
            self._tasks.append(
                asyncio.create_task(
                    self._pump(proc.stdout, "stdout"),
                    name=f"log-out-{self.project.short}",
                )
            )
        if proc.stderr is not None:
            self._tasks.append(
                asyncio.create_task(
                    self._pump(proc.stderr, "stderr"),
                    name=f"log-err-{self.project.short}",
                )
            )

    async def _pump(self, stream: Any, name: str) -> None:
        """
        Read *stream* line by line until EOF.

        ``readline`` on an asyncio stream raises :class:`ValueError` when a
        single line exceeds the buffer limit; that is caught and the partial
        data is emitted rather than killing the reader, which is what silently
        stopped log capture for projects printing long JSON blobs.
        """
        while True:
            try:
                raw = await stream.readline()
            except (asyncio.LimitOverrunError, ValueError):
                try:
                    raw = await stream.read(cfg.LOG_LINE_MAX_BYTES)
                except Exception:  # noqa: BLE001
                    break
            except asyncio.CancelledError:
                raise
            except Exception as exc:  # noqa: BLE001
                log.debug("Log pump %s ended: %s", name, exc)
                break
            if not raw:
                break
            text = raw.decode("utf-8", "replace").rstrip("\r\n")
            if not text.strip():
                continue
            await self.emit(text, stream=name)

    async def emit(self, text: str, *, stream: str = "stdout", level: str = "") -> LogLine:
        """Classify, buffer, persist and fan out a single output line."""
        trimmed = text[: cfg.LOG_LINE_MAX_BYTES]
        line = LogLine(
            text=trimmed,
            stream=stream,
            level=level or LogStore.classify(trimmed),
        )
        self.ring.append(line)
        self._store.enqueue(self.project, line)
        self._fanout(line)
        await self._write_raw(f"[{line.clock}] [{line.level.upper()}] {trimmed}\n")
        return line

    async def _write_raw(self, text: str) -> None:
        """Append raw text to the log file, rotating when it grows too large."""
        if self._handle is None:
            return
        payload = text.encode("utf-8", "replace")
        try:
            await asyncio.to_thread(self._handle.write, payload)
            self._bytes_written += len(payload)
            if self._bytes_written % cfg.LOG_FSYNC_EVERY_BYTES < len(payload):
                await asyncio.to_thread(self._handle.flush)
        except (OSError, ValueError) as exc:
            log.debug("Log write failed for %s: %s", self.project.short, exc)
            return
        if self._bytes_written >= cfg.PROJECT_LOG_MAX_BYTES:
            await self._rotate()

    async def _rotate(self) -> None:
        """Close, rotate and reopen the log file."""
        await self.close(banner=False)
        await asyncio.to_thread(rotate_project_log, self._path, force=True)
        self._bytes_written = 0
        with contextlib.suppress(OSError):
            self._handle = await asyncio.to_thread(self._path.open, "ab")

    async def close(self, *, banner: bool = True) -> None:
        """Stop reader tasks and close the log file handle."""
        for task in self._tasks:
            if not task.done():
                task.cancel()
        for task in self._tasks:
            with contextlib.suppress(asyncio.CancelledError, Exception):
                await task
        self._tasks.clear()
        if banner:
            await self._write_raw(f"SESSION END {utc_now_iso()}\n")
        if self._handle is not None:
            with contextlib.suppress(OSError, ValueError):
                await asyncio.to_thread(self._handle.flush)
                await asyncio.to_thread(self._handle.close)
            self._handle = None
        with self._lock:
            self._subscribers.clear()

    def crash_context(self, lines: int = 30) -> str:
        """Return the tail of output, biased toward the last error."""
        tail = self.ring.tail(cfg.LOG_RING_LINES)
        if not tail:
            return ""
        last_error = 0
        for index, line in enumerate(tail):
            if line.level in {"error", "critical"}:
                last_error = index
        start = max(0, last_error - lines + 5)
        window = tail[start : start + lines]
        return "\n".join(line.render() for line in window)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 31 — PROCESS MANAGER
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class RunningProcess:
    """Everything the bot knows about one live child process."""

    project_id: str
    user_id: int
    proc: Any
    capture: LogCapture
    argv: List[str] = dataclasses.field(default_factory=list)
    cwd: str = ""
    pid: int = 0
    pgid: int = 0
    port: int = 0
    started_at: float = dataclasses.field(default_factory=time.time)
    started_monotonic: float = dataclasses.field(default_factory=time.monotonic)
    start_token: float = 0.0
    stopping: bool = False
    intentional_stop: bool = False
    exit_code: Optional[int] = None
    last_sample: Optional[ResourceSample] = None
    restart_of: str = ""

    @property
    def uptime(self) -> float:
        """Seconds since launch."""
        return time.monotonic() - self.started_monotonic

    @property
    def alive(self) -> bool:
        """True while the OS process has not been reaped."""
        return self.proc is not None and self.proc.returncode is None

    @property
    def command(self) -> str:
        """Shell-quoted command line, for display only."""
        return " ".join(shlex.quote(part) for part in self.argv)

    def render(self) -> str:
        """Render an HTML runtime summary."""
        lines = [
            UI.kv("PID", code(str(self.pid))),
            UI.kv("Uptime", UI.fmt_duration(self.uptime)),
            UI.kv("Command", code(UI.truncate(self.command, 80))),
        ]
        if self.port:
            lines.append(UI.kv("Port", code(str(self.port))))
        if self.last_sample and self.last_sample.is_valid:
            lines.append(UI.kv("CPU", f"{self.last_sample.cpu_percent:.1f}%"))
            lines.append(UI.kv("Memory", UI.fmt_mb(self.last_sample.memory_mb)))
        return "\n".join(lines)


class ProcessManager:
    """
    Owns every child process the bot has spawned.

    The registry is keyed by project id and guarded by a per-project
    :class:`asyncio.Lock`, which is what makes "start" and "stop" idempotent
    under button spam.  The legacy build had no such lock, so double-tapping
    Deploy reliably produced two processes fighting over one port, with only
    one PID recorded — the other became an unkillable orphan.
    """

    def __init__(self, store: LogStore, probe: ResourceProbe) -> None:
        self._store = store
        self._probe = probe
        self._running: Dict[str, RunningProcess] = {}
        self._locks: Dict[str, asyncio.Lock] = {}
        self._reapers: Dict[str, asyncio.Task] = {}
        self._guard = threading.RLock()
        self._launch_total = 0
        self._crash_total = 0

    # -------------------------------------------------------------- registry
    def lock_for(self, project_id: str) -> asyncio.Lock:
        """Return the serialising lock for one project."""
        with self._guard:
            lock = self._locks.get(project_id)
            if lock is None:
                lock = asyncio.Lock()
                self._locks[project_id] = lock
            return lock

    def get(self, project_id: str) -> Optional[RunningProcess]:
        """Return the live process record for a project, if any."""
        with self._guard:
            return self._running.get(str(project_id))

    def is_running(self, project_id: str) -> bool:
        """Return whether the bot is currently supervising this project."""
        entry = self.get(project_id)
        return entry is not None and entry.alive

    def all_running(self) -> List[RunningProcess]:
        """Snapshot of every supervised process."""
        with self._guard:
            return [entry for entry in self._running.values() if entry.alive]

    def capture_for(self, project_id: str) -> Optional[LogCapture]:
        """Return the log capture attached to a live project."""
        entry = self.get(project_id)
        return entry.capture if entry is not None else None

    def count(self) -> int:
        """Number of supervised processes."""
        return len(self.all_running())

    def count_for_user(self, user_id: int) -> int:
        """Number of supervised processes belonging to one user."""
        return sum(1 for entry in self.all_running() if entry.user_id == int(user_id))

    # ---------------------------------------------------------------- launch
    async def build_argv(
        self, project: ProjectRecord, detection: Optional[DetectionResult] = None
    ) -> Tuple[List[str], str]:
        """
        Compose the ``argv`` used to launch *project*.

        Returns ``(argv, error_message)``.  A non-empty message means the
        project cannot be launched and *argv* is empty.
        """
        kind = RuntimeKind.parse(project.project_type)
        if kind is RuntimeKind.UNKNOWN:
            detection = detection or await detector.detect(project.path)
            kind = detection.kind
            if kind is RuntimeKind.UNKNOWN:
                return [], "Could not determine which runtime this project needs."
            await projects.update_fields(project.project_id, project_type=kind.value)

        profile = RUNTIME_PROFILES[kind]
        entry = project.main_file
        if not entry:
            entry = await entry_finder.find(project.path, kind)
            if entry:
                await projects.update_fields(project.project_id, main_file=entry)
        if not entry and kind is not RuntimeKind.RUST:
            return [], "No entry point is set for this project."

        if entry:
            ok, message = await entry_finder.validate(project.path, entry)
            if not ok:
                return [], message

        if kind is RuntimeKind.PYTHON:
            interpreter = await venvs.python_for(project)
        else:
            interpreter, _version = await detector.resolve_interpreter(kind)
        if not interpreter:
            return [], (
                f"{profile.label} is not installed on this host. "
                f"Ask the operator to install it."
            )

        argv = profile.run_argv(interpreter, entry)
        extra = project.config.get("run_args")
        if isinstance(extra, str) and extra.strip():
            with contextlib.suppress(ValueError):
                argv.extend(shlex.split(extra))
        return argv, ""

    async def start(
        self,
        project: ProjectRecord,
        *,
        detection: Optional[DetectionResult] = None,
        restart_of: str = "",
    ) -> Tuple[bool, str, Optional[RunningProcess]]:
        """
        Launch *project* and begin supervising it.

        Returns ``(ok, message, record)``.  Serialised per project, so a
        concurrent second call observes the first one's result instead of
        spawning a duplicate.
        """
        pid_key = project.project_id
        async with self.lock_for(pid_key):
            existing = self.get(pid_key)
            if existing is not None and existing.alive:
                return (
                    False,
                    f"Already running as PID {existing.pid}.",
                    existing,
                )
            await self._forget(pid_key)

            try:
                await quotas.check_deploy(project.user_id)
            except QuotaDenied as exc:
                return False, exc.message, None

            argv, error = await self.build_argv(project, detection)
            if error:
                return False, error, None

            root = project.path
            if not await asyncio.to_thread(root.is_dir):
                return False, "The project directory is missing on disk.", None

            environment = await projects.runtime_env(pid_key)
            port = 0
            if bool(project.config.get("needs_port")) or project.port:
                with contextlib.suppress(RuntimeError):
                    port = await ports.allocate(pid_key, preferred=project.port)
                if port:
                    environment[RUNTIME_PROFILES[
                        RuntimeKind.parse(project.project_type)
                    ].port_env] = str(port)

            capture = LogCapture(project, self._store)
            await capture.open()
            await capture.emit(
                f"$ {' '.join(shlex.quote(p) for p in argv)}",
                stream="system",
                level="info",
            )

            await projects.set_status(pid_key, ProjectStatus.STARTING)
            try:
                proc = await asyncio.create_subprocess_exec(
                    *argv,
                    cwd=str(root),
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.PIPE,
                    stdin=asyncio.subprocess.DEVNULL,
                    env=environment,
                    start_new_session=True,
                    limit=cfg.LOG_LINE_MAX_BYTES * 2,
                )
            except FileNotFoundError:
                await capture.emit(
                    f"Interpreter not found: {argv[0]}", stream="system", level="critical"
                )
                await capture.close()
                await projects.set_status(pid_key, ProjectStatus.ERROR)
                return False, f"Interpreter not found: {argv[0]}", None
            except (OSError, ValueError) as exc:
                await capture.emit(f"Launch failed: {exc}", stream="system", level="critical")
                await capture.close()
                await projects.set_status(pid_key, ProjectStatus.ERROR)
                return False, f"Could not launch the process: {exc}", None

            pgid = 0
            if IS_POSIX:
                with contextlib.suppress(OSError):
                    pgid = os.getpgid(proc.pid)
            token = await asyncio.to_thread(process_start_time, proc.pid)

            entry = RunningProcess(
                project_id=pid_key,
                user_id=project.user_id,
                proc=proc,
                capture=capture,
                argv=argv,
                cwd=str(root),
                pid=proc.pid,
                pgid=pgid,
                port=port,
                start_token=token,
                restart_of=restart_of,
            )
            with self._guard:
                self._running[pid_key] = entry
            await capture.attach(proc)

            # --- startup grace: catch instant-death crashes ----------------
            await asyncio.sleep(cfg.STARTUP_GRACE)
            if proc.returncode is not None:
                code_ = int(proc.returncode)
                context = capture.crash_context(20)
                await capture.close()
                await self._forget(pid_key)
                await projects.set_status(pid_key, ProjectStatus.CRASHED)
                await projects.record_crash(pid_key, f"immediate exit {code_}")
                self._crash_total += 1
                await self._record_deploy(
                    project, "start", False, f"exited immediately ({code_})", 0.0
                )
                summary = (
                    f"The process exited immediately with code {code_}."
                    + (f"\n\n{pre_block(UI.truncate(context, 900))}" if context else "")
                )
                return False, summary, None

            await projects.mark_deployed(pid_key, proc.pid, pgid)
            await projects.update_fields(
                pid_key, config_json=json.dumps({**project.config, "start_token": token})
            )
            await users.bump_deploys(project.user_id)
            await quotas.add_deploy(project.user_id)
            self._launch_total += 1

            self._reapers[pid_key] = asyncio.create_task(
                self._reap(entry), name=f"reaper-{project.short}"
            )
            await self._record_deploy(project, "start", True, f"pid {proc.pid}", 0.0)
            await self._uptime_event(project, "start", f"pid {proc.pid}")
            await audit.record(
                project.user_id,
                AUDIT_ACTIONS["DEPLOY_SUCCESS"],
                target=pid_key,
                detail=f"pid={proc.pid} argv={argv[0]}",
            )
            await notifier.push(
                project.user_id,
                NOTIF_EVENTS["DEPLOY"],
                t(await prefs.language(project.user_id), "notif.deploy.title"),
                f"{project.title()} is running.\n"
                + UI.kv("PID", code(str(proc.pid)))
                + (f"\n{UI.kv('Port', code(str(port)))}" if port else ""),
                level="success",
                project_id=pid_key,
            )
            log.info(
                "Started project %s (%s) as PID %s", project.name, pid_key, proc.pid
            )
            return True, f"Running as PID {proc.pid}.", entry

    # ------------------------------------------------------------------ reap
    async def _reap(self, entry: RunningProcess) -> None:
        """
        Await a child's exit and classify it as a clean stop or a crash.

        Runs for the whole lifetime of the process.  Cancellation is expected
        during shutdown and is not treated as a crash.
        """
        try:
            code_ = await entry.proc.wait()
        except asyncio.CancelledError:
            raise
        except Exception as exc:  # noqa: BLE001
            log.error("Reaper for %s failed: %s", entry.project_id, exc)
            return

        entry.exit_code = int(code_)
        runtime = entry.uptime
        project = await projects.get(entry.project_id)
        self._probe.forget(entry.pid)

        if project is None:
            await self._forget(entry.project_id)
            return

        await projects.record_runtime(entry.project_id, runtime)
        context = entry.capture.crash_context(30)
        await entry.capture.emit(
            f"Process exited with code {code_} after {UI.fmt_duration(runtime)}",
            stream="system",
            level="info" if entry.intentional_stop else "error",
        )
        await entry.capture.close()

        if entry.intentional_stop or entry.stopping:
            await projects.set_status(entry.project_id, ProjectStatus.STOPPED)
            await self._uptime_event(project, "stop", f"exit {code_}")
            await self._forget(entry.project_id)
            return

        # Unexpected exit — record a crash report and hand off to the watchdog.
        self._crash_total += 1
        await projects.record_crash(entry.project_id, f"exit code {code_}")
        await self._uptime_event(project, "crash", f"exit {code_}")
        await self._crash_report(project, entry, code_, context)
        await self._record_deploy(
            project, "crash", False, f"exit {code_}", runtime
        )
        await self._forget(entry.project_id)

        language = await prefs.language(project.user_id)
        await notifier.push(
            project.user_id,
            NOTIF_EVENTS["CRASH"],
            t(language, "notif.crash.title"),
            f"{project.title()} stopped unexpectedly.\n"
            + UI.kv("Exit code", code(str(code_)))
            + "\n"
            + UI.kv("Ran for", UI.fmt_duration(runtime))
            + (f"\n\n{pre_block(UI.truncate(context, 700))}" if context else ""),
            level="error",
            project_id=entry.project_id,
        )
        if cfg.WATCHDOG_ENABLED and project.can_auto_restart:
            watchdog.request_heal(entry.project_id, reason=f"exit {code_}", context=context)

    async def _forget(self, project_id: str) -> None:
        """Drop registry state for a project and cancel its reaper."""
        with self._guard:
            self._running.pop(str(project_id), None)
            task = self._reapers.pop(str(project_id), None)
        if task is not None and not task.done():
            task.cancel()

    # ------------------------------------------------------------------ stop
    async def stop(
        self,
        project: ProjectRecord,
        *,
        reason: str = "manual",
        actor_id: Optional[int] = None,
    ) -> Tuple[bool, str]:
        """
        Stop a project, whether or not the bot holds a live handle for it.

        Two paths exist because the bot may have restarted since launch: the
        in-memory handle is preferred, and the recorded PID is the fallback.
        """
        pid_key = project.project_id
        async with self.lock_for(pid_key):
            entry = self.get(pid_key)
            if entry is not None and entry.alive:
                entry.intentional_stop = True
                entry.stopping = True
                await entry.capture.emit(
                    f"Stop requested ({reason})", stream="system", level="info"
                )
                stopped = await terminate_process_tree(entry.proc)
                runtime = entry.uptime
                await self._forget(pid_key)
                await projects.set_status(pid_key, ProjectStatus.STOPPED)
                if entry.port:
                    await ports.release_async(pid_key)
                await self._record_deploy(project, "stop", stopped, reason, runtime)
                await audit.record(
                    actor_id if actor_id is not None else project.user_id,
                    AUDIT_ACTIONS["PROCESS_STOP"],
                    target=pid_key,
                    detail=reason,
                    success=stopped,
                )
                await notifier.push(
                    project.user_id,
                    NOTIF_EVENTS["STOP"],
                    "Project stopped",
                    f"{project.title()} was stopped after "
                    f"{UI.fmt_duration(runtime)}.",
                    level="info",
                    project_id=pid_key,
                )
                return stopped, (
                    f"Stopped after {UI.fmt_duration(runtime)}."
                    if stopped
                    else "The process did not respond to termination signals."
                )

            # --- orphan recovery path -------------------------------------
            if project.pid > 0:
                token = float(project.config.get("start_token") or 0.0)
                stopped, message = await terminate_by_pid(
                    project.pid, pgid=project.pgid, expected_start=token
                )
                await projects.set_status(pid_key, ProjectStatus.STOPPED)
                if project.port:
                    await ports.release_async(pid_key)
                await audit.record(
                    actor_id if actor_id is not None else project.user_id,
                    AUDIT_ACTIONS["PROCESS_STOP"],
                    target=pid_key,
                    detail=f"orphan recovery: {reason}",
                    success=stopped,
                )
                return stopped, message

            await projects.set_status(pid_key, ProjectStatus.STOPPED)
            return True, "That project was not running."

    async def restart(
        self,
        project: ProjectRecord,
        *,
        reason: str = "manual",
        actor_id: Optional[int] = None,
    ) -> Tuple[bool, str, Optional[RunningProcess]]:
        """Stop then start a project, preserving its port reservation."""
        await self.stop(project, reason=f"restart: {reason}", actor_id=actor_id)
        await asyncio.sleep(cfg.RESTART_SETTLE_DELAY)
        fresh = await projects.get(project.project_id)
        if fresh is None:
            return False, "The project no longer exists.", None
        ok, message, entry = await self.start(fresh, restart_of=reason)
        await audit.record(
            actor_id if actor_id is not None else project.user_id,
            AUDIT_ACTIONS["PROCESS_RESTART"],
            target=project.project_id,
            detail=reason,
            success=ok,
        )
        return ok, message, entry

    async def stop_all(self, *, reason: str = "shutdown") -> int:
        """Stop every supervised process; returns how many were stopped."""
        stopped = 0
        for entry in self.all_running():
            project = await projects.get(entry.project_id)
            if project is None:
                entry.intentional_stop = True
                await terminate_process_tree(entry.proc)
                await self._forget(entry.project_id)
                stopped += 1
                continue
            ok, _message = await self.stop(project, reason=reason)
            stopped += 1 if ok else 0
        return stopped

    async def signal(self, project_id: str, sig: int) -> Tuple[bool, str]:
        """Send an arbitrary signal to a supervised process group."""
        entry = self.get(project_id)
        if entry is None or not entry.alive:
            return False, "That project is not running."
        delivered = (
            signal_group(entry.pgid, sig)
            if entry.pgid > 0
            else signal_pid(entry.pid, sig)
        )
        name = signal.Signals(sig).name if sig in set(signal.Signals) else str(sig)
        await entry.capture.emit(f"Signal {name} delivered", stream="system")
        return delivered, f"Sent {name}." if delivered else f"Could not send {name}."

    # -------------------------------------------------------------- sampling
    async def sample(self, project_id: str) -> Optional[ResourceSample]:
        """Measure and cache resource usage for one supervised project."""
        entry = self.get(project_id)
        if entry is None or not entry.alive:
            return None
        sample = await self._probe.sample(entry.pid)
        entry.last_sample = sample
        return sample

    async def sample_all(self) -> Dict[str, ResourceSample]:
        """Measure every supervised project."""
        result: Dict[str, ResourceSample] = {}
        for entry in self.all_running():
            sample = await self._probe.sample(entry.pid)
            entry.last_sample = sample
            result[entry.project_id] = sample
        return result

    # ------------------------------------------------------------ bookkeeping
    async def _record_deploy(
        self,
        project: ProjectRecord,
        action: str,
        ok: bool,
        message: str,
        duration: float,
    ) -> None:
        """Insert a row into ``deployment_logs``."""
        with contextlib.suppress(Exception):
            await db.aexecute(
                """
                INSERT INTO deployment_logs (
                    project_id, user_id, action, status, message, duration, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    project.project_id,
                    project.user_id,
                    action,
                    "success" if ok else "failed",
                    UI.truncate(message, 3000),
                    round(duration, 3),
                    utc_now_iso(),
                ),
            )

    async def _uptime_event(
        self, project: ProjectRecord, event: str, detail: str
    ) -> None:
        """Insert a row into ``uptime_events`` for availability reporting."""
        with contextlib.suppress(Exception):
            await db.aexecute(
                """
                INSERT INTO uptime_events (project_id, event, detail, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (project.project_id, event, detail[:400], utc_now_iso()),
            )

    async def _crash_report(
        self,
        project: ProjectRecord,
        entry: RunningProcess,
        code_: int,
        context: str,
    ) -> None:
        """Store a structured crash report for the diagnostics screen."""
        signature = sha256_text(
            "\n".join(
                line
                for line in context.splitlines()
                if any(token in line for token in ("Error", "Exception", "error"))
            )
            or f"exit-{code_}"
        )[:32]
        with contextlib.suppress(Exception):
            await db.aexecute(
                """
                INSERT INTO crash_reports (
                    project_id, user_id, exit_code, signature, log_excerpt,
                    runtime_seconds, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    project.project_id,
                    project.user_id,
                    int(code_),
                    signature,
                    UI.truncate(context, 6000),
                    round(entry.uptime, 2),
                    utc_now_iso(),
                ),
            )

    async def adopt_orphans(self) -> Dict[str, int]:
        """
        Reconcile the database against reality at startup.

        Any project marked ``running`` whose PID is dead is flipped to
        ``crashed``; any whose PID is alive but unsupervised is terminated,
        because the bot can no longer capture its output or manage its
        lifecycle.  The legacy build simply trusted the stale status, leaving
        phantom "running" projects that no button could stop.
        """
        report = {"checked": 0, "revived": 0, "killed": 0, "cleared": 0}
        for project in await projects.list_running():
            report["checked"] += 1
            if project.pid <= 0:
                await projects.set_status(project.project_id, ProjectStatus.STOPPED)
                report["cleared"] += 1
                continue
            alive = await asyncio.to_thread(pid_alive, project.pid)
            if not alive:
                await projects.set_status(project.project_id, ProjectStatus.CRASHED)
                report["cleared"] += 1
                if cfg.WATCHDOG_ENABLED and project.can_auto_restart:
                    watchdog.request_heal(
                        project.project_id, reason="orphaned after bot restart"
                    )
                    report["revived"] += 1
                continue
            token = float(project.config.get("start_token") or 0.0)
            stopped, _message = await terminate_by_pid(
                project.pid, pgid=project.pgid, expected_start=token
            )
            await projects.set_status(
                project.project_id,
                ProjectStatus.STOPPED if stopped else ProjectStatus.ERROR,
            )
            report["killed"] += 1 if stopped else 0
            if cfg.RESTART_ORPHANS_ON_BOOT and project.auto_restart:
                deploy_queue.submit(project.project_id, project.user_id, reason="boot")
        log.info("Orphan adoption: %s", report)
        return report

    def stats(self) -> Dict[str, Any]:
        """Manager-level diagnostics."""
        entries = self.all_running()
        return {
            "supervised": len(entries),
            "launches": self._launch_total,
            "crashes": self._crash_total,
            "total_uptime": round(sum(e.uptime for e in entries), 1),
            "subscribers": sum(e.capture.subscriber_count for e in entries),
        }


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 32 — DEPLOYMENT PIPELINE
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class DeployStep:
    """One stage of a deployment, with its own status and timing."""

    name: str
    label: str
    status: str = "pending"  # pending | running | done | failed | skipped
    detail: str = ""
    duration: float = 0.0

    @property
    def icon(self) -> str:
        """Status glyph."""
        return {
            "pending": "⚪",
            "running": "🔄",
            "done": "✅",
            "failed": "❌",
            "skipped": "⏭",
        }.get(self.status, "⚪")

    def render(self) -> str:
        """Render as one HTML progress line."""
        tail = f" — {esc(UI.truncate(self.detail, 60))}" if self.detail else ""
        timing = f" {UI.muted(f'({self.duration:.1f}s)')}" if self.duration else ""
        return f"{self.icon} {esc(self.label)}{tail}{timing}"


@dataclasses.dataclass(slots=True)
class DeployOutcome:
    """Aggregate result of a full deployment run."""

    ok: bool = False
    project_id: str = ""
    steps: List[DeployStep] = dataclasses.field(default_factory=list)
    message: str = ""
    pid: int = 0
    port: int = 0
    duration: float = 0.0
    detection: Optional[DetectionResult] = None

    def render(self) -> str:
        """Render the full pipeline report."""
        header = "✅ <b>Deployment complete</b>" if self.ok else "❌ <b>Deployment failed</b>"
        body = "\n".join(step.render() for step in self.steps)
        footer = [UI.RULE, UI.kv("Total time", UI.fmt_duration(self.duration))]
        if self.pid:
            footer.append(UI.kv("PID", code(str(self.pid))))
        if self.port:
            footer.append(UI.kv("Port", code(str(self.port))))
        if self.message:
            footer.append("")
            footer.append(self.message)
        return "\n".join([header, UI.RULE, body, *footer])


class DeploymentPipeline:
    """
    Orchestrates the ordered stages that turn files into a running process.

    The stages are: validate the project, detect the runtime, resolve and
    install dependencies, provision a virtual environment, then launch and
    verify.  Each stage reports progress through an optional callback so the
    user watches a live-updating message instead of a frozen spinner.

    Every stage is individually recoverable: a dependency failure does not
    prevent a launch attempt, because a project whose imports are already
    satisfied will start fine even if ``pip`` could not reach the index.
    """

    def __init__(self, manager: ProcessManager) -> None:
        self._manager = manager

    async def deploy(
        self,
        project: ProjectRecord,
        *,
        install_deps: bool = True,
        create_venv: Optional[bool] = None,
        force_detect: bool = False,
        on_progress: Optional[Callable[[List[DeployStep]], Awaitable[None]]] = None,
    ) -> DeployOutcome:
        """Run the full pipeline for *project* and return the outcome."""
        started = time.monotonic()
        steps = [
            DeployStep("validate", "Validating project"),
            DeployStep("detect", "Detecting runtime"),
            DeployStep("venv", "Preparing environment"),
            DeployStep("deps", "Installing dependencies"),
            DeployStep("launch", "Launching process"),
            DeployStep("verify", "Verifying startup"),
        ]
        outcome = DeployOutcome(project_id=project.project_id, steps=steps)
        index = {step.name: step for step in steps}

        async def advance(name: str, status: str, detail: str = "", spent: float = 0.0) -> None:
            """Update one step and notify the progress callback."""
            step = index[name]
            step.status = status
            step.detail = detail
            if spent:
                step.duration = round(spent, 2)
            if on_progress is not None:
                with contextlib.suppress(Exception):
                    await on_progress(steps)

        # ---------------------------------------------------- stage: validate
        mark = time.monotonic()
        await advance("validate", "running")
        if not await asyncio.to_thread(project.path.is_dir):
            await advance("validate", "failed", "directory missing")
            outcome.message = (
                "The project directory does not exist on disk. Re-upload your files."
            )
            outcome.duration = time.monotonic() - started
            return outcome
        file_total = await asyncio.to_thread(
            lambda: sum(1 for _ in project.path.rglob("*") if _.is_file())
        )
        if file_total == 0:
            await advance("validate", "failed", "no files")
            outcome.message = "This project has no files yet. Upload your code first."
            outcome.duration = time.monotonic() - started
            return outcome
        try:
            await quotas.check_deploy(project.user_id)
        except QuotaDenied as exc:
            await advance("validate", "failed", exc.dimension)
            outcome.message = exc.message
            outcome.duration = time.monotonic() - started
            return outcome
        await advance(
            "validate", "done", f"{file_total} file(s)", time.monotonic() - mark
        )

        # ------------------------------------------------------ stage: detect
        mark = time.monotonic()
        await advance("detect", "running")
        detection: Optional[DetectionResult] = None
        kind = RuntimeKind.parse(project.project_type)
        if force_detect or kind is RuntimeKind.UNKNOWN or not project.main_file:
            detection = await detector.detect(project.path)
            outcome.detection = detection
            if not detection.is_runnable:
                await advance("detect", "failed", detection.kind.value)
                outcome.message = (
                    "Could not work out how to run this project.\n\n"
                    + detection.render()
                    + "\n\nSet the runtime and entry file manually from the project menu."
                )
                outcome.duration = time.monotonic() - started
                await projects.set_status(project.project_id, ProjectStatus.ERROR)
                return outcome
            await projects.update_fields(
                project.project_id,
                project_type=detection.kind.value,
                main_file=detection.entry,
            )
            kind = detection.kind
            await advance(
                "detect",
                "done",
                f"{detection.kind.label} · {detection.entry}",
                time.monotonic() - mark,
            )
        else:
            await advance(
                "detect", "skipped", f"{kind.label} (already set)", time.monotonic() - mark
            )

        refreshed = await projects.get(project.project_id) or project

        # -------------------------------------------------------- stage: venv
        mark = time.monotonic()
        profile = RUNTIME_PROFILES[kind]
        want_venv = cfg.VENV_AUTO_CREATE if create_venv is None else create_venv
        if profile.supports_venv and want_venv:
            await advance("venv", "running")
            if await venvs.exists(refreshed):
                await advance("venv", "done", "existing venv", time.monotonic() - mark)
            else:
                ok, message = await venvs.create(refreshed)
                await advance(
                    "venv",
                    "done" if ok else "failed",
                    UI.truncate(message, 50),
                    time.monotonic() - mark,
                )
                if not ok:
                    log.warning(
                        "venv creation failed for %s; continuing with host python",
                        refreshed.project_id,
                    )
        else:
            await advance("venv", "skipped", "not applicable")

        refreshed = await projects.get(project.project_id) or refreshed

        # -------------------------------------------------------- stage: deps
        mark = time.monotonic()
        if install_deps and profile.supports_deps:
            await advance("deps", "running")
            plan = await resolver.plan(refreshed.path, kind)
            if plan.is_empty:
                await advance("deps", "skipped", "nothing to install")
            else:
                if kind is RuntimeKind.PYTHON and plan.inferred:
                    added, _path = await resolver.write_requirements(
                        refreshed.path, plan.inferred
                    )
                    if added:
                        log.info(
                            "Added %d inferred requirement(s) for %s",
                            added,
                            refreshed.project_id,
                        )

                async def relay(line: str) -> None:
                    """Surface installer output into the progress message."""
                    index["deps"].detail = UI.truncate(line, 48)
                    if on_progress is not None:
                        with contextlib.suppress(Exception):
                            await on_progress(steps)

                result = await installer.install(refreshed, plan, on_output=relay)
                await advance(
                    "deps",
                    "done" if result.ok else "failed",
                    f"{len(result.installed)} package(s)"
                    if result.ok
                    else f"exit {result.exit_code}",
                    time.monotonic() - mark,
                )
                if not result.ok:
                    log.warning(
                        "Dependency install failed for %s; attempting launch anyway",
                        refreshed.project_id,
                    )
        else:
            await advance("deps", "skipped", "disabled" if not install_deps else "n/a")

        # ------------------------------------------------------ stage: launch
        mark = time.monotonic()
        await advance("launch", "running")
        refreshed = await projects.get(project.project_id) or refreshed
        ok, message, entry = await self._manager.start(refreshed, detection=detection)
        await advance(
            "launch",
            "done" if ok else "failed",
            UI.truncate(message, 50),
            time.monotonic() - mark,
        )
        if not ok or entry is None:
            await advance("verify", "skipped", "launch failed")
            outcome.message = message
            outcome.duration = time.monotonic() - started
            await audit.record(
                refreshed.user_id,
                AUDIT_ACTIONS["DEPLOY_FAIL"],
                target=refreshed.project_id,
                detail=UI.truncate(message, 200),
                success=False,
            )
            return outcome

        # ------------------------------------------------------ stage: verify
        mark = time.monotonic()
        await advance("verify", "running")
        healthy, detail = await self._verify(refreshed, entry)
        await advance(
            "verify",
            "done" if healthy else "failed",
            UI.truncate(detail, 50),
            time.monotonic() - mark,
        )

        outcome.ok = True
        outcome.pid = entry.pid
        outcome.port = entry.port
        outcome.duration = time.monotonic() - started
        outcome.message = detail if healthy else f"⚠️ {detail}"
        await quotas.warn_if_near_limit(refreshed.user_id)
        return outcome

    async def _verify(
        self, project: ProjectRecord, entry: RunningProcess
    ) -> Tuple[bool, str]:
        """
        Confirm a freshly launched process is actually serving.

        Liveness is checked first, then the port (if one was allocated), then
        the optional HTTP health URL.  A process that is alive but not yet
        listening is reported as a warning rather than a failure, because slow
        frameworks routinely take several seconds to bind.
        """
        await asyncio.sleep(cfg.VERIFY_DELAY)
        if not entry.alive:
            return False, f"The process exited during verification (code {entry.exit_code})."

        if entry.port:
            deadline = time.monotonic() + cfg.PORT_WAIT_TIMEOUT
            while time.monotonic() < deadline:
                if await asyncio.to_thread(ports.is_listening, entry.port):
                    return True, f"Listening on port {entry.port}."
                if not entry.alive:
                    return False, "The process died before binding its port."
                await asyncio.sleep(0.4)
            return False, f"Still not listening on port {entry.port}; it may need longer."

        if project.health_url:
            ok, detail = await health.probe(project)
            return ok, detail

        errors = entry.capture.ring.counts().get("critical", 0)
        if errors:
            return False, f"{errors} critical log line(s) during startup."
        return True, "Process is alive and stable."


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 33 — DEPLOY QUEUE
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class DeployJob:
    """One queued deployment request."""

    project_id: str
    user_id: int
    reason: str = "manual"
    install_deps: bool = True
    force_detect: bool = False
    queued_at: float = dataclasses.field(default_factory=time.monotonic)
    attempts: int = 0

    @property
    def waited(self) -> float:
        """Seconds spent waiting in the queue."""
        return time.monotonic() - self.queued_at


class DeployQueue:
    """
    Serialises deployments so a burst cannot exhaust the host.

    A bounded queue plus a small worker pool means ten users pressing Deploy at
    once produces an orderly line rather than ten concurrent ``pip install``
    processes competing for CPU and network. Duplicate submissions for the same
    project collapse into one job.
    """

    def __init__(self, pipeline: DeploymentPipeline) -> None:
        self._pipeline = pipeline
        self._queue: "asyncio.Queue[DeployJob]" = asyncio.Queue(
            maxsize=cfg.DEPLOY_QUEUE_SIZE
        )
        self._workers: List[asyncio.Task] = []
        self._pending: Set[str] = set()
        self._active: Dict[str, DeployJob] = {}
        self._lock = threading.RLock()
        self._completed = 0
        self._failed = 0
        self._rejected = 0

    # -------------------------------------------------------------- lifecycle
    async def start(self) -> None:
        """Spawn the worker pool."""
        if self._workers:
            return
        for number in range(max(1, cfg.DEPLOY_WORKERS)):
            self._workers.append(
                asyncio.create_task(self._worker(number), name=f"deploy-worker-{number}")
            )
        log.info("Deploy queue started with %d worker(s)", len(self._workers))

    async def stop(self) -> None:
        """Cancel every worker and wait for them to unwind."""
        for task in self._workers:
            if not task.done():
                task.cancel()
        for task in self._workers:
            with contextlib.suppress(asyncio.CancelledError):
                await task
        self._workers.clear()

    # ----------------------------------------------------------- submission
    def submit(
        self,
        project_id: str,
        user_id: int,
        *,
        reason: str = "manual",
        install_deps: bool = True,
        force_detect: bool = False,
    ) -> Tuple[bool, str]:
        """
        Enqueue a deployment.

        Returns ``(accepted, message)``.  Rejection is always explained, never
        silent — the legacy build dropped over-capacity requests with no
        feedback, which users experienced as "the button does nothing".
        """
        key = str(project_id)
        with self._lock:
            if key in self._pending or key in self._active:
                return False, "A deployment for this project is already queued."
        job = DeployJob(
            project_id=key,
            user_id=int(user_id),
            reason=reason,
            install_deps=install_deps,
            force_detect=force_detect,
        )
        try:
            self._queue.put_nowait(job)
        except asyncio.QueueFull:
            self._rejected += 1
            return False, (
                f"The deployment queue is full ({cfg.DEPLOY_QUEUE_SIZE} waiting). "
                "Try again in a moment."
            )
        with self._lock:
            self._pending.add(key)
        position = self._queue.qsize()
        return True, (
            "Deploying now."
            if position <= len(self._workers)
            else f"Queued at position {position}."
        )

    async def _worker(self, number: int) -> None:
        """Worker loop: pull jobs and run the pipeline for each."""
        while True:
            job = await self._queue.get()
            with self._lock:
                self._pending.discard(job.project_id)
                self._active[job.project_id] = job
            try:
                await self._process(job)
            except asyncio.CancelledError:
                raise
            except Exception as exc:  # noqa: BLE001 - a bad job must not kill the pool
                self._failed += 1
                log.exception("Deploy worker %d crashed on %s: %s", number, job.project_id, exc)
            finally:
                with self._lock:
                    self._active.pop(job.project_id, None)
                self._queue.task_done()

    async def _process(self, job: DeployJob) -> None:
        """Run one job's pipeline and notify its owner of the result."""
        job.attempts += 1
        project = await projects.get(job.project_id)
        if project is None:
            log.info("Skipping deploy for vanished project %s", job.project_id)
            return
        await projects.set_status(job.project_id, ProjectStatus.QUEUED)
        await audit.record(
            job.user_id,
            AUDIT_ACTIONS["DEPLOY_START"],
            target=job.project_id,
            detail=f"{job.reason} (waited {job.waited:.1f}s)",
        )
        outcome = await self._pipeline.deploy(
            project,
            install_deps=job.install_deps,
            force_detect=job.force_detect,
        )
        if outcome.ok:
            self._completed += 1
        else:
            self._failed += 1
            await notifier.push(
                job.user_id,
                NOTIF_EVENTS["DEPLOY"],
                "Deployment failed",
                f"{project.title()} could not be deployed.\n\n{outcome.message}",
                level="error",
                project_id=job.project_id,
            )

    def position_of(self, project_id: str) -> int:
        """Return the queue position of a project, or ``0`` when not queued."""
        key = str(project_id)
        with self._lock:
            if key in self._active:
                return -1
            if key not in self._pending:
                return 0
        return max(1, self._queue.qsize())

    def stats(self) -> Dict[str, Any]:
        """Queue diagnostics."""
        with self._lock:
            active = list(self._active.keys())
            waiting = len(self._pending)
        return {
            "waiting": waiting,
            "capacity": cfg.DEPLOY_QUEUE_SIZE,
            "workers": len(self._workers),
            "active": active,
            "completed": self._completed,
            "failed": self._failed,
            "rejected": self._rejected,
        }


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 34 — WATCHDOG & AUTO-HEAL ENGINE
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class HealRequest:
    """A pending auto-heal task for one crashed project."""

    project_id: str
    reason: str = ""
    context: str = ""
    requested_at: float = dataclasses.field(default_factory=time.monotonic)
    attempts: int = 0
    next_attempt_at: float = 0.0

    def due(self) -> bool:
        """True when the backoff window has elapsed."""
        return time.monotonic() >= self.next_attempt_at


class Watchdog:
    """
    Keeps running projects running.

    Three duties, on independent cadences: liveness reconciliation (does the DB
    agree with the OS?), resource surveillance (is anything eating the box?),
    and auto-healing (can a crash be fixed automatically?).

    Auto-heal is deliberately conservative. It classifies the crash from the log
    tail, applies a *specific* remedy when it recognises the failure — install a
    missing module, free a bound port — and otherwise falls back to a plain
    restart with exponential backoff. It never loops forever: after
    :data:`cfg.AUTO_HEAL_MAX_ATTEMPTS` failures the project is suspended and the
    owner is told exactly what was tried.
    """

    def __init__(self, manager: ProcessManager, probe: ResourceProbe) -> None:
        self._manager = manager
        self._probe = probe
        self._heals: Dict[str, HealRequest] = {}
        self._lock = threading.RLock()
        self._tasks: List[asyncio.Task] = []
        self._running = False
        self._cycles = 0
        self._healed = 0
        self._suspended = 0
        self._last_cycle = 0.0
        self._alerted: Dict[str, float] = {}

    # -------------------------------------------------------------- lifecycle
    async def start(self) -> None:
        """Start every watchdog loop."""
        if self._running:
            return
        self._running = True
        self._tasks = [
            asyncio.create_task(self._liveness_loop(), name="watchdog-liveness"),
            asyncio.create_task(self._resource_loop(), name="watchdog-resources"),
            asyncio.create_task(self._heal_loop(), name="watchdog-heal"),
            asyncio.create_task(self._counter_reset_loop(), name="watchdog-counters"),
        ]
        log.info("Watchdog started (%d loops)", len(self._tasks))

    async def stop(self) -> None:
        """Stop every watchdog loop."""
        self._running = False
        for task in self._tasks:
            if not task.done():
                task.cancel()
        for task in self._tasks:
            with contextlib.suppress(asyncio.CancelledError):
                await task
        self._tasks.clear()

    @property
    def is_running(self) -> bool:
        """True while the watchdog loops are active."""
        return self._running and any(not t.done() for t in self._tasks)

    async def _guarded(self, name: str, interval: float, body: Callable[[], Awaitable[None]]) -> None:
        """
        Run *body* forever at *interval*, surviving any per-iteration failure.

        This wrapper is the reason the watchdog cannot die silently: a raised
        exception is logged and the loop continues, rather than terminating the
        task and leaving supervision permanently off (a real failure mode of the
        legacy monitor, which had no try/except inside its ``while True``).
        """
        while self._running:
            try:
                await asyncio.sleep(interval)
                if not self._running:
                    return
                await body()
            except asyncio.CancelledError:
                raise
            except Exception as exc:  # noqa: BLE001
                log.exception("Watchdog loop %s failed: %s", name, exc)
                await asyncio.sleep(min(interval, 5.0))

    async def _liveness_loop(self) -> None:
        """Reconcile database status against real process state."""
        await self._guarded("liveness", cfg.WATCHDOG_INTERVAL, self.check_liveness)

    async def _resource_loop(self) -> None:
        """Sample resources and raise alerts for runaway projects."""
        await self._guarded("resources", cfg.RESOURCE_SAMPLE_INTERVAL, self.check_resources)

    async def _heal_loop(self) -> None:
        """Process the auto-heal backlog."""
        await self._guarded("heal", cfg.HEAL_TICK_INTERVAL, self.process_heals)

    async def _counter_reset_loop(self) -> None:
        """Forgive restart counters for projects that have been stable."""
        await self._guarded(
            "counters", cfg.RESTART_COUNTER_RESET_SECONDS, self.reset_stable_counters
        )

    # ---------------------------------------------------------------- duties
    async def check_liveness(self) -> Dict[str, int]:
        """
        Verify that every project marked running actually is.

        Returns a small tally for the diagnostics screen.
        """
        self._cycles += 1
        self._last_cycle = time.time()
        tally = {"checked": 0, "dead": 0, "unsupervised": 0}

        for project in await projects.list_running():
            tally["checked"] += 1
            supervised = self._manager.get(project.project_id)
            if supervised is not None and supervised.alive:
                continue
            if supervised is not None:
                continue  # the reaper owns this transition
            if project.pid > 0 and await asyncio.to_thread(pid_alive, project.pid):
                tally["unsupervised"] += 1
                log.warning(
                    "Project %s runs as PID %s but is not supervised",
                    project.project_id,
                    project.pid,
                )
                continue
            tally["dead"] += 1
            await projects.set_status(project.project_id, ProjectStatus.CRASHED)
            await projects.record_crash(project.project_id, "watchdog found it dead")
            if project.can_auto_restart:
                self.request_heal(project.project_id, reason="watchdog liveness check")

        for project in await projects.list_healable():
            with self._lock:
                queued = project.project_id in self._heals
            if not queued and cfg.AUTO_HEAL_ENABLED:
                self.request_heal(project.project_id, reason="crashed project backlog")
        return tally

    async def check_resources(self) -> None:
        """Sample every supervised project and alert on sustained overuse."""
        samples = await self._manager.sample_all()
        for project_id, sample in samples.items():
            if not sample.is_valid:
                continue
            with contextlib.suppress(Exception):
                await db.aexecute(
                    """
                    INSERT INTO system_stats (
                        project_id, cpu_percent, memory_mb, threads, created_at
                    ) VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        project_id,
                        sample.cpu_percent,
                        sample.memory_mb,
                        sample.threads,
                        utc_now_iso(),
                    ),
                )
            breach = ""
            if sample.cpu_percent >= cfg.CPU_ALERT_PERCENT:
                breach = f"CPU at {sample.cpu_percent:.0f}%"
            elif sample.memory_mb >= cfg.MEM_ALERT_MB:
                breach = f"memory at {UI.fmt_mb(sample.memory_mb)}"
            if not breach:
                continue

            last = self._alerted.get(project_id, 0.0)
            if (time.monotonic() - last) < cfg.RESOURCE_ALERT_COOLDOWN:
                continue
            self._alerted[project_id] = time.monotonic()
            project = await projects.get(project_id)
            if project is None:
                continue
            await notifier.push(
                project.user_id,
                NOTIF_EVENTS["RESOURCE"],
                "High resource usage",
                f"{project.title()} is using heavy resources: {breach}.\n\n"
                + sample.render(),
                level="warning",
                project_id=project_id,
            )
            if cfg.RESOURCE_KILL_ENABLED and sample.memory_mb >= cfg.MEM_KILL_MB:
                log.error(
                    "Killing %s: memory %.0f MB exceeds hard cap %.0f MB",
                    project_id,
                    sample.memory_mb,
                    cfg.MEM_KILL_MB,
                )
                await self._manager.stop(project, reason="memory hard cap exceeded")
                await notifier.push(
                    project.user_id,
                    NOTIF_EVENTS["RESOURCE"],
                    "Project stopped: memory limit",
                    f"{project.title()} was stopped because it used "
                    f"{UI.fmt_mb(sample.memory_mb)}, above the "
                    f"{UI.fmt_mb(cfg.MEM_KILL_MB)} hard cap.",
                    level="critical",
                    project_id=project_id,
                )

    async def reset_stable_counters(self) -> int:
        """Zero the restart counter for projects that have run cleanly."""
        reset = 0
        for entry in self._manager.all_running():
            if entry.uptime < cfg.RESTART_COUNTER_RESET_SECONDS:
                continue
            project = await projects.get(entry.project_id)
            if project is not None and project.restart_count > 0:
                await projects.reset_restarts(entry.project_id)
                reset += 1
        return reset

    # ------------------------------------------------------------- auto-heal
    def request_heal(self, project_id: str, *, reason: str = "", context: str = "") -> None:
        """Queue an auto-heal attempt with exponential backoff."""
        if not cfg.AUTO_HEAL_ENABLED:
            return
        key = str(project_id)
        with self._lock:
            existing = self._heals.get(key)
            if existing is not None:
                existing.reason = reason or existing.reason
                if context:
                    existing.context = context
                return
            delay = cfg.RESTART_BACKOFF_BASE
            self._heals[key] = HealRequest(
                project_id=key,
                reason=reason,
                context=context,
                next_attempt_at=time.monotonic() + delay,
            )
        log.info("Heal queued for %s (%s)", key, reason)

    def cancel_heal(self, project_id: str) -> bool:
        """Remove a pending heal request."""
        with self._lock:
            return self._heals.pop(str(project_id), None) is not None

    async def process_heals(self) -> int:
        """Attempt every due heal request; returns the number attempted."""
        with self._lock:
            due = [request for request in self._heals.values() if request.due()]
        attempted = 0
        for request in due:
            attempted += 1
            await self._attempt_heal(request)
        return attempted

    async def _attempt_heal(self, request: HealRequest) -> None:
        """Diagnose and try to repair one crashed project."""
        request.attempts += 1
        project = await projects.get(request.project_id)
        if project is None:
            self.cancel_heal(request.project_id)
            return
        if self._manager.is_running(request.project_id):
            self.cancel_heal(request.project_id)
            return
        if not project.auto_heal and not project.auto_restart:
            self.cancel_heal(request.project_id)
            return

        if request.attempts > cfg.AUTO_HEAL_MAX_ATTEMPTS:
            await self._give_up(project, request)
            return

        context = request.context or "\n".join(
            await logs.disk_tail(project, cfg.HEAL_LOG_LINES)
        )
        diagnosis, remedy = self._diagnose(context)
        log.info(
            "Healing %s attempt %d/%d — %s",
            project.project_id,
            request.attempts,
            cfg.AUTO_HEAL_MAX_ATTEMPTS,
            diagnosis,
        )
        applied = await self._apply_remedy(project, remedy, context)

        await projects.bump_restarts(project.project_id)
        fresh = await projects.get(project.project_id) or project
        ok, message, _entry = await self._manager.start(fresh, restart_of="auto-heal")

        if ok:
            self._healed += 1
            self.cancel_heal(request.project_id)
            await audit.record(
                0,
                AUDIT_ACTIONS["AUTO_HEAL"],
                target=project.project_id,
                detail=f"{diagnosis}; remedy={applied}",
            )
            await notifier.push(
                project.user_id,
                NOTIF_EVENTS["HEAL"],
                "Project auto-recovered",
                f"{project.title()} was restarted automatically.\n"
                + UI.kv("Diagnosis", esc(diagnosis))
                + "\n"
                + UI.kv("Action", esc(applied))
                + "\n"
                + UI.kv("Attempt", f"{request.attempts}/{cfg.AUTO_HEAL_MAX_ATTEMPTS}"),
                level="success",
                project_id=project.project_id,
            )
            return

        delay = min(
            cfg.RESTART_BACKOFF_MAX,
            cfg.RESTART_BACKOFF_BASE * (2 ** (request.attempts - 1)),
        )
        with self._lock:
            pending = self._heals.get(request.project_id)
            if pending is not None:
                pending.next_attempt_at = time.monotonic() + delay
                pending.context = context
        log.warning(
            "Heal attempt %d for %s failed (%s); retrying in %.0fs",
            request.attempts,
            project.project_id,
            UI.truncate(message, 80),
            delay,
        )

    @staticmethod
    def _diagnose(context: str) -> Tuple[str, Tuple[str, str]]:
        """
        Classify a crash from its log tail.

        Returns ``(human_diagnosis, (remedy_kind, remedy_argument))``.  The
        patterns live in :data:`HEALABLE_PATTERNS` so an operator can extend
        recognition without touching this method.
        """
        if not context:
            return "no log output captured", ("restart", "")

        module = resolver.extract_missing_module(context)
        if module:
            return f"missing Python package '{module}'", ("pip", module)
        node_module = resolver.extract_missing_node_module(context)
        if node_module:
            return f"missing Node package '{node_module}'", ("npm", node_module)
        if re.search(r"(Address already in use|EADDRINUSE)", context, re.I):
            return "port already bound", ("port", "")
        if re.search(r"(No such file or directory|ENOENT)", context, re.I):
            return "a required file is missing", ("restart", "")
        if re.search(r"(MemoryError|Cannot allocate memory|OOM)", context, re.I):
            return "out of memory", ("wait", "")
        if re.search(r"(Connection refused|ECONNREFUSED|Temporary failure)", context, re.I):
            return "a dependency service was unreachable", ("wait", "")
        if re.search(r"(SyntaxError|IndentationError|SyntaxError:)", context):
            return "the source code has a syntax error", ("halt", "")
        if re.search(r"(Invalid token|Unauthorized|401|InvalidToken)", context, re.I):
            return "credentials were rejected", ("halt", "")
        for label, pattern in HEALABLE_PATTERNS.items():
            if re.search(pattern, context, re.I):
                return label, ("restart", "")
        return "cause not recognised", ("restart", "")

    async def _apply_remedy(
        self, project: ProjectRecord, remedy: Tuple[str, str], context: str
    ) -> str:
        """Apply the chosen remedy and describe what was done."""
        kind, argument = remedy
        if kind == "pip" and argument:
            result = await installer.install_single(project, argument)
            return (
                f"installed {argument}"
                if result.ok
                else f"could not install {argument}"
            )
        if kind == "npm" and argument:
            plan = DependencyPlan(kind=RuntimeKind.NODE, inferred=[argument])
            result = await installer.install(project, plan)
            return (
                f"installed {argument}"
                if result.ok
                else f"could not install {argument}"
            )
        if kind == "port":
            await ports.release_async(project.project_id)
            with contextlib.suppress(RuntimeError):
                new_port = await ports.allocate(project.project_id)
                return f"reassigned to port {new_port}"
            return "released the stale port reservation"
        if kind == "wait":
            await asyncio.sleep(cfg.HEAL_WAIT_DELAY)
            return "waited for transient conditions to clear"
        if kind == "halt":
            await projects.update_fields(
                project.project_id, auto_restart=False, status=ProjectStatus.ERROR.value
            )
            return "auto-restart disabled (needs a human fix)"
        return "restarted without changes"

    async def _give_up(self, project: ProjectRecord, request: HealRequest) -> None:
        """Suspend a project that cannot be healed and explain why."""
        self.cancel_heal(request.project_id)
        self._suspended += 1
        await projects.update_fields(
            project.project_id,
            status=ProjectStatus.SUSPENDED.value,
            auto_restart=False,
        )
        diagnosis, _remedy = self._diagnose(request.context)
        await audit.record(
            0,
            AUDIT_ACTIONS["WATCHDOG_SUSPEND"],
            target=project.project_id,
            detail=f"{request.attempts} failed heal attempts: {diagnosis}",
            success=False,
        )
        await notifier.push(
            project.user_id,
            NOTIF_EVENTS["CRASH"],
            "Project suspended",
            f"{project.title()} crashed repeatedly and has been suspended after "
            f"{request.attempts} recovery attempts.\n\n"
            + UI.kv("Last diagnosis", esc(diagnosis))
            + "\n\n"
            + UI.muted(
                "Fix the underlying problem, then start it manually. "
                "Auto-restart has been switched off to stop the loop."
            )
            + (
                f"\n\n{pre_block(UI.truncate(request.context, 800))}"
                if request.context
                else ""
            ),
            level="critical",
            project_id=project.project_id,
        )
        await notifier.push_owner(
            "Project suspended by watchdog",
            f"{esc(project.name)} (owner <code>{project.user_id}</code>) was "
            f"suspended after {request.attempts} failed heals: {esc(diagnosis)}",
            level="warning",
        )

    def stats(self) -> Dict[str, Any]:
        """Watchdog diagnostics for the admin panel."""
        with self._lock:
            pending = [
                {
                    "project_id": request.project_id,
                    "attempts": request.attempts,
                    "reason": request.reason,
                    "due_in": round(max(0.0, request.next_attempt_at - time.monotonic()), 1),
                }
                for request in self._heals.values()
            ]
        return {
            "enabled": cfg.WATCHDOG_ENABLED,
            "running": self.is_running,
            "cycles": self._cycles,
            "healed": self._healed,
            "suspended": self._suspended,
            "pending_heals": pending,
            "last_cycle": (
                datetime.datetime.fromtimestamp(
                    self._last_cycle, datetime.timezone.utc
                ).isoformat()
                if self._last_cycle
                else ""
            ),
            "interval": cfg.WATCHDOG_INTERVAL,
        }


# ══════════════════════════════════════════════════════════════════════════════
# GLOBAL SINGLETON WIRING FOR SECTIONS 28–34
# ══════════════════════════════════════════════════════════════════════════════

resources: ResourceProbe = ResourceProbe()
logs: LogStore = LogStore(db)
procs: ProcessManager = ProcessManager(logs, resources)
pipeline: DeploymentPipeline = DeploymentPipeline(procs)
deploy_queue: DeployQueue = DeployQueue(pipeline)
watchdog: Watchdog = Watchdog(procs, resources)


# ══ END OF CHUNK 5 ══ NEXT: SECTION 35 — HEALTH CHECKS & UPTIME REPORTING ══
# ══════════════════════════════════════════════════════════════════════════════
# ══ CHUNK 6 ══
# ══════════════════════════════════════════════════════════════════════════════
# Continues immediately after the global singleton wiring for Sections 28–34.
# Sections delivered in this chunk:
#   SECTION 35 — HEALTH CHECKS & UPTIME REPORTING
#   SECTION 36 — CRON EXPRESSIONS
#   SECTION 37 — SCHEDULED TASK ENGINE
#   SECTION 38 — BACKUP & RESTORE ENGINE
#   SECTION 39 — MAINTENANCE JOBS
# ══════════════════════════════════════════════════════════════════════════════


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 35 — HEALTH CHECKS & UPTIME REPORTING
# ══════════════════════════════════════════════════════════════════════════════
# Legacy bug fixes addressed here:
#   B10 — legacy health checks used a blocking `urllib.request.urlopen()` call
#         directly inside the async monitor loop.  A single unresponsive project
#         URL stalled every other check for the full socket timeout.  All
#         network I/O here runs in a worker thread with an explicit timeout.
#   B13 — legacy code alerted on every failed probe, so one flapping project
#         produced hundreds of identical messages.  Alerts now require
#         consecutive failures and respect a cooldown.
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class ProbeResult:
    """Outcome of one health probe."""

    ok: bool = False
    kind: str = "process"  # process | tcp | http
    status_code: int = 0
    latency_ms: float = 0.0
    detail: str = ""
    probed_at: float = dataclasses.field(default_factory=time.time)

    @property
    def icon(self) -> str:
        """Status glyph for the health panel."""
        if self.ok:
            return "🟢" if self.latency_ms < 1000 else "🟡"
        return "🔴"

    def render(self) -> str:
        """Render a one-line HTML summary."""
        latency = f" · {self.latency_ms:.0f} ms" if self.latency_ms else ""
        status = f" · HTTP {self.status_code}" if self.status_code else ""
        return f"{self.icon} {esc(self.detail)}{status}{latency}"

    def to_dict(self) -> Dict[str, Any]:
        """JSON-safe projection."""
        return dataclasses.asdict(self)


@dataclasses.dataclass(slots=True)
class UptimeReport:
    """Availability statistics for one project over a window."""

    project_id: str
    window_hours: int = 24
    probes: int = 0
    successes: int = 0
    failures: int = 0
    starts: int = 0
    crashes: int = 0
    stops: int = 0
    avg_latency_ms: float = 0.0
    worst_latency_ms: float = 0.0
    current_streak: int = 0
    longest_downtime: float = 0.0
    history: List[int] = dataclasses.field(default_factory=list)

    @property
    def availability(self) -> float:
        """Success ratio across the window, ``1.0`` when never probed."""
        if self.probes <= 0:
            return 1.0
        return self.successes / self.probes

    @property
    def grade(self) -> str:
        """Coarse letter grade for the availability figure."""
        value = self.availability
        if self.probes == 0:
            return "—"
        if value >= 0.999:
            return "A+"
        if value >= 0.99:
            return "A"
        if value >= 0.95:
            return "B"
        if value >= 0.90:
            return "C"
        if value >= 0.75:
            return "D"
        return "F"

    def render(self) -> str:
        """Render the full HTML availability panel."""
        lines = [
            UI.kv(
                "Availability",
                f"{UI.bar(self.availability, 12)} {UI.pct(self.availability)} "
                f"({self.grade})",
            ),
            UI.kv("Window", f"last {self.window_hours}h"),
            UI.kv("Probes", f"{self.successes} ok · {self.failures} failed"),
        ]
        if self.avg_latency_ms:
            lines.append(
                UI.kv(
                    "Latency",
                    f"avg {self.avg_latency_ms:.0f} ms · peak "
                    f"{self.worst_latency_ms:.0f} ms",
                )
            )
        lines.append(
            UI.kv("Events", f"▶ {self.starts} · ⏹ {self.stops} · 💥 {self.crashes}")
        )
        if self.longest_downtime:
            lines.append(
                UI.kv("Longest outage", UI.fmt_duration(self.longest_downtime))
            )
        if self.history:
            lines.append(UI.kv("Trend", UI.sparkline(self.history)))
        return "\n".join(lines)


class HealthMonitor:
    """
    Periodically verifies that running projects are genuinely serving traffic.

    Three probe types are layered from cheapest to most meaningful. A *process*
    probe only confirms the OS process exists. A *tcp* probe confirms something
    accepted a connection on the allocated port. An *http* probe fetches the
    project's declared health URL and checks the status code. The strongest
    available probe wins, so a project with a health URL is judged on real
    responses rather than mere liveness.

    All network work is dispatched to worker threads. This is deliberate: the
    legacy build blocked the event loop on every check, which meant one hung
    endpoint froze the entire bot for the socket timeout (legacy bug B10).
    """

    def __init__(self, manager: ProcessManager, database: "DatabaseManager") -> None:
        self._manager = manager
        self._db = database
        self._task: Optional[asyncio.Task] = None
        self._running = False
        self._streaks: Dict[str, int] = collections.defaultdict(int)
        self._alerted: Dict[str, float] = {}
        self._last: Dict[str, ProbeResult] = {}
        self._lock = threading.RLock()
        self._cycles = 0
        self._total_probes = 0

    # -------------------------------------------------------------- lifecycle
    async def start(self) -> None:
        """Start the periodic health-check loop."""
        if not cfg.HEALTH_CHECK_ENABLED:
            log.info("Health monitor disabled by configuration")
            return
        if self._running:
            return
        self._running = True
        self._task = asyncio.create_task(self._loop(), name="health-monitor")
        log.info("Health monitor started (interval %.0fs)", cfg.HEALTH_CHECK_INTERVAL)

    async def stop(self) -> None:
        """Stop the health-check loop."""
        self._running = False
        if self._task is not None and not self._task.done():
            self._task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await self._task
        self._task = None

    @property
    def is_running(self) -> bool:
        """True while the loop is active."""
        return self._running and self._task is not None and not self._task.done()

    async def _loop(self) -> None:
        """Probe every running project on a fixed cadence."""
        while self._running:
            try:
                await asyncio.sleep(cfg.HEALTH_CHECK_INTERVAL)
                if not self._running:
                    return
                await self.sweep()
            except asyncio.CancelledError:
                raise
            except Exception as exc:  # noqa: BLE001 - the loop must survive
                log.exception("Health sweep failed: %s", exc)
                await asyncio.sleep(5.0)

    async def sweep(self) -> Dict[str, ProbeResult]:
        """
        Probe every supervised project once.

        Probes run concurrently with a bounded gather so a hundred projects do
        not open a hundred sockets simultaneously.
        """
        self._cycles += 1
        entries = self._manager.all_running()
        if not entries:
            return {}

        semaphore = asyncio.Semaphore(cfg.HEALTH_CONCURRENCY)
        results: Dict[str, ProbeResult] = {}

        async def run_one(project_id: str) -> None:
            """Probe a single project under the concurrency limit."""
            async with semaphore:
                project = await projects.get(project_id)
                if project is None:
                    return
                result = await self.probe_full(project)
                results[project_id] = result
                await self._handle(project, result)

        await asyncio.gather(
            *(run_one(entry.project_id) for entry in entries),
            return_exceptions=True,
        )
        return results

    # ----------------------------------------------------------------- probes
    async def probe(self, project: ProjectRecord) -> Tuple[bool, str]:
        """
        Convenience wrapper returning ``(ok, detail)``.

        Used by the deployment pipeline's verification stage.
        """
        result = await self.probe_full(project)
        return result.ok, result.detail

    async def probe_full(self, project: ProjectRecord) -> ProbeResult:
        """Run the strongest applicable probe for *project*."""
        entry = self._manager.get(project.project_id)
        if entry is None or not entry.alive:
            if project.pid > 0 and await asyncio.to_thread(pid_alive, project.pid):
                result = ProbeResult(
                    ok=True,
                    kind="process",
                    detail="Process alive but not supervised by this bot.",
                )
            else:
                result = ProbeResult(
                    ok=False, kind="process", detail="No live process found."
                )
            self._remember(project.project_id, result)
            return result

        if project.health_url:
            result = await self._http_probe(project.health_url)
        elif entry.port:
            result = await self._tcp_probe(entry.port)
        else:
            result = ProbeResult(
                ok=True,
                kind="process",
                detail=f"Process alive (PID {entry.pid}).",
            )

        self._remember(project.project_id, result)
        await self._record(project, result)
        return result

    async def _tcp_probe(self, port: int, host: str = "127.0.0.1") -> ProbeResult:
        """Confirm that something is accepting connections on *port*."""
        started = time.monotonic()
        listening = await asyncio.to_thread(
            ports.is_listening, port, host, cfg.HEALTH_TCP_TIMEOUT
        )
        latency = (time.monotonic() - started) * 1000.0
        return ProbeResult(
            ok=listening,
            kind="tcp",
            latency_ms=round(latency, 1),
            detail=(
                f"Accepting connections on port {port}."
                if listening
                else f"Nothing listening on port {port}."
            ),
        )

    async def _http_probe(self, url: str) -> ProbeResult:
        """
        Fetch a health URL and grade the response.

        Only ``http``/``https`` on loopback or the configured allowlist are
        permitted, so a project cannot turn the bot into an outbound scanner by
        setting its health URL to an arbitrary internal address.
        """
        cleaned = (url or "").strip()
        if not cleaned:
            return ProbeResult(ok=False, kind="http", detail="No health URL set.")
        ok, reason = self._validate_url(cleaned)
        if not ok:
            return ProbeResult(ok=False, kind="http", detail=reason)

        started = time.monotonic()
        status, body, error = await asyncio.to_thread(
            self._fetch_blocking, cleaned, cfg.HEALTH_HTTP_TIMEOUT
        )
        latency = (time.monotonic() - started) * 1000.0

        if error:
            return ProbeResult(
                ok=False,
                kind="http",
                latency_ms=round(latency, 1),
                detail=UI.truncate(error, 120),
            )
        healthy = 200 <= status < 400
        return ProbeResult(
            ok=healthy,
            kind="http",
            status_code=status,
            latency_ms=round(latency, 1),
            detail=(
                f"Health endpoint returned {status}."
                if healthy
                else f"Health endpoint returned {status}: {UI.truncate(body, 80)}"
            ),
        )

    @staticmethod
    def _validate_url(url: str) -> Tuple[bool, str]:
        """Return whether a health URL is safe for the bot to fetch."""
        try:
            parsed = urllib.parse.urlparse(url)
        except ValueError:
            return False, "Health URL could not be parsed."
        if parsed.scheme not in {"http", "https"}:
            return False, "Only http and https health URLs are supported."
        host = (parsed.hostname or "").lower()
        if not host:
            return False, "Health URL has no host."
        if host in {"localhost", "127.0.0.1", "::1", "0.0.0.0"}:
            return True, ""
        if host in cfg.HEALTH_URL_ALLOWLIST:
            return True, ""
        return False, (
            "Health URLs must point at this host (localhost) or an "
            "operator-approved domain."
        )

    @staticmethod
    def _fetch_blocking(url: str, timeout: float) -> Tuple[int, str, str]:
        """
        Blocking HTTP GET.

        Returns ``(status_code, body_excerpt, error_message)``.  A non-2xx
        response is *not* an error here — it is a status the caller grades.
        """
        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": f"RuhiHosting/{cfg.VERSION} health-check",
                "Accept": "*/*",
                "Connection": "close",
            },
            method="GET",
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                payload = response.read(cfg.HEALTH_BODY_MAX_BYTES)
                return (
                    int(response.status),
                    payload.decode("utf-8", "replace").strip(),
                    "",
                )
        except urllib.error.HTTPError as exc:
            body = ""
            with contextlib.suppress(Exception):
                body = exc.read(cfg.HEALTH_BODY_MAX_BYTES).decode("utf-8", "replace")
            return int(exc.code), body.strip(), ""
        except urllib.error.URLError as exc:
            return 0, "", f"Connection failed: {exc.reason}"
        except socket.timeout:
            return 0, "", f"Timed out after {timeout:.0f}s."
        except (OSError, ValueError) as exc:
            return 0, "", f"Probe error: {exc}"

    # -------------------------------------------------------------- reactions
    def _remember(self, project_id: str, result: ProbeResult) -> None:
        """Track the latest result and the consecutive-failure streak."""
        with self._lock:
            self._last[project_id] = result
            self._total_probes += 1
            if result.ok:
                self._streaks[project_id] = 0
            else:
                self._streaks[project_id] += 1

    def last_result(self, project_id: str) -> Optional[ProbeResult]:
        """Return the most recent probe result for a project."""
        with self._lock:
            return self._last.get(str(project_id))

    def failure_streak(self, project_id: str) -> int:
        """Return the current consecutive-failure count."""
        with self._lock:
            return self._streaks.get(str(project_id), 0)

    async def _handle(self, project: ProjectRecord, result: ProbeResult) -> None:
        """
        Act on a probe result.

        Nothing happens until a project has failed :data:`cfg.HEALTH_FAIL_THRESHOLD`
        consecutive probes. This debounce is what stops a project that is merely
        slow to bind from generating an alert storm (legacy bug B13).
        """
        if result.ok:
            return
        streak = self.failure_streak(project.project_id)
        if streak < cfg.HEALTH_FAIL_THRESHOLD:
            return

        last_alert = self._alerted.get(project.project_id, 0.0)
        if (time.monotonic() - last_alert) < cfg.HEALTH_ALERT_COOLDOWN:
            return
        self._alerted[project.project_id] = time.monotonic()

        await self._event(project, "unhealthy", result.detail)
        await notifier.push(
            project.user_id,
            NOTIF_EVENTS["HEALTH"],
            "Health check failing",
            f"{project.title()} has failed {streak} consecutive health checks.\n\n"
            + UI.kv("Probe", result.kind)
            + "\n"
            + UI.kv("Detail", esc(UI.truncate(result.detail, 100))),
            level="warning",
            project_id=project.project_id,
        )

        if cfg.HEALTH_AUTO_RESTART and streak >= cfg.HEALTH_RESTART_THRESHOLD:
            if not project.can_auto_restart:
                return
            log.warning(
                "Restarting %s after %d failed health checks",
                project.project_id,
                streak,
            )
            with self._lock:
                self._streaks[project.project_id] = 0
            ok, message, _entry = await self._manager.restart(
                project, reason=f"health check failed {streak}x"
            )
            await audit.record(
                0,
                AUDIT_ACTIONS["HEALTH_RESTART"],
                target=project.project_id,
                detail=f"{streak} failures: {UI.truncate(result.detail, 120)}",
                success=ok,
            )
            await notifier.push(
                project.user_id,
                NOTIF_EVENTS["HEAL"],
                "Restarted by health monitor",
                f"{project.title()} stopped responding and was restarted.\n\n"
                + UI.kv("Result", esc(UI.truncate(message, 100))),
                level="info" if ok else "error",
                project_id=project.project_id,
            )

    async def _record(self, project: ProjectRecord, result: ProbeResult) -> None:
        """Persist a probe result for the availability report."""
        with contextlib.suppress(Exception):
            await self._db.aexecute(
                """
                INSERT INTO health_probes (
                    project_id, probe_kind, ok, status_code, latency_ms,
                    detail, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    project.project_id,
                    result.kind,
                    1 if result.ok else 0,
                    int(result.status_code),
                    round(result.latency_ms, 1),
                    UI.truncate(result.detail, 400),
                    utc_now_iso(),
                ),
            )

    async def _event(self, project: ProjectRecord, event: str, detail: str) -> None:
        """Append an uptime event row."""
        with contextlib.suppress(Exception):
            await self._db.aexecute(
                """
                INSERT INTO uptime_events (project_id, event, detail, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (project.project_id, event, detail[:400], utc_now_iso()),
            )

    # ---------------------------------------------------------------- reports
    async def uptime_report(
        self, project_id: str, *, hours: int = 24
    ) -> UptimeReport:
        """Compute an availability report for one project."""
        window = max(1, int(hours))
        cutoff = (
            datetime.datetime.now(datetime.timezone.utc)
            - datetime.timedelta(hours=window)
        ).isoformat()
        report = UptimeReport(project_id=str(project_id), window_hours=window)

        row = await self._db.afetchone(
            """
            SELECT COUNT(*)                       AS total,
                   COALESCE(SUM(ok), 0)           AS passed,
                   COALESCE(AVG(latency_ms), 0.0) AS avg_ms,
                   COALESCE(MAX(latency_ms), 0.0) AS max_ms
              FROM health_probes
             WHERE project_id = ? AND created_at >= ?
            """,
            (str(project_id), cutoff),
        )
        if row is not None:
            report.probes = int(row["total"] or 0)
            report.successes = int(row["passed"] or 0)
            report.failures = max(0, report.probes - report.successes)
            report.avg_latency_ms = round(float(row["avg_ms"] or 0.0), 1)
            report.worst_latency_ms = round(float(row["max_ms"] or 0.0), 1)

        for event_row in await self._db.afetchall(
            """
            SELECT event, COUNT(*) AS n FROM uptime_events
             WHERE project_id = ? AND created_at >= ?
             GROUP BY event
            """,
            (str(project_id), cutoff),
        ):
            name = str(event_row["event"])
            count = int(event_row["n"])
            if name == "start":
                report.starts = count
            elif name == "crash":
                report.crashes = count
            elif name == "stop":
                report.stops = count

        report.current_streak = self.failure_streak(project_id)
        report.history = await self._probe_histogram(project_id, cutoff, buckets=16)
        report.longest_downtime = await self._longest_gap(project_id, cutoff)
        return report

    async def _probe_histogram(
        self, project_id: str, cutoff: str, *, buckets: int = 16
    ) -> List[int]:
        """Bucket probe successes into a small series for the sparkline."""
        rows = await self._db.afetchall(
            """
            SELECT ok, created_at FROM health_probes
             WHERE project_id = ? AND created_at >= ?
             ORDER BY id ASC
            """,
            (str(project_id), cutoff),
        )
        if not rows:
            return []
        total = len(rows)
        size = max(1, total // max(1, buckets))
        series: List[int] = []
        for index in range(0, total, size):
            window = rows[index : index + size]
            passed = sum(1 for row in window if int(row["ok"]))
            series.append(round(passed / len(window) * 100))
        return series[-buckets:]

    async def _longest_gap(self, project_id: str, cutoff: str) -> float:
        """
        Return the longest continuous downtime in seconds.

        Downtime is measured between a ``crash`` (or first failing probe) and
        the next ``start`` event.
        """
        rows = await self._db.afetchall(
            """
            SELECT event, created_at FROM uptime_events
             WHERE project_id = ? AND created_at >= ?
               AND event IN ('start', 'crash', 'stop')
             ORDER BY created_at ASC
            """,
            (str(project_id), cutoff),
        )
        longest = 0.0
        down_since: Optional[datetime.datetime] = None
        for row in rows:
            try:
                stamp = datetime.datetime.fromisoformat(str(row["created_at"]))
            except ValueError:
                continue
            if stamp.tzinfo is None:
                stamp = stamp.replace(tzinfo=datetime.timezone.utc)
            event = str(row["event"])
            if event in {"crash", "stop"} and down_since is None:
                down_since = stamp
            elif event == "start" and down_since is not None:
                longest = max(longest, (stamp - down_since).total_seconds())
                down_since = None
        if down_since is not None:
            longest = max(
                longest,
                (
                    datetime.datetime.now(datetime.timezone.utc) - down_since
                ).total_seconds(),
            )
        return round(longest, 1)

    async def fleet_report(self, *, hours: int = 24) -> Dict[str, Any]:
        """Aggregate availability across every project, for the admin panel."""
        cutoff = (
            datetime.datetime.now(datetime.timezone.utc)
            - datetime.timedelta(hours=max(1, int(hours)))
        ).isoformat()
        row = await self._db.afetchone(
            """
            SELECT COUNT(*)                 AS total,
                   COALESCE(SUM(ok), 0)     AS passed,
                   COALESCE(AVG(latency_ms), 0.0) AS avg_ms
              FROM health_probes
             WHERE created_at >= ?
            """,
            (cutoff,),
        )
        total = int(row["total"] or 0) if row else 0
        passed = int(row["passed"] or 0) if row else 0
        worst = await self._db.afetchall(
            """
            SELECT project_id,
                   COUNT(*) AS total,
                   COALESCE(SUM(ok), 0) AS passed
              FROM health_probes
             WHERE created_at >= ?
             GROUP BY project_id
            HAVING total >= 3
             ORDER BY (CAST(passed AS REAL) / total) ASC
             LIMIT 5
            """,
            (cutoff,),
        )
        return {
            "window_hours": hours,
            "probes": total,
            "availability": round(passed / total, 4) if total else 1.0,
            "avg_latency_ms": round(float(row["avg_ms"] or 0.0), 1) if row else 0.0,
            "monitored": len(self._manager.all_running()),
            "cycles": self._cycles,
            "worst": [
                {
                    "project_id": str(item["project_id"]),
                    "availability": round(
                        int(item["passed"]) / max(1, int(item["total"])), 4
                    ),
                }
                for item in worst
            ],
        }

    async def set_health_url(
        self, project: ProjectRecord, url: str
    ) -> Tuple[bool, str]:
        """Validate and store a project's health-check URL."""
        cleaned = (url or "").strip()
        if not cleaned:
            await projects.update_fields(project.project_id, health_url="")
            return True, "Health URL cleared; falling back to port checks."
        ok, reason = self._validate_url(cleaned)
        if not ok:
            return False, reason
        await projects.update_fields(project.project_id, health_url=cleaned)
        result = await self._http_probe(cleaned)
        return True, (
            f"Health URL saved. Test probe: {result.detail}"
            if result.ok
            else f"Health URL saved, but the test probe failed: {result.detail}"
        )

    def stats(self) -> Dict[str, Any]:
        """Monitor diagnostics."""
        with self._lock:
            failing = {
                pid: streak for pid, streak in self._streaks.items() if streak > 0
            }
        return {
            "enabled": cfg.HEALTH_CHECK_ENABLED,
            "running": self.is_running,
            "interval": cfg.HEALTH_CHECK_INTERVAL,
            "cycles": self._cycles,
            "probes": self._total_probes,
            "failing": failing,
        }


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 36 — CRON EXPRESSIONS
# ══════════════════════════════════════════════════════════════════════════════


class CronError(ValueError):
    """Raised when a cron expression cannot be parsed."""


@dataclasses.dataclass(slots=True)
class CronExpression:
    """
    A parsed five-field cron expression.

    Fields are minute, hour, day-of-month, month and day-of-week. Supported
    syntax covers ``*``, ``*/n``, ``a-b``, ``a-b/n``, comma lists and the usual
    named aliases (``@hourly``, ``@daily``, ``@weekly``, ``@monthly``).

    Each field is expanded to an explicit set at parse time, which makes
    :meth:`matches` a constant-time membership test and keeps :meth:`next_after`
    a simple forward scan. That is far easier to reason about — and to test —
    than incremental field arithmetic.
    """

    minutes: FrozenSet[int]
    hours: FrozenSet[int]
    days: FrozenSet[int]
    months: FrozenSet[int]
    weekdays: FrozenSet[int]
    source: str = ""

    _ALIASES: ClassVar[Dict[str, str]] = {
        "@yearly": "0 0 1 1 *",
        "@annually": "0 0 1 1 *",
        "@monthly": "0 0 1 * *",
        "@weekly": "0 0 * * 0",
        "@daily": "0 0 * * *",
        "@midnight": "0 0 * * *",
        "@hourly": "0 * * * *",
    }
    _MONTH_NAMES: ClassVar[Dict[str, int]] = {
        name: index
        for index, name in enumerate(
            ("jan", "feb", "mar", "apr", "may", "jun",
             "jul", "aug", "sep", "oct", "nov", "dec"),
            start=1,
        )
    }
    _DAY_NAMES: ClassVar[Dict[str, int]] = {
        name: index
        for index, name in enumerate(
            ("sun", "mon", "tue", "wed", "thu", "fri", "sat"), start=0
        )
    }

    # ------------------------------------------------------------------ parse
    @classmethod
    def parse(cls, expression: str) -> "CronExpression":
        """Parse *expression* into a :class:`CronExpression`."""
        raw = (expression or "").strip().lower()
        if not raw:
            raise CronError("Cron expression is empty.")
        if raw in cls._ALIASES:
            raw = cls._ALIASES[raw]
        parts = raw.split()
        if len(parts) != 5:
            raise CronError(
                f"Expected 5 fields (minute hour day month weekday), got {len(parts)}."
            )
        return cls(
            minutes=cls._field(parts[0], 0, 59, "minute"),
            hours=cls._field(parts[1], 0, 23, "hour"),
            days=cls._field(parts[2], 1, 31, "day"),
            months=cls._field(parts[3], 1, 12, "month", names=cls._MONTH_NAMES),
            weekdays=cls._field(parts[4], 0, 6, "weekday", names=cls._DAY_NAMES),
            source=" ".join(parts),
        )

    @classmethod
    def _field(
        cls,
        token: str,
        low: int,
        high: int,
        label: str,
        *,
        names: Optional[Mapping[str, int]] = None,
    ) -> FrozenSet[int]:
        """Expand one cron field into the set of values it matches."""
        values: Set[int] = set()
        for chunk in token.split(","):
            piece = chunk.strip()
            if not piece:
                raise CronError(f"Empty {label} field element.")
            step = 1
            if "/" in piece:
                piece, _, step_text = piece.partition("/")
                if not step_text.isdigit() or int(step_text) < 1:
                    raise CronError(f"Invalid step in {label} field: {step_text!r}")
                step = int(step_text)
                piece = piece.strip() or "*"
            if piece == "*":
                start, stop = low, high
            elif "-" in piece.lstrip("-"):
                start_text, _, stop_text = piece.partition("-")
                start = cls._value(start_text, low, high, label, names)
                stop = cls._value(stop_text, low, high, label, names)
                if start > stop:
                    raise CronError(
                        f"Reversed range in {label} field: {piece!r}"
                    )
            else:
                start = stop = cls._value(piece, low, high, label, names)
            values.update(range(start, stop + 1, step))
        if not values:
            raise CronError(f"{label.capitalize()} field matches nothing.")
        # Cron treats 7 as Sunday.
        if label == "weekday" and 7 in values:
            values.discard(7)
            values.add(0)
        return frozenset(values)

    @staticmethod
    def _value(
        token: str,
        low: int,
        high: int,
        label: str,
        names: Optional[Mapping[str, int]],
    ) -> int:
        """Resolve a single numeric or named cron value."""
        text = token.strip()
        if names is not None and text[:3] in names:
            return names[text[:3]]
        if not text.isdigit():
            raise CronError(f"Invalid {label} value: {token!r}")
        value = int(text)
        if not low <= value <= high:
            raise CronError(
                f"{label.capitalize()} value {value} outside {low}-{high}."
            )
        return value

    @classmethod
    def validate(cls, expression: str) -> Tuple[bool, str]:
        """Return ``(ok, message)`` without raising."""
        try:
            parsed = cls.parse(expression)
        except CronError as exc:
            return False, str(exc)
        return True, f"Valid: {parsed.describe()}"

    # ------------------------------------------------------------------ match
    def matches(self, moment: datetime.datetime) -> bool:
        """
        Return whether *moment* satisfies this expression.

        Standard cron semantics apply: when both day-of-month and day-of-week
        are restricted, either matching is sufficient.
        """
        if moment.minute not in self.minutes:
            return False
        if moment.hour not in self.hours:
            return False
        if moment.month not in self.months:
            return False

        weekday = (moment.weekday() + 1) % 7  # Monday=0 → Sunday=0
        day_restricted = len(self.days) < 31
        weekday_restricted = len(self.weekdays) < 7
        day_ok = moment.day in self.days
        weekday_ok = weekday in self.weekdays

        if day_restricted and weekday_restricted:
            return day_ok or weekday_ok
        if day_restricted:
            return day_ok
        if weekday_restricted:
            return weekday_ok
        return True

    def next_after(
        self, moment: Optional[datetime.datetime] = None
    ) -> Optional[datetime.datetime]:
        """
        Return the next matching minute strictly after *moment*.

        Scans forward minute by minute, capped at
        :data:`cfg.CRON_SEARCH_LIMIT_MINUTES` so an impossible expression such
        as ``0 0 30 2 *`` returns ``None`` instead of spinning.
        """
        start = moment or datetime.datetime.now(datetime.timezone.utc)
        if start.tzinfo is None:
            start = start.replace(tzinfo=datetime.timezone.utc)
        cursor = (start + datetime.timedelta(minutes=1)).replace(
            second=0, microsecond=0
        )
        for _ in range(cfg.CRON_SEARCH_LIMIT_MINUTES):
            if self.matches(cursor):
                return cursor
            cursor += datetime.timedelta(minutes=1)
        return None

    def describe(self) -> str:
        """Render a short human description of the schedule."""
        for alias, expression in self._ALIASES.items():
            if expression == self.source:
                return alias.lstrip("@")
        if self.source.startswith("0 * * * *"):
            return "hourly on the hour"
        if len(self.minutes) == 1 and len(self.hours) == 1:
            minute = next(iter(self.minutes))
            hour = next(iter(self.hours))
            when = f"at {hour:02d}:{minute:02d} UTC"
            if len(self.weekdays) < 7:
                names = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
                days = ", ".join(names[d] for d in sorted(self.weekdays))
                return f"{when} on {days}"
            if len(self.days) < 31:
                days = ", ".join(str(d) for d in sorted(self.days))
                return f"{when} on day {days} of the month"
            return f"daily {when}"
        if len(self.minutes) > 1 and len(self.hours) == 24:
            gaps = sorted(self.minutes)
            if len(gaps) > 1:
                step = gaps[1] - gaps[0]
                if all(b - a == step for a, b in zip(gaps, gaps[1:])):
                    return f"every {step} minutes"
        return f"cron: {self.source}"


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 37 — SCHEDULED TASK ENGINE
# ══════════════════════════════════════════════════════════════════════════════


class TaskType(str, enum.Enum):
    """
    Actions a scheduled task may perform.

    This is a closed set by design. A scheduler that could run arbitrary shell
    strings on a timer would be an unattended privilege-escalation path, so
    every task maps to a specific, already-authorised bot operation.
    """

    RESTART = "restart"
    START = "start"
    STOP = "stop"
    DEPLOY = "deploy"
    BACKUP = "backup"
    CLEAR_LOGS = "clear_logs"
    HEALTH_REPORT = "health_report"
    DEPS_UPDATE = "deps_update"

    @property
    def label(self) -> str:
        """Human-readable action name."""
        return {
            TaskType.RESTART: "Restart project",
            TaskType.START: "Start project",
            TaskType.STOP: "Stop project",
            TaskType.DEPLOY: "Full redeploy",
            TaskType.BACKUP: "Create backup",
            TaskType.CLEAR_LOGS: "Clear logs",
            TaskType.HEALTH_REPORT: "Send health report",
            TaskType.DEPS_UPDATE: "Reinstall dependencies",
        }[self]

    @property
    def icon(self) -> str:
        """Emoji for the schedule list."""
        return {
            TaskType.RESTART: "🔄",
            TaskType.START: "▶️",
            TaskType.STOP: "⏹",
            TaskType.DEPLOY: "🚀",
            TaskType.BACKUP: "💾",
            TaskType.CLEAR_LOGS: "🧹",
            TaskType.HEALTH_REPORT: "📊",
            TaskType.DEPS_UPDATE: "📦",
        }[self]

    @classmethod
    def parse(cls, raw: object) -> Optional["TaskType"]:
        """Coerce a stored string into a member, or ``None``."""
        token = str(raw or "").strip().lower()
        for member in cls:
            if member.value == token:
                return member
        return None


@dataclasses.dataclass(slots=True)
class ScheduledTask:
    """One persisted scheduled task."""

    task_id: int
    project_id: str
    user_id: int
    task_type: TaskType
    schedule: str
    enabled: bool = True
    last_run: str = ""
    next_run: str = ""
    run_count: int = 0
    fail_count: int = 0
    last_result: str = ""
    created_at: str = ""

    @property
    def cron(self) -> Optional[CronExpression]:
        """Parsed cron expression, or ``None`` when invalid."""
        with contextlib.suppress(CronError):
            return CronExpression.parse(self.schedule)
        return None

    @property
    def status_icon(self) -> str:
        """Glyph reflecting enablement and recent failures."""
        if not self.enabled:
            return "⏸"
        if self.fail_count and self.fail_count >= cfg.SCHEDULE_FAIL_DISABLE:
            return "⚠️"
        return "✅"

    def render(self, *, tz: str = "UTC") -> str:
        """Render this task as an HTML block."""
        expression = self.cron
        description = expression.describe() if expression else "invalid schedule"
        lines = [
            f"{self.status_icon} {self.task_type.icon} <b>{esc(self.task_type.label)}</b>",
            UI.kv("Schedule", f"{code(self.schedule)} — {esc(description)}"),
        ]
        if self.next_run:
            lines.append(UI.kv("Next run", UI.fmt_ts(self.next_run, tz=tz)))
        if self.last_run:
            lines.append(UI.kv("Last run", UI.fmt_ts(self.last_run, tz=tz)))
        lines.append(
            UI.kv("History", f"{self.run_count} run(s) · {self.fail_count} failed")
        )
        if self.last_result:
            lines.append(UI.kv("Result", esc(UI.truncate(self.last_result, 70))))
        return "\n".join(lines)

    @classmethod
    def from_row(cls, row: Optional[Mapping[str, Any]]) -> Optional["ScheduledTask"]:
        """Build a task from a database row."""
        if row is None:
            return None
        kind = TaskType.parse(row["task_type"])
        if kind is None:
            return None
        return cls(
            task_id=int(row["id"]),
            project_id=str(row["project_id"] or ""),
            user_id=int(row["user_id"] or 0),
            task_type=kind,
            schedule=str(row["schedule"] or ""),
            enabled=bool(row["enabled"]),
            last_run=str(row["last_run"] or ""),
            next_run=str(row["next_run"] or ""),
            run_count=int(row["run_count"] or 0),
            fail_count=int(row["fail_count"] or 0),
            last_result=str(row["last_result"] or ""),
            created_at=str(row["created_at"] or ""),
        )


class Scheduler:
    """
    Runs project maintenance tasks on cron schedules.

    The loop wakes every :data:`cfg.SCHEDULE_TICK_INTERVAL` seconds and executes
    tasks whose stored ``next_run`` has passed. Storing the next run time in the
    database rather than recomputing it from "now" on every tick means a task
    cannot be silently skipped when the bot is briefly down, and cannot fire
    twice if a tick runs long.

    Tasks that fail repeatedly are disabled automatically and the owner is told,
    rather than being retried forever against a broken project.
    """

    def __init__(self, database: "DatabaseManager", manager: ProcessManager) -> None:
        self._db = database
        self._manager = manager
        self._task: Optional[asyncio.Task] = None
        self._running = False
        self._executing: Set[int] = set()
        self._lock = threading.RLock()
        self._ticks = 0
        self._executed = 0
        self._failures = 0

    # -------------------------------------------------------------- lifecycle
    async def start(self) -> None:
        """Start the scheduler loop and backfill any missing ``next_run``."""
        if not cfg.SCHEDULER_ENABLED:
            log.info("Scheduler disabled by configuration")
            return
        if self._running:
            return
        await self._backfill()
        self._running = True
        self._task = asyncio.create_task(self._loop(), name="scheduler")
        log.info("Scheduler started (tick %.0fs)", cfg.SCHEDULE_TICK_INTERVAL)

    async def stop(self) -> None:
        """Stop the scheduler loop."""
        self._running = False
        if self._task is not None and not self._task.done():
            self._task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await self._task
        self._task = None

    @property
    def is_running(self) -> bool:
        """True while the loop is active."""
        return self._running and self._task is not None and not self._task.done()

    async def _loop(self) -> None:
        """Execute due tasks on a fixed cadence."""
        while self._running:
            try:
                await asyncio.sleep(cfg.SCHEDULE_TICK_INTERVAL)
                if not self._running:
                    return
                self._ticks += 1
                await self.run_due()
            except asyncio.CancelledError:
                raise
            except Exception as exc:  # noqa: BLE001 - keep ticking
                log.exception("Scheduler tick failed: %s", exc)
                await asyncio.sleep(5.0)

    async def _backfill(self) -> int:
        """Compute ``next_run`` for enabled tasks that are missing one."""
        rows = await self._db.afetchall(
            "SELECT * FROM scheduled_tasks WHERE enabled = 1 AND "
            "(next_run IS NULL OR next_run = '')"
        )
        fixed = 0
        for row in rows:
            task = ScheduledTask.from_row(row)
            if task is None:
                continue
            expression = task.cron
            if expression is None:
                await self._disable(task.task_id, "invalid cron expression")
                continue
            upcoming = expression.next_after()
            if upcoming is None:
                await self._disable(task.task_id, "schedule never matches")
                continue
            await self._db.aexecute(
                "UPDATE scheduled_tasks SET next_run = ? WHERE id = ?",
                (upcoming.isoformat(), task.task_id),
            )
            fixed += 1
        return fixed

    # ------------------------------------------------------------------- CRUD
    async def create(
        self,
        project_id: str,
        user_id: int,
        task_type: TaskType,
        schedule: str,
    ) -> Tuple[bool, str, Optional[ScheduledTask]]:
        """
        Create a scheduled task.

        Returns ``(ok, message, task)``.
        """
        valid, message = CronExpression.validate(schedule)
        if not valid:
            return False, message, None
        expression = CronExpression.parse(schedule)
        upcoming = expression.next_after()
        if upcoming is None:
            return False, "That schedule will never match a real date.", None

        existing = await self.count_for_project(project_id)
        if existing >= cfg.MAX_SCHEDULES_PER_PROJECT:
            return (
                False,
                f"This project already has {existing} scheduled tasks "
                f"(limit {cfg.MAX_SCHEDULES_PER_PROJECT}).",
                None,
            )

        await self._db.aexecute(
            """
            INSERT INTO scheduled_tasks (
                project_id, user_id, task_type, schedule, enabled,
                last_run, next_run, run_count, fail_count, last_result, created_at
            ) VALUES (?, ?, ?, ?, 1, '', ?, 0, 0, '', ?)
            """,
            (
                str(project_id),
                int(user_id),
                task_type.value,
                expression.source,
                upcoming.isoformat(),
                utc_now_iso(),
            ),
        )
        task_id = int(
            await self._db.ascalar(
                "SELECT id FROM scheduled_tasks WHERE project_id = ? "
                "ORDER BY id DESC LIMIT 1",
                (str(project_id),),
            )
            or 0
        )
        await audit.record(
            user_id,
            AUDIT_ACTIONS["SCHEDULE_CREATE"],
            target=str(project_id),
            detail=f"{task_type.value} @ {expression.source}",
        )
        task = await self.get(task_id)
        return (
            True,
            f"Scheduled: {task_type.label} {expression.describe()}. "
            f"First run {UI.fmt_ts(upcoming.isoformat())}.",
            task,
        )

    async def get(self, task_id: int) -> Optional[ScheduledTask]:
        """Fetch one task by id."""
        row = await self._db.afetchone(
            "SELECT * FROM scheduled_tasks WHERE id = ?", (int(task_id),)
        )
        return ScheduledTask.from_row(row)

    async def list_for_project(self, project_id: str) -> List[ScheduledTask]:
        """List every task attached to a project."""
        rows = await self._db.afetchall(
            "SELECT * FROM scheduled_tasks WHERE project_id = ? ORDER BY id ASC",
            (str(project_id),),
        )
        return [t for t in (ScheduledTask.from_row(r) for r in rows) if t is not None]

    async def list_for_user(self, user_id: int) -> List[ScheduledTask]:
        """List every task owned by a user."""
        rows = await self._db.afetchall(
            "SELECT * FROM scheduled_tasks WHERE user_id = ? ORDER BY next_run ASC",
            (int(user_id),),
        )
        return [t for t in (ScheduledTask.from_row(r) for r in rows) if t is not None]

    async def count_for_project(self, project_id: str) -> int:
        """Number of tasks attached to a project."""
        return int(
            await self._db.ascalar(
                "SELECT COUNT(*) FROM scheduled_tasks WHERE project_id = ?",
                (str(project_id),),
            )
            or 0
        )

    async def toggle(self, task_id: int) -> Tuple[bool, str]:
        """Enable or disable a task, recomputing ``next_run`` on enable."""
        task = await self.get(task_id)
        if task is None:
            return False, "That scheduled task no longer exists."
        if task.enabled:
            await self._db.aexecute(
                "UPDATE scheduled_tasks SET enabled = 0 WHERE id = ?", (int(task_id),)
            )
            return True, "Task paused."
        expression = task.cron
        if expression is None:
            return False, "This task has an invalid schedule; delete and recreate it."
        upcoming = expression.next_after()
        if upcoming is None:
            return False, "That schedule will never match a real date."
        await self._db.aexecute(
            """
            UPDATE scheduled_tasks
               SET enabled = 1, next_run = ?, fail_count = 0
             WHERE id = ?
            """,
            (upcoming.isoformat(), int(task_id)),
        )
        return True, f"Task resumed. Next run {UI.fmt_ts(upcoming.isoformat())}."

    async def reschedule(self, task_id: int, schedule: str) -> Tuple[bool, str]:
        """Change a task's cron expression."""
        valid, message = CronExpression.validate(schedule)
        if not valid:
            return False, message
        expression = CronExpression.parse(schedule)
        upcoming = expression.next_after()
        if upcoming is None:
            return False, "That schedule will never match a real date."
        await self._db.aexecute(
            """
            UPDATE scheduled_tasks
               SET schedule = ?, next_run = ?, fail_count = 0
             WHERE id = ?
            """,
            (expression.source, upcoming.isoformat(), int(task_id)),
        )
        return True, f"Rescheduled: {expression.describe()}."

    async def delete(self, task_id: int, *, actor_id: int = 0) -> bool:
        """Delete a scheduled task."""
        task = await self.get(task_id)
        if task is None:
            return False
        await self._db.aexecute(
            "DELETE FROM scheduled_tasks WHERE id = ?", (int(task_id),)
        )
        await audit.record(
            actor_id or task.user_id,
            AUDIT_ACTIONS["SCHEDULE_DELETE"],
            target=task.project_id,
            detail=f"{task.task_type.value} @ {task.schedule}",
        )
        return True

    async def delete_for_project(self, project_id: str) -> int:
        """Delete every task belonging to a project."""
        count = await self.count_for_project(project_id)
        await self._db.aexecute(
            "DELETE FROM scheduled_tasks WHERE project_id = ?", (str(project_id),)
        )
        return count

    async def _disable(self, task_id: int, reason: str) -> None:
        """Disable a task and record why."""
        await self._db.aexecute(
            "UPDATE scheduled_tasks SET enabled = 0, last_result = ? WHERE id = ?",
            (f"disabled: {reason}"[:300], int(task_id)),
        )
        log.warning("Disabled scheduled task %s: %s", task_id, reason)

    # -------------------------------------------------------------- execution
    async def run_due(self) -> int:
        """Execute every task whose next run time has passed."""
        now = utc_now_iso()
        rows = await self._db.afetchall(
            """
            SELECT * FROM scheduled_tasks
             WHERE enabled = 1 AND next_run != '' AND next_run <= ?
             ORDER BY next_run ASC
             LIMIT ?
            """,
            (now, cfg.SCHEDULE_BATCH_LIMIT),
        )
        executed = 0
        for row in rows:
            task = ScheduledTask.from_row(row)
            if task is None:
                continue
            with self._lock:
                if task.task_id in self._executing:
                    continue
                self._executing.add(task.task_id)
            try:
                await self._execute(task)
                executed += 1
            except Exception as exc:  # noqa: BLE001 - one bad task must not stop the rest
                log.exception("Scheduled task %s failed: %s", task.task_id, exc)
            finally:
                with self._lock:
                    self._executing.discard(task.task_id)
        return executed

    async def _execute(self, task: ScheduledTask) -> None:
        """Run one task, then advance its schedule."""
        project = await projects.get(task.project_id)
        if project is None:
            await self.delete(task.task_id)
            log.info("Removed schedule %s for vanished project", task.task_id)
            return

        started = time.monotonic()
        ok, detail = await self._dispatch(task, project)
        spent = time.monotonic() - started
        self._executed += 1
        if not ok:
            self._failures += 1

        expression = task.cron
        upcoming = expression.next_after() if expression is not None else None
        await self._db.aexecute(
            """
            UPDATE scheduled_tasks
               SET last_run    = ?,
                   next_run    = ?,
                   run_count   = run_count + 1,
                   fail_count  = CASE WHEN ? THEN 0 ELSE fail_count + 1 END,
                   last_result = ?
             WHERE id = ?
            """,
            (
                utc_now_iso(),
                upcoming.isoformat() if upcoming is not None else "",
                1 if ok else 0,
                UI.truncate(detail, 300),
                task.task_id,
            ),
        )
        await audit.record(
            0,
            AUDIT_ACTIONS["SCHEDULE_RUN"],
            target=task.project_id,
            detail=f"{task.task_type.value}: {UI.truncate(detail, 150)}",
            success=ok,
        )
        log.info(
            "Scheduled %s for %s: %s (%.1fs)",
            task.task_type.value,
            project.name,
            "ok" if ok else "failed",
            spent,
        )

        refreshed = await self.get(task.task_id)
        if (
            refreshed is not None
            and refreshed.fail_count >= cfg.SCHEDULE_FAIL_DISABLE
        ):
            await self._disable(
                task.task_id, f"{refreshed.fail_count} consecutive failures"
            )
            await notifier.push(
                task.user_id,
                NOTIF_EVENTS["SCHEDULE"],
                "Scheduled task disabled",
                f"{task.task_type.icon} <b>{esc(task.task_type.label)}</b> for "
                f"{project.title()} failed {refreshed.fail_count} times in a row "
                f"and has been paused.\n\n"
                + UI.kv("Last error", esc(UI.truncate(detail, 100))),
                level="warning",
                project_id=task.project_id,
            )

    async def _dispatch(
        self, task: ScheduledTask, project: ProjectRecord
    ) -> Tuple[bool, str]:
        """Perform the action for *task* and return ``(ok, detail)``."""
        kind = task.task_type
        if kind is TaskType.RESTART:
            ok, message, _entry = await self._manager.restart(
                project, reason="scheduled restart"
            )
            return ok, message
        if kind is TaskType.START:
            if self._manager.is_running(project.project_id):
                return True, "Already running; nothing to do."
            ok, message, _entry = await self._manager.start(project)
            return ok, message
        if kind is TaskType.STOP:
            return await self._manager.stop(project, reason="scheduled stop")
        if kind is TaskType.DEPLOY:
            accepted, message = deploy_queue.submit(
                project.project_id, project.user_id, reason="scheduled deploy"
            )
            return accepted, message
        if kind is TaskType.BACKUP:
            record, message = await backups.create(
                project, kind="scheduled", note="Automatic scheduled backup"
            )
            return record is not None, message
        if kind is TaskType.CLEAR_LOGS:
            return await logs.clear(project)
        if kind is TaskType.HEALTH_REPORT:
            report = await health.uptime_report(project.project_id, hours=24)
            await notifier.push(
                task.user_id,
                NOTIF_EVENTS["DIGEST"],
                f"Daily report — {project.name}",
                report.render(),
                level="info",
                project_id=project.project_id,
            )
            return True, f"Report sent ({UI.pct(report.availability)} availability)."
        if kind is TaskType.DEPS_UPDATE:
            runtime = RuntimeKind.parse(project.project_type)
            plan = await resolver.plan(project.path, runtime)
            if plan.is_empty:
                return True, "No dependencies to update."
            result = await installer.install(project, plan)
            return result.ok, UI.truncate(
                result.output.splitlines()[-1] if result.output else "done", 120
            )
        return False, f"Unknown task type: {kind.value}"

    async def run_now(self, task_id: int) -> Tuple[bool, str]:
        """Execute a task immediately, out of band."""
        task = await self.get(task_id)
        if task is None:
            return False, "That scheduled task no longer exists."
        project = await projects.get(task.project_id)
        if project is None:
            return False, "The project for this task no longer exists."
        ok, detail = await self._dispatch(task, project)
        await self._db.aexecute(
            """
            UPDATE scheduled_tasks
               SET last_run = ?, run_count = run_count + 1, last_result = ?
             WHERE id = ?
            """,
            (utc_now_iso(), UI.truncate(detail, 300), int(task_id)),
        )
        return ok, detail

    async def upcoming(self, limit: int = 10) -> List[ScheduledTask]:
        """Return the next tasks due across the whole fleet."""
        rows = await self._db.afetchall(
            """
            SELECT * FROM scheduled_tasks
             WHERE enabled = 1 AND next_run != ''
             ORDER BY next_run ASC
             LIMIT ?
            """,
            (max(1, int(limit)),),
        )
        return [t for t in (ScheduledTask.from_row(r) for r in rows) if t is not None]

    def stats(self) -> Dict[str, Any]:
        """Scheduler diagnostics."""
        with self._lock:
            in_flight = len(self._executing)
        return {
            "enabled": cfg.SCHEDULER_ENABLED,
            "running": self.is_running,
            "ticks": self._ticks,
            "executed": self._executed,
            "failures": self._failures,
            "in_flight": in_flight,
            "interval": cfg.SCHEDULE_TICK_INTERVAL,
        }


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 38 — BACKUP & RESTORE ENGINE
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class BackupRecord:
    """One stored backup archive."""

    backup_id: int
    project_id: str
    user_id: int
    filename: str
    path: str
    size_bytes: int = 0
    file_count: int = 0
    digest: str = ""
    kind: str = "manual"  # manual | scheduled | pre-restore | pre-delete
    note: str = ""
    created_at: str = ""

    @property
    def exists(self) -> bool:
        """True when the archive file is still on disk."""
        return pathlib.Path(self.path).is_file()

    @property
    def icon(self) -> str:
        """Glyph reflecting the backup's origin."""
        return {
            "manual": "💾",
            "scheduled": "🕒",
            "pre-restore": "↩️",
            "pre-delete": "🗑",
        }.get(self.kind, "💾")

    def render(self, *, tz: str = "UTC") -> str:
        """Render this backup as an HTML block."""
        lines = [
            f"{self.icon} <code>{esc(self.filename)}</code>",
            UI.kv("Size", UI.fmt_bytes(self.size_bytes)),
            UI.kv("Created", UI.fmt_ts(self.created_at, tz=tz)),
        ]
        if self.file_count:
            lines.append(UI.kv("Files", str(self.file_count)))
        if self.note:
            lines.append(UI.kv("Note", esc(UI.truncate(self.note, 60))))
        if not self.exists:
            lines.append(UI.muted("⚠️ Archive file is missing from disk."))
        return "\n".join(lines)

    @classmethod
    def from_row(cls, row: Optional[Mapping[str, Any]]) -> Optional["BackupRecord"]:
        """Build a record from a database row."""
        if row is None:
            return None
        return cls(
            backup_id=int(row["id"]),
            project_id=str(row["project_id"]),
            user_id=int(row["user_id"] or 0),
            filename=str(row["filename"] or ""),
            path=str(row["file_path"] or ""),
            size_bytes=int(row["size_bytes"] or 0),
            file_count=int(row["file_count"] or 0),
            digest=str(row["sha256"] or ""),
            kind=str(row["backup_kind"] or "manual"),
            note=str(row["note"] or ""),
            created_at=str(row["created_at"] or ""),
        )


class BackupEngine:
    """
    Creates, catalogues and restores project snapshots.

    Backups are plain ZIP archives on disk with a row in ``backups`` recording
    size, file count and a SHA-256 digest. The digest matters: it lets a restore
    refuse a corrupted archive rather than unpacking half a project over a
    working one.

    Restores are deliberately conservative. The project is stopped first, a
    safety backup of the current state is taken, and extraction goes through the
    same validated path logic as user uploads — so a hand-edited archive cannot
    write outside the project directory.
    """

    def __init__(self, database: "DatabaseManager", manager: ProcessManager) -> None:
        self._db = database
        self._manager = manager
        self._active: Set[str] = set()
        self._lock = threading.RLock()
        self._task: Optional[asyncio.Task] = None
        self._running = False

    # -------------------------------------------------------------- lifecycle
    async def start(self) -> None:
        """Start the automatic backup loop."""
        if not cfg.AUTO_BACKUP_ENABLED:
            log.info("Automatic backups disabled by configuration")
            return
        if self._running:
            return
        self._running = True
        self._task = asyncio.create_task(self._loop(), name="auto-backup")
        log.info(
            "Automatic backups started (every %.1fh)",
            cfg.AUTO_BACKUP_INTERVAL / 3600.0,
        )

    async def stop(self) -> None:
        """Stop the automatic backup loop."""
        self._running = False
        if self._task is not None and not self._task.done():
            self._task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await self._task
        self._task = None

    async def _loop(self) -> None:
        """Back up eligible projects on a fixed interval."""
        while self._running:
            try:
                await asyncio.sleep(cfg.AUTO_BACKUP_INTERVAL)
                if not self._running:
                    return
                await self.backup_all()
                await self.prune_all()
            except asyncio.CancelledError:
                raise
            except Exception as exc:  # noqa: BLE001
                log.exception("Automatic backup cycle failed: %s", exc)
                await asyncio.sleep(60.0)

    # ----------------------------------------------------------------- create
    async def create(
        self,
        project: ProjectRecord,
        *,
        kind: str = "manual",
        note: str = "",
        actor_id: Optional[int] = None,
    ) -> Tuple[Optional[BackupRecord], str]:
        """
        Create a backup of *project*.

        Returns ``(record, message)``.  Concurrent backups of one project are
        rejected rather than queued, because two writers producing the same
        filename is a corruption hazard.
        """
        key = project.project_id
        with self._lock:
            if key in self._active:
                return None, "A backup for this project is already in progress."
            self._active.add(key)

        try:
            if not await asyncio.to_thread(project.path.is_dir):
                return None, "The project directory is missing on disk."

            existing = await self.count_for_project(key)
            if existing >= cfg.MAX_BACKUPS_PER_PROJECT:
                await self._prune_project(key, keep=cfg.MAX_BACKUPS_PER_PROJECT - 1)

            stamp = datetime.datetime.now(datetime.timezone.utc).strftime(
                "%Y%m%d-%H%M%S"
            )
            safe_name = slugify(project.name) or "project"
            filename = f"{safe_name}-{stamp}-{short_id(4)}.zip"
            destination = cfg.BACKUP_DIR / str(project.user_id) / filename
            await asyncio.to_thread(
                lambda: destination.parent.mkdir(parents=True, exist_ok=True)
            )

            exclude = set(cfg.STORAGE_SKIP_DIRS)
            if not cfg.BACKUP_INCLUDE_VENV:
                exclude.add(cfg.VENV_DIRNAME)
            exclude.add(cfg.EDIT_HISTORY_DIRNAME)

            ok, size, message = await archives.create_zip(
                project.path, destination, exclude=exclude
            )
            if not ok:
                with contextlib.suppress(OSError):
                    await asyncio.to_thread(destination.unlink, True)
                return None, f"Backup failed: {message}"

            if size > cfg.MAX_BACKUP_BYTES:
                await asyncio.to_thread(destination.unlink, True)
                return None, (
                    f"Backup would be {UI.fmt_bytes(size)}, above the "
                    f"{UI.fmt_bytes(cfg.MAX_BACKUP_BYTES)} limit. "
                    "Remove large files or exclude them first."
                )

            digest = await asyncio.to_thread(sha256_file, destination)
            file_count = await asyncio.to_thread(self._count_members, destination)

            await self._db.aexecute(
                """
                INSERT INTO backups (
                    project_id, user_id, filename, file_path, size_bytes,
                    file_count, sha256, backup_kind, note, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    key,
                    project.user_id,
                    filename,
                    str(destination),
                    int(size),
                    int(file_count),
                    digest,
                    kind,
                    note[:400],
                    utc_now_iso(),
                ),
            )
            backup_id = int(
                await self._db.ascalar(
                    "SELECT id FROM backups WHERE project_id = ? ORDER BY id DESC LIMIT 1",
                    (key,),
                )
                or 0
            )
            quotas.invalidate_storage(project.user_id)
            await audit.record(
                actor_id if actor_id is not None else project.user_id,
                AUDIT_ACTIONS["BACKUP_CREATE"],
                target=key,
                detail=f"{filename} ({UI.fmt_bytes(size)}, {file_count} files)",
            )
            if kind == "scheduled":
                await notifier.push(
                    project.user_id,
                    NOTIF_EVENTS["BACKUP"],
                    "Backup created",
                    f"{project.title()} was backed up.\n"
                    + UI.kv("Size", UI.fmt_bytes(size))
                    + "\n"
                    + UI.kv("Files", str(file_count)),
                    level="info",
                    project_id=key,
                )
            log.info("Backed up %s to %s (%s)", project.name, filename, UI.fmt_bytes(size))
            record = await self.get(backup_id)
            return record, (
                f"Backup created: {filename} ({UI.fmt_bytes(size)}, "
                f"{file_count} files)."
            )
        finally:
            with self._lock:
                self._active.discard(key)

    @staticmethod
    def _count_members(archive: pathlib.Path) -> int:
        """Return the number of files inside a ZIP archive."""
        with contextlib.suppress(Exception):
            with zipfile.ZipFile(archive) as bundle:
                return sum(1 for info in bundle.infolist() if not info.is_dir())
        return 0

    async def backup_all(self) -> Dict[str, int]:
        """Back up every project eligible for automatic snapshots."""
        tally = {"attempted": 0, "created": 0, "skipped": 0, "failed": 0}
        cutoff = (
            datetime.datetime.now(datetime.timezone.utc)
            - datetime.timedelta(seconds=cfg.AUTO_BACKUP_MIN_AGE)
        ).isoformat()

        for project in await projects.list_all(limit=cfg.AUTO_BACKUP_MAX_PROJECTS):
            if not bool(project.config.get("auto_backup", cfg.AUTO_BACKUP_DEFAULT)):
                tally["skipped"] += 1
                continue
            latest = await self._db.ascalar(
                "SELECT created_at FROM backups WHERE project_id = ? "
                "ORDER BY id DESC LIMIT 1",
                (project.project_id,),
            )
            if latest and str(latest) > cutoff:
                tally["skipped"] += 1
                continue
            tally["attempted"] += 1
            record, _message = await self.create(
                project, kind="scheduled", note="Automatic backup"
            )
            if record is not None:
                tally["created"] += 1
            else:
                tally["failed"] += 1
            await asyncio.sleep(cfg.AUTO_BACKUP_STAGGER)
        if tally["attempted"]:
            log.info("Automatic backup cycle: %s", tally)
        return tally

    # ------------------------------------------------------------------- read
    async def get(self, backup_id: int) -> Optional[BackupRecord]:
        """Fetch one backup by id."""
        row = await self._db.afetchone(
            "SELECT * FROM backups WHERE id = ?", (int(backup_id),)
        )
        return BackupRecord.from_row(row)

    async def list_for_project(
        self, project_id: str, *, limit: int = 25
    ) -> List[BackupRecord]:
        """List a project's backups, newest first."""
        rows = await self._db.afetchall(
            "SELECT * FROM backups WHERE project_id = ? ORDER BY id DESC LIMIT ?",
            (str(project_id), max(1, int(limit))),
        )
        return [b for b in (BackupRecord.from_row(r) for r in rows) if b is not None]

    async def list_for_user(
        self, user_id: int, *, limit: int = 50
    ) -> List[BackupRecord]:
        """List a user's backups across all projects."""
        rows = await self._db.afetchall(
            "SELECT * FROM backups WHERE user_id = ? ORDER BY id DESC LIMIT ?",
            (int(user_id), max(1, int(limit))),
        )
        return [b for b in (BackupRecord.from_row(r) for r in rows) if b is not None]

    async def count_for_project(self, project_id: str) -> int:
        """Number of backups stored for a project."""
        return int(
            await self._db.ascalar(
                "SELECT COUNT(*) FROM backups WHERE project_id = ?", (str(project_id),)
            )
            or 0
        )

    async def verify(self, record: BackupRecord) -> Tuple[bool, str]:
        """Confirm a backup archive is present, readable and unmodified."""
        path = pathlib.Path(record.path)
        if not await asyncio.to_thread(path.is_file):
            return False, "The archive file is missing from disk."
        if record.digest:
            digest = await asyncio.to_thread(sha256_file, path)
            if digest != record.digest:
                return False, (
                    "Checksum mismatch — the archive has been modified or is corrupt."
                )
        valid = await asyncio.to_thread(self._test_archive, path)
        if not valid:
            return False, "The archive failed its integrity test."
        return True, "Archive is intact."

    @staticmethod
    def _test_archive(path: pathlib.Path) -> bool:
        """Run ZIP's own CRC test over every member."""
        with contextlib.suppress(Exception):
            with zipfile.ZipFile(path) as bundle:
                return bundle.testzip() is None
        return False

    # ---------------------------------------------------------------- restore
    async def restore(
        self,
        record: BackupRecord,
        project: ProjectRecord,
        *,
        wipe: bool = True,
        actor_id: Optional[int] = None,
    ) -> Tuple[bool, str]:
        """
        Restore *record* over *project*.

        The sequence is: verify the archive, stop the project, snapshot the
        current state, clear the directory (when *wipe*), extract, then report.
        A safety snapshot is always taken so a mistaken restore is reversible.
        """
        ok, message = await self.verify(record)
        if not ok:
            return False, message
        if record.project_id != project.project_id and not cfg.ALLOW_CROSS_RESTORE:
            return False, "That backup belongs to a different project."

        was_running = self._manager.is_running(project.project_id)
        if was_running:
            await self._manager.stop(project, reason="restore")

        safety, safety_message = await self.create(
            project,
            kind="pre-restore",
            note=f"Automatic snapshot before restoring {record.filename}",
            actor_id=actor_id,
        )
        if safety is None:
            log.warning("Pre-restore snapshot failed: %s", safety_message)

        if wipe:
            cleared = await asyncio.to_thread(self._clear_directory, project.path)
            if not cleared:
                return False, (
                    "Could not clear the project directory; restore aborted. "
                    "Nothing was changed."
                )

        report = await archives.extract(pathlib.Path(record.path), project.path)
        if not report.ok:
            detail = report.message
            if safety is not None:
                await archives.extract(pathlib.Path(safety.path), project.path)
                detail += " The previous state has been rolled back."
            return False, f"Restore failed: {detail}"

        quotas.invalidate_storage(project.user_id)
        entry_finder.invalidate(project.path)
        await audit.record(
            actor_id if actor_id is not None else project.user_id,
            AUDIT_ACTIONS["BACKUP_RESTORE"],
            target=project.project_id,
            detail=f"{record.filename} → {report.extracted} file(s)",
        )
        await notifier.push(
            project.user_id,
            NOTIF_EVENTS["BACKUP"],
            "Backup restored",
            f"{project.title()} was restored from "
            f"<code>{esc(record.filename)}</code>.\n"
            + UI.kv("Files", str(report.extracted))
            + (
                f"\n{UI.kv('Safety snapshot', code(safety.filename))}"
                if safety is not None
                else ""
            ),
            level="success",
            project_id=project.project_id,
        )

        summary = f"Restored {report.extracted} file(s) from {record.filename}."
        if safety is not None:
            summary += f" A safety snapshot was saved as {safety.filename}."
        if was_running:
            fresh = await projects.get(project.project_id)
            if fresh is not None:
                started, start_message, _entry = await self._manager.start(fresh)
                summary += (
                    f" Project restarted: {start_message}"
                    if started
                    else f" Restart failed: {start_message}"
                )
        return True, summary

    @staticmethod
    def _clear_directory(root: pathlib.Path) -> bool:
        """
        Remove a project's contents while preserving the directory itself.

        Every child is deleted through :func:`safe_rmtree`, which refuses to act
        outside the sandbox — so even a malformed project record cannot turn a
        restore into a filesystem-wide deletion.
        """
        root = pathlib.Path(root)
        if not root.is_dir():
            return False
        try:
            children = list(root.iterdir())
        except OSError as exc:
            log.error("Cannot enumerate %s for clearing: %s", root, exc)
            return False
        for child in children:
            if child.name == cfg.EDIT_HISTORY_DIRNAME:
                continue
            if child.is_dir() and not child.is_symlink():
                if not safe_rmtree(child):
                    return False
            else:
                try:
                    child.unlink()
                except OSError as exc:
                    log.error("Cannot delete %s: %s", child, exc)
                    return False
        return True

    async def download_path(
        self, record: BackupRecord
    ) -> Tuple[Optional[pathlib.Path], str]:
        """Return the archive path for delivery, if it is small enough."""
        path = pathlib.Path(record.path)
        if not await asyncio.to_thread(path.is_file):
            return None, "The archive file is missing from disk."
        if record.size_bytes > cfg.MAX_DOWNLOAD_BYTES:
            return None, (
                f"This backup is {UI.fmt_bytes(record.size_bytes)}; Telegram "
                f"uploads are capped at {UI.fmt_bytes(cfg.MAX_DOWNLOAD_BYTES)}."
            )
        return path, "Ready."

    # ----------------------------------------------------------------- delete
    async def delete(
        self, record: BackupRecord, *, actor_id: Optional[int] = None
    ) -> Tuple[bool, str]:
        """Delete one backup archive and its catalogue row."""
        path = pathlib.Path(record.path)
        if await asyncio.to_thread(path.is_file):
            try:
                await asyncio.to_thread(path.unlink)
            except OSError as exc:
                return False, f"Could not delete the archive: {exc}"
        await self._db.aexecute("DELETE FROM backups WHERE id = ?", (record.backup_id,))
        quotas.invalidate_storage(record.user_id)
        await audit.record(
            actor_id if actor_id is not None else record.user_id,
            AUDIT_ACTIONS["BACKUP_DELETE"],
            target=record.project_id,
            detail=record.filename,
        )
        return True, f"Deleted {record.filename} ({UI.fmt_bytes(record.size_bytes)})."

    async def _prune_project(self, project_id: str, *, keep: int) -> int:
        """Delete the oldest backups of a project beyond *keep*."""
        rows = await self._db.afetchall(
            "SELECT * FROM backups WHERE project_id = ? ORDER BY id DESC",
            (str(project_id),),
        )
        removed = 0
        for row in rows[max(0, int(keep)) :]:
            record = BackupRecord.from_row(row)
            if record is None:
                continue
            ok, _message = await self.delete(record)
            removed += 1 if ok else 0
        return removed

    async def prune_all(self) -> Dict[str, int]:
        """
        Enforce retention across every project.

        Both rules apply: no more than :data:`cfg.MAX_BACKUPS_PER_PROJECT` per
        project, and nothing older than :data:`cfg.BACKUP_RETENTION_DAYS`.
        Orphaned rows (archive deleted out of band) are cleaned up too.
        """
        tally = {"count_pruned": 0, "age_pruned": 0, "orphans": 0}
        for row in await self._db.afetchall(
            "SELECT DISTINCT project_id FROM backups"
        ):
            tally["count_pruned"] += await self._prune_project(
                str(row["project_id"]), keep=cfg.MAX_BACKUPS_PER_PROJECT
            )

        cutoff = (
            datetime.datetime.now(datetime.timezone.utc)
            - datetime.timedelta(days=cfg.BACKUP_RETENTION_DAYS)
        ).isoformat()
        for row in await self._db.afetchall(
            "SELECT * FROM backups WHERE created_at < ? AND backup_kind != 'manual'",
            (cutoff,),
        ):
            record = BackupRecord.from_row(row)
            if record is None:
                continue
            ok, _message = await self.delete(record)
            tally["age_pruned"] += 1 if ok else 0

        for row in await self._db.afetchall("SELECT * FROM backups"):
            record = BackupRecord.from_row(row)
            if record is None or record.exists:
                continue
            await self._db.aexecute(
                "DELETE FROM backups WHERE id = ?", (record.backup_id,)
            )
            tally["orphans"] += 1

        if any(tally.values()):
            log.info("Backup retention sweep: %s", tally)
        return tally

    # ------------------------------------------------------------- statistics
    async def usage(self, user_id: Optional[int] = None) -> Dict[str, Any]:
        """Return backup storage usage, globally or for one user."""
        if user_id is None:
            row = await self._db.afetchone(
                "SELECT COUNT(*) AS n, COALESCE(SUM(size_bytes), 0) AS bytes FROM backups"
            )
        else:
            row = await self._db.afetchone(
                "SELECT COUNT(*) AS n, COALESCE(SUM(size_bytes), 0) AS bytes "
                "FROM backups WHERE user_id = ?",
                (int(user_id),),
            )
        total = int(row["bytes"]) if row else 0
        return {
            "count": int(row["n"]) if row else 0,
            "bytes": total,
            "human": UI.fmt_bytes(total),
            "retention_days": cfg.BACKUP_RETENTION_DAYS,
            "per_project_limit": cfg.MAX_BACKUPS_PER_PROJECT,
        }

    def stats(self) -> Dict[str, Any]:
        """Engine diagnostics."""
        with self._lock:
            active = list(self._active)
        return {
            "auto_enabled": cfg.AUTO_BACKUP_ENABLED,
            "loop_running": bool(self._task and not self._task.done()),
            "in_progress": active,
            "interval_hours": round(cfg.AUTO_BACKUP_INTERVAL / 3600.0, 2),
        }


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 39 — MAINTENANCE JOBS
# ══════════════════════════════════════════════════════════════════════════════


@dataclasses.dataclass(slots=True)
class MaintenanceReport:
    """Summary of one maintenance pass."""

    started_at: str = ""
    duration: float = 0.0
    actions: Dict[str, Any] = dataclasses.field(default_factory=dict)
    errors: List[str] = dataclasses.field(default_factory=list)

    def render(self) -> str:
        """Render the report as an HTML block."""
        lines = [
            UI.kv("Started", UI.fmt_ts(self.started_at)),
            UI.kv("Duration", UI.fmt_duration(self.duration)),
            "",
        ]
        for name, value in self.actions.items():
            label = name.replace("_", " ").capitalize()
            lines.append(UI.kv(label, esc(str(value))))
        if self.errors:
            lines.append("")
            lines.append(UI.muted("Errors:"))
            for item in self.errors[:6]:
                lines.append(f"  • {esc(UI.truncate(item, 90))}")
        return "\n".join(lines)


class MaintenanceEngine:
    """
    Periodic housekeeping that keeps the installation healthy over months.

    Each job is independent and individually wrapped, so one failure never
    aborts the pass. The jobs cover log and notification retention, premium
    expiry, expired share removal, orphaned port and venv reclamation, rate
    limiter eviction, database vacuuming and disk-pressure alerting.

    Without this the legacy build degraded steadily: the database grew without
    bound, blocked users stayed blocked forever because limiter state was never
    evicted, and orphaned ports slowly exhausted the allocation range.
    """

    def __init__(self, database: "DatabaseManager") -> None:
        self._db = database
        self._task: Optional[asyncio.Task] = None
        self._running = False
        self._passes = 0
        self._last: Optional[MaintenanceReport] = None

    async def start(self) -> None:
        """Start the maintenance loop."""
        if self._running:
            return
        self._running = True
        self._task = asyncio.create_task(self._loop(), name="maintenance")
        log.info(
            "Maintenance engine started (every %.1fh)",
            cfg.MAINTENANCE_INTERVAL / 3600.0,
        )

    async def stop(self) -> None:
        """Stop the maintenance loop."""
        self._running = False
        if self._task is not None and not self._task.done():
            self._task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await self._task
        self._task = None

    async def _loop(self) -> None:
        """Run a maintenance pass on a fixed interval."""
        await asyncio.sleep(cfg.MAINTENANCE_STARTUP_DELAY)
        while self._running:
            try:
                report = await self.run_pass()
                self._last = report
                if report.errors:
                    log.warning(
                        "Maintenance pass finished with %d error(s)", len(report.errors)
                    )
            except asyncio.CancelledError:
                raise
            except Exception as exc:  # noqa: BLE001
                log.exception("Maintenance pass crashed: %s", exc)
            await asyncio.sleep(cfg.MAINTENANCE_INTERVAL)

    async def run_pass(self) -> MaintenanceReport:
        """Execute every maintenance job once and return a report."""
        self._passes += 1
        started = time.monotonic()
        report = MaintenanceReport(started_at=utc_now_iso())

        jobs: Tuple[Tuple[str, Callable[[], Awaitable[Any]]], ...] = (
            ("database_cleanup", lambda: self._db.cleanup()),
            ("notifications_purged", lambda: notifier.purge(cfg.NOTIF_RETENTION_DAYS)),
            ("audit_purged", lambda: audit.purge(cfg.AUDIT_RETENTION_DAYS)),
            ("premium_expired", users.expire_premium),
            ("shares_expired", shares.purge_expired),
            ("ports_reclaimed", ports.reap_orphans),
            ("venv_mb_reclaimed", venvs.prune_orphans),
            ("backups_pruned", backups.prune_all),
            ("quota_periods_reset", lambda: quotas.reset_period()),
            ("limiter_evicted", lambda: self._sync(rate_limiter.cleanup)),
            ("temp_files_purged", self._purge_temp),
            ("logs_rotated", self._rotate_logs),
            ("disk_pressure", self._check_disk),
            ("database_vacuumed", self._maybe_vacuum),
        )

        for name, job in jobs:
            try:
                result = await job()
                report.actions[name] = result
            except Exception as exc:  # noqa: BLE001 - jobs are independent
                report.errors.append(f"{name}: {exc}")
                log.error("Maintenance job %s failed: %s", name, exc)

        report.duration = time.monotonic() - started
        log.info(
            "Maintenance pass %d complete in %.1fs (%d error(s))",
            self._passes,
            report.duration,
            len(report.errors),
        )
        return report

    @staticmethod
    async def _sync(func: Callable[[], Any]) -> Any:
        """Await a synchronous callable in a worker thread."""
        return await asyncio.to_thread(func)

    async def _purge_temp(self) -> int:
        """Delete stale files from the temporary directory."""
        return await asyncio.to_thread(
            purge_old_files, cfg.TEMP_DIR, cfg.TEMP_RETENTION_DAYS
        )

    async def _rotate_logs(self) -> int:
        """Rotate oversized project log files."""
        rotated = 0
        if not await asyncio.to_thread(cfg.LOGS_DIR.is_dir):
            return 0
        for path in await asyncio.to_thread(
            lambda: sorted(cfg.LOGS_DIR.glob("*.log"))
        ):
            with contextlib.suppress(OSError):
                if path.stat().st_size >= cfg.PROJECT_LOG_MAX_BYTES:
                    await asyncio.to_thread(rotate_project_log, path, force=True)
                    rotated += 1
        return rotated

    async def _check_disk(self) -> str:
        """Alert the owner when the data volume is running out of space."""
        snapshot = await resources.system_snapshot()
        percent = float(snapshot.get("disk_percent") or 0.0)
        if percent < cfg.DISK_ALERT_PERCENT:
            return f"{percent:.1f}% used"
        free_gb = float(snapshot.get("disk_total_gb") or 0.0) - float(
            snapshot.get("disk_used_gb") or 0.0
        )
        await notifier.push_owner(
            "Disk space low",
            f"The data volume is {percent:.1f}% full "
            f"({free_gb:.1f} GB free).\n\n"
            + UI.muted(
                "Old backups and logs are pruned automatically, but you may need "
                "to remove suspended projects or raise the volume size."
            ),
            level="critical" if percent >= 95 else "warning",
        )
        return f"ALERT {percent:.1f}% used"

    async def _maybe_vacuum(self) -> str:
        """Vacuum the database when it has grown beyond the threshold."""
        size = await self._db.size_bytes()
        if size < cfg.VACUUM_THRESHOLD_BYTES:
            return f"skipped ({UI.fmt_bytes(size)})"
        before = size
        await self._db.checkpoint()
        await self._db.vacuum()
        after = await self._db.size_bytes()
        reclaimed = max(0, before - after)
        return f"reclaimed {UI.fmt_bytes(reclaimed)}"

    async def integrity_check(self) -> Tuple[bool, str]:
        """Run a database integrity check on demand."""
        ok, detail = await self._db.integrity_check()
        await audit.record(
            0,
            AUDIT_ACTIONS["DB_INTEGRITY"],
            detail=UI.truncate(detail, 200),
            success=ok,
        )
        return ok, detail

    def stats(self) -> Dict[str, Any]:
        """Engine diagnostics."""
        return {
            "running": bool(self._task and not self._task.done()),
            "passes": self._passes,
            "interval_hours": round(cfg.MAINTENANCE_INTERVAL / 3600.0, 2),
            "last_pass": self._last.started_at if self._last else "",
            "last_errors": len(self._last.errors) if self._last else 0,
        }


# ══════════════════════════════════════════════════════════════════════════════
# GLOBAL SINGLETON WIRING FOR SECTIONS 35–39
# ══════════════════════════════════════════════════════════════════════════════

health: HealthMonitor = HealthMonitor(procs, db)
scheduler: Scheduler = Scheduler(db, procs)
backups: BackupEngine = BackupEngine(db, procs)
maintenance: MaintenanceEngine = MaintenanceEngine(db)


# ══ END OF CHUNK 6 ══ NEXT: SECTION 40 — KEYBOARD BUILDERS & MENU REGISTRY ══
# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 35 — BACKUP & SNAPSHOT ENGINE
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B14  backups were written *inside* the project directory, so every new
#         backup archived all previous backups (exponential growth).  Archives
#         now live in a sibling tree keyed by project id.
#    B15  restore() unlinked the live project tree *before* validating the
#         archive; a corrupt tarball therefore destroyed the project.  We now
#         verify -> extract to a staging dir -> atomic swap -> deferred purge.
#    B22  backup size was never counted against the storage quota.
# ═══════════════════════════════════════════════════════════════════════════════

BACKUP_KIND_MANUAL = "manual"
BACKUP_KIND_AUTO = "auto"
BACKUP_KIND_PRE_DEPLOY = "pre_deploy"
BACKUP_KIND_PRE_RESTORE = "pre_restore"

_BACKUP_KIND_LABELS = {
    BACKUP_KIND_MANUAL: "📦 Manual",
    BACKUP_KIND_AUTO: "🕒 Automatic",
    BACKUP_KIND_PRE_DEPLOY: "🚀 Pre-deploy",
    BACKUP_KIND_PRE_RESTORE: "↩️ Pre-restore",
}

#  Directories/files never included in a snapshot.  Keeping the virtualenv out
#  is deliberate: it is reproducible from requirements.txt and would typically
#  be 90% of the archive.
BACKUP_EXCLUDE_DIRS = {
    ".venv", "venv", "env", "__pycache__", ".git", ".hg", ".svn",
    "node_modules", ".mypy_cache", ".pytest_cache", ".ruff_cache",
    ".idea", ".vscode", "site-packages", ".tox", "dist", "build",
}
BACKUP_EXCLUDE_SUFFIXES = {".pyc", ".pyo", ".sock", ".pid", ".swp", ".lock"}


class BackupError(RuntimeError):
    """Raised for any recoverable failure inside the backup engine."""


@dataclass(slots=True)
class BackupRecord:
    id: int
    project_id: int
    user_id: int
    kind: str
    filename: str
    size: int
    sha256: str
    file_count: int
    note: str
    created_at: str

    @classmethod
    def from_row(cls, row: Mapping[str, Any]) -> "BackupRecord":
        return cls(
            id=int(row["id"]),
            project_id=int(row["project_id"]),
            user_id=int(row["user_id"]),
            kind=str(row["kind"] or BACKUP_KIND_MANUAL),
            filename=str(row["filename"] or ""),
            size=int(row["size"] or 0),
            sha256=str(row["sha256"] or ""),
            file_count=int(row["file_count"] or 0),
            note=str(row["note"] or ""),
            created_at=str(row["created_at"] or ""),
        )

    @property
    def label(self) -> str:
        return _BACKUP_KIND_LABELS.get(self.kind, "📦 Snapshot")

    @property
    def short_hash(self) -> str:
        return self.sha256[:10] if self.sha256 else "—"

    @property
    def age(self) -> str:
        return human_delta(self.created_at)

    def summary_line(self, index: int | None = None) -> str:
        head = f"{index}. " if index is not None else ""
        note = f" — <i>{html_escape(self.note)}</i>" if self.note else ""
        return (
            f"{head}{self.label} · <code>{human_size(self.size)}</code> · "
            f"{self.file_count} files · {self.age}{note}"
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "project_id": self.project_id,
            "kind": self.kind,
            "filename": self.filename,
            "size": self.size,
            "sha256": self.sha256,
            "file_count": self.file_count,
            "note": self.note,
            "created_at": self.created_at,
        }


class BackupManager:
    """Creates, verifies, restores and prunes project snapshots."""

    def __init__(
        self,
        db: "DB",
        projects: "ProjectRepository",
        quotas: "QuotaManager",
        processes: "ProcessManager",
    ) -> None:
        self._db = db
        self._projects = projects
        self._quotas = quotas
        self._processes = processes
        self._locks: dict[int, asyncio.Lock] = {}
        self._root = Path(CFG.backups_dir)
        self._root.mkdir(parents=True, exist_ok=True)

    # ── plumbing ──────────────────────────────────────────────────────────
    def _lock(self, project_id: int) -> asyncio.Lock:
        lock = self._locks.get(project_id)
        if lock is None:
            lock = asyncio.Lock()
            self._locks[project_id] = lock
        return lock

    def dir_for(self, project_id: int) -> Path:
        # B14: outside of the project tree, never archived by itself.
        path = self._root / str(int(project_id))
        path.mkdir(parents=True, exist_ok=True)
        return path

    def path_of(self, rec: BackupRecord) -> Path:
        return self.dir_for(rec.project_id) / rec.filename

    @staticmethod
    def _should_skip(rel: Path) -> bool:
        for part in rel.parts:
            if part in BACKUP_EXCLUDE_DIRS:
                return True
        return rel.suffix.lower() in BACKUP_EXCLUDE_SUFFIXES

    # ── archive creation (runs in a worker thread) ────────────────────────
    @staticmethod
    def _build_archive(src: Path, dest: Path) -> tuple[int, int, str]:
        """Return (size, file_count, sha256).  Blocking; call via to_thread."""
        digest = hashlib.sha256()
        count = 0
        tmp = dest.with_suffix(dest.suffix + ".part")
        try:
            with tarfile.open(tmp, "w:gz", compresslevel=6) as tar:
                for path in sorted(src.rglob("*")):
                    try:
                        rel = path.relative_to(src)
                    except ValueError:  # pragma: no cover - defensive
                        continue
                    if BackupManager._should_skip(rel):
                        continue
                    if path.is_symlink():
                        # Store the link itself, never follow it out of the tree.
                        tar.add(path, arcname=str(rel), recursive=False)
                        continue
                    if path.is_dir():
                        tar.add(path, arcname=str(rel), recursive=False)
                        continue
                    if not path.is_file():
                        continue
                    if path.stat().st_size > CFG.backup_max_member_bytes:
                        log.warning("backup: skipping oversized member %s", rel)
                        continue
                    tar.add(path, arcname=str(rel), recursive=False)
                    count += 1
            with tmp.open("rb") as fh:
                for block in iter(lambda: fh.read(1 << 20), b""):
                    digest.update(block)
            size = tmp.stat().st_size
            tmp.replace(dest)
            return size, count, digest.hexdigest()
        finally:
            with contextlib.suppress(OSError):
                if tmp.exists():
                    tmp.unlink()

    async def create(
        self,
        project: "ProjectRecord",
        *,
        user_id: int | None = None,
        kind: str = BACKUP_KIND_MANUAL,
        note: str = "",
        enforce_quota: bool = True,
    ) -> BackupRecord:
        src = project.path
        if not src.is_dir():
            raise BackupError(f"Project directory is missing: {src}")

        async with self._lock(project.id):
            if enforce_quota:
                # B22: snapshots now consume the storage allowance.
                await self._quotas.check_upload(project.user_id, 0)

            stamp = utcnow().strftime("%Y%m%d-%H%M%S")
            filename = f"{slugify(project.name)}-{stamp}-{kind}.tar.gz"
            dest = self.dir_for(project.id) / filename

            try:
                size, count, sha = await asyncio.to_thread(
                    self._build_archive, src, dest
                )
            except (OSError, tarfile.TarError) as exc:
                raise BackupError(f"Archive failed: {exc}") from exc

            if size <= 0:
                with contextlib.suppress(OSError):
                    dest.unlink()
                raise BackupError("Archive produced an empty file.")

            cur = await self._db.execute(
                """
                INSERT INTO backups
                    (project_id, user_id, kind, filename, size, sha256,
                     file_count, note, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    project.id,
                    int(user_id or project.user_id),
                    kind,
                    filename,
                    size,
                    sha,
                    count,
                    note[:400],
                    utcnow().isoformat(),
                ),
            )
            self._quotas.invalidate_storage(project.user_id)
            rec = BackupRecord(
                id=int(cur.lastrowid),
                project_id=project.id,
                user_id=int(user_id or project.user_id),
                kind=kind,
                filename=filename,
                size=size,
                sha256=sha,
                file_count=count,
                note=note[:400],
                created_at=utcnow().isoformat(),
            )
            log.info(
                "backup created: project=%s id=%s size=%s files=%s",
                project.id, rec.id, human_size(size), count,
            )
            await self.prune(project.id, keep=CFG.backup_keep_per_project)
            return rec

    # ── queries ───────────────────────────────────────────────────────────
    async def get(self, backup_id: int) -> BackupRecord | None:
        row = await self._db.fetchone(
            "SELECT * FROM backups WHERE id = ?", (int(backup_id),)
        )
        return BackupRecord.from_row(row) if row else None

    async def list_for_project(
        self, project_id: int, *, limit: int = 50, offset: int = 0
    ) -> list[BackupRecord]:
        rows = await self._db.fetchall(
            """
            SELECT * FROM backups WHERE project_id = ?
            ORDER BY id DESC LIMIT ? OFFSET ?
            """,
            (int(project_id), int(limit), int(offset)),
        )
        return [BackupRecord.from_row(r) for r in rows]

    async def count_for_project(self, project_id: int) -> int:
        row = await self._db.fetchone(
            "SELECT COUNT(*) AS n FROM backups WHERE project_id = ?",
            (int(project_id),),
        )
        return int(row["n"]) if row else 0

    async def total_size_for_user(self, user_id: int) -> int:
        row = await self._db.fetchone(
            """
            SELECT COALESCE(SUM(b.size), 0) AS total
            FROM backups b JOIN projects p ON p.id = b.project_id
            WHERE p.user_id = ?
            """,
            (int(user_id),),
        )
        return int(row["total"]) if row else 0

    # ── integrity ─────────────────────────────────────────────────────────
    @staticmethod
    def _verify_archive(path: Path, expected: str) -> tuple[bool, str]:
        if not path.is_file():
            return False, "archive file is missing"
        digest = hashlib.sha256()
        try:
            with path.open("rb") as fh:
                for block in iter(lambda: fh.read(1 << 20), b""):
                    digest.update(block)
        except OSError as exc:
            return False, f"unreadable: {exc}"
        if expected and digest.hexdigest() != expected:
            return False, "checksum mismatch"
        try:
            with tarfile.open(path, "r:gz") as tar:
                for member in tar:
                    name = Path(member.name)
                    if name.is_absolute() or ".." in name.parts:
                        return False, f"unsafe member: {member.name}"
        except tarfile.TarError as exc:
            return False, f"corrupt archive: {exc}"
        return True, "ok"

    async def verify(self, rec: BackupRecord) -> tuple[bool, str]:
        return await asyncio.to_thread(
            self._verify_archive, self.path_of(rec), rec.sha256
        )

    # ── restore ───────────────────────────────────────────────────────────
    @staticmethod
    def _extract_to(path: Path, staging: Path) -> int:
        staging.mkdir(parents=True, exist_ok=True)
        extracted = 0
        with tarfile.open(path, "r:gz") as tar:
            for member in tar:
                name = Path(member.name)
                if name.is_absolute() or ".." in name.parts:
                    raise BackupError(f"Unsafe path in archive: {member.name}")
                target = (staging / name).resolve()
                if not str(target).startswith(str(staging.resolve())):
                    raise BackupError(f"Path escape blocked: {member.name}")
                tar.extract(member, staging)  # nosec - validated above
                extracted += 1
        return extracted

    async def restore(
        self,
        project: "ProjectRecord",
        rec: BackupRecord,
        *,
        make_safety_copy: bool = True,
    ) -> str:
        if rec.project_id != project.id:
            raise BackupError("That snapshot belongs to a different project.")

        async with self._lock(project.id):
            archive = self.path_of(rec)
            ok, reason = await asyncio.to_thread(
                self._verify_archive, archive, rec.sha256
            )
            if not ok:
                # B15: bail out *before* touching the live tree.
                raise BackupError(f"Snapshot is not restorable ({reason}).")

            was_running = await self._processes.is_running(project.id)
            if was_running:
                await self._processes.stop(project.id, reason="restore")

            if make_safety_copy:
                with contextlib.suppress(BackupError):
                    await self.create(
                        project,
                        kind=BACKUP_KIND_PRE_RESTORE,
                        note=f"before restoring #{rec.id}",
                        enforce_quota=False,
                    )

            staging = project.path.parent / f".restore-{project.id}-{os.getpid()}"
            retired = project.path.parent / f".old-{project.id}-{int(time.time())}"
            try:
                if staging.exists():
                    await asyncio.to_thread(shutil.rmtree, staging, True)
                count = await asyncio.to_thread(self._extract_to, archive, staging)

                if project.path.exists():
                    await asyncio.to_thread(os.replace, project.path, retired)
                await asyncio.to_thread(os.replace, staging, project.path)
            except Exception as exc:
                # Roll back if the swap failed halfway through.
                if retired.exists() and not project.path.exists():
                    with contextlib.suppress(OSError):
                        os.replace(retired, project.path)
                raise BackupError(f"Restore failed: {exc}") from exc
            finally:
                for junk in (staging, retired):
                    if junk.exists():
                        await asyncio.to_thread(shutil.rmtree, junk, True)

            await self._projects.set_status(project.id, ProjectStatus.STOPPED)
            self._quotas.invalidate_storage(project.user_id)
            log.info(
                "restored project=%s from backup=%s (%s files)",
                project.id, rec.id, count,
            )

            if was_running:
                with contextlib.suppress(Exception):
                    await self._processes.start(project.id)

            return f"Restored {count} entries from snapshot #{rec.id}."

    # ── deletion / retention ──────────────────────────────────────────────
    async def delete(self, rec: BackupRecord) -> bool:
        path = self.path_of(rec)
        with contextlib.suppress(OSError):
            if path.exists():
                path.unlink()
        await self._db.execute("DELETE FROM backups WHERE id = ?", (rec.id,))
        proj = await self._projects.get(rec.project_id)
        if proj:
            self._quotas.invalidate_storage(proj.user_id)
        return True

    async def prune(self, project_id: int, *, keep: int = 5) -> int:
        keep = max(1, int(keep))
        rows = await self._db.fetchall(
            """
            SELECT * FROM backups
            WHERE project_id = ? AND kind != ?
            ORDER BY id DESC
            """,
            (int(project_id), BACKUP_KIND_PRE_RESTORE),
        )
        removed = 0
        for row in rows[keep:]:
            await self.delete(BackupRecord.from_row(row))
            removed += 1
        if removed:
            log.info("pruned %s old backups for project=%s", removed, project_id)
        return removed

    async def purge_project(self, project_id: int) -> int:
        rows = await self._db.fetchall(
            "SELECT * FROM backups WHERE project_id = ?", (int(project_id),)
        )
        for row in rows:
            await self.delete(BackupRecord.from_row(row))
        with contextlib.suppress(OSError):
            shutil.rmtree(self.dir_for(project_id), ignore_errors=True)
        return len(rows)

    # ── scheduled sweep ───────────────────────────────────────────────────
    async def auto_backup_sweep(self) -> dict[str, int]:
        """Snapshot every project that opted in and is due."""
        stats = {"checked": 0, "created": 0, "skipped": 0, "failed": 0}
        cutoff = utcnow() - timedelta(hours=CFG.auto_backup_interval_hours)
        projects = await self._projects.list_all(include_archived=False)
        for project in projects:
            stats["checked"] += 1
            if not project.config.get("auto_backup", False):
                stats["skipped"] += 1
                continue
            last = await self._db.fetchone(
                """
                SELECT created_at FROM backups
                WHERE project_id = ? AND kind = ?
                ORDER BY id DESC LIMIT 1
                """,
                (project.id, BACKUP_KIND_AUTO),
            )
            if last and parse_ts(last["created_at"]) > cutoff:
                stats["skipped"] += 1
                continue
            try:
                await self.create(
                    project,
                    kind=BACKUP_KIND_AUTO,
                    note="scheduled snapshot",
                    enforce_quota=False,
                )
                stats["created"] += 1
            except Exception as exc:  # noqa: BLE001 - sweep must never die
                log.warning("auto-backup failed for %s: %s", project.id, exc)
                stats["failed"] += 1
            await asyncio.sleep(0)  # yield between heavy jobs
        return stats


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 36 — SANDBOXED FILE MANAGER
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B3   the old file browser joined user input straight onto the project path,
#         so "../../etc/passwd" escaped the sandbox.  Every entry point now goes
#         through FileService.resolve(), which resolves symlinks and asserts
#         containment.
#    B9   read_text() loaded whole files into RAM regardless of size.
#    B18  delete() happily removed the project root itself.
# ═══════════════════════════════════════════════════════════════════════════════

TEXT_SUFFIXES = {
    ".py", ".txt", ".md", ".json", ".yml", ".yaml", ".toml", ".ini", ".cfg",
    ".env", ".sh", ".bash", ".js", ".ts", ".jsx", ".tsx", ".html", ".htm",
    ".css", ".scss", ".sql", ".xml", ".csv", ".log", ".conf", ".properties",
    ".gitignore", ".dockerignore", ".rs", ".go", ".java", ".rb", ".php", ".c",
    ".h", ".cpp", ".hpp", ".lua", ".pl", ".r", ".kt", ".swift", ".dart",
}
_LANG_BY_SUFFIX = {
    ".py": "python", ".js": "javascript", ".ts": "typescript", ".json": "json",
    ".yml": "yaml", ".yaml": "yaml", ".sh": "bash", ".bash": "bash",
    ".html": "html", ".css": "css", ".sql": "sql", ".md": "markdown",
    ".toml": "toml", ".xml": "xml", ".go": "go", ".rs": "rust",
    ".java": "java", ".rb": "ruby", ".php": "php", ".c": "c", ".cpp": "cpp",
}
_ICON_BY_SUFFIX = {
    ".py": "🐍", ".js": "📜", ".ts": "📘", ".json": "🧾", ".md": "📝",
    ".txt": "📄", ".yml": "⚙️", ".yaml": "⚙️", ".toml": "⚙️", ".ini": "⚙️",
    ".env": "🔑", ".sh": "🖥", ".sql": "🗃", ".log": "📊", ".zip": "🗜",
    ".tar": "🗜", ".gz": "🗜", ".png": "🖼", ".jpg": "🖼", ".jpeg": "🖼",
    ".gif": "🖼", ".mp3": "🎵", ".mp4": "🎬", ".pdf": "📕", ".db": "🗄",
    ".sqlite": "🗄", ".sqlite3": "🗄",
}


class FileServiceError(RuntimeError):
    """User-facing file operation failure."""


@dataclass(slots=True)
class FileEntry:
    name: str
    rel: str
    is_dir: bool
    size: int
    mtime: float
    is_link: bool = False

    @property
    def suffix(self) -> str:
        return Path(self.name).suffix.lower()

    @property
    def icon(self) -> str:
        if self.is_link:
            return "🔗"
        if self.is_dir:
            return "📁"
        return _ICON_BY_SUFFIX.get(self.suffix, "📄")

    @property
    def editable(self) -> bool:
        return (
            not self.is_dir
            and not self.is_link
            and self.size <= CFG.max_editable_bytes
            and (self.suffix in TEXT_SUFFIXES or not self.suffix)
        )

    @property
    def lang(self) -> str:
        return _LANG_BY_SUFFIX.get(self.suffix, "")

    def display(self) -> str:
        if self.is_dir:
            return f"{self.icon} {self.name}/"
        return f"{self.icon} {self.name} · {human_size(self.size)}"

    def sort_key(self) -> tuple[int, str]:
        return (0 if self.is_dir else 1, self.name.lower())


class FileService:
    """All filesystem access for a project passes through this class."""

    def __init__(self, projects: "ProjectRepository", quotas: "QuotaManager") -> None:
        self._projects = projects
        self._quotas = quotas

    # ── containment ───────────────────────────────────────────────────────
    @staticmethod
    def resolve(root: Path, rel: str | os.PathLike[str] | None) -> Path:
        """Resolve *rel* inside *root*, refusing any escape (fixes B3)."""
        base = Path(root).resolve(strict=False)
        raw = str(rel or "").strip().replace("\\", "/").lstrip("/")
        if raw in {"", ".", "./"}:
            return base
        if "\x00" in raw:
            raise FileServiceError("Invalid path.")
        candidate = (base / raw).resolve(strict=False)
        try:
            candidate.relative_to(base)
        except ValueError:
            raise FileServiceError("Path is outside the project sandbox.") from None
        return candidate

    @staticmethod
    def rel_of(root: Path, path: Path) -> str:
        try:
            rel = path.resolve(strict=False).relative_to(Path(root).resolve(strict=False))
        except ValueError:
            return ""
        return "" if str(rel) == "." else str(rel)

    @staticmethod
    def parent_of(rel: str) -> str:
        parent = str(Path(rel).parent)
        return "" if parent in {".", "/"} else parent

    # ── listing ───────────────────────────────────────────────────────────
    async def list_dir(
        self, root: Path, rel: str = "", *, show_hidden: bool = False
    ) -> list[FileEntry]:
        target = self.resolve(root, rel)
        if not target.exists():
            raise FileServiceError("That folder no longer exists.")
        if not target.is_dir():
            raise FileServiceError("That path is a file, not a folder.")

        def _scan() -> list[FileEntry]:
            out: list[FileEntry] = []
            with os.scandir(target) as it:
                for entry in it:
                    if not show_hidden and entry.name.startswith("."):
                        if entry.name not in {".env", ".gitignore"}:
                            continue
                    try:
                        st = entry.stat(follow_symlinks=False)
                    except OSError:
                        continue
                    out.append(
                        FileEntry(
                            name=entry.name,
                            rel=self.rel_of(root, Path(entry.path)),
                            is_dir=entry.is_dir(follow_symlinks=False),
                            size=int(st.st_size),
                            mtime=float(st.st_mtime),
                            is_link=entry.is_symlink(),
                        )
                    )
            out.sort(key=lambda e: e.sort_key())
            return out

        return await asyncio.to_thread(_scan)

    async def stat(self, root: Path, rel: str) -> FileEntry:
        target = self.resolve(root, rel)
        if not target.exists():
            raise FileServiceError("File not found.")
        st = target.stat()
        return FileEntry(
            name=target.name,
            rel=self.rel_of(root, target),
            is_dir=target.is_dir(),
            size=int(st.st_size),
            mtime=float(st.st_mtime),
            is_link=target.is_symlink(),
        )

    async def tree(
        self, root: Path, rel: str = "", *, depth: int = 3, limit: int = 400
    ) -> str:
        start = self.resolve(root, rel)
        lines: list[str] = []

        def _walk(node: Path, prefix: str, level: int) -> None:
            if level > depth or len(lines) >= limit:
                return
            try:
                children = sorted(
                    (c for c in node.iterdir() if c.name not in BACKUP_EXCLUDE_DIRS),
                    key=lambda c: (not c.is_dir(), c.name.lower()),
                )
            except OSError:
                return
            for i, child in enumerate(children):
                if len(lines) >= limit:
                    lines.append(f"{prefix}… (truncated)")
                    return
                last = i == len(children) - 1
                elbow = "└── " if last else "├── "
                suffix = "/" if child.is_dir() else ""
                lines.append(f"{prefix}{elbow}{child.name}{suffix}")
                if child.is_dir() and not child.is_symlink():
                    _walk(child, prefix + ("    " if last else "│   "), level + 1)

        await asyncio.to_thread(_walk, start, "", 1)
        header = start.name + "/" if start != Path(root) else "."
        return "\n".join([header, *lines]) or header

    async def disk_usage(self, root: Path) -> tuple[int, int]:
        """Return (total_bytes, file_count) for the whole tree."""

        def _du() -> tuple[int, int]:
            total = 0
            count = 0
            for dirpath, dirnames, filenames in os.walk(root, onerror=lambda _: None):
                dirnames[:] = [d for d in dirnames if d not in {".git"}]
                for name in filenames:
                    with contextlib.suppress(OSError):
                        total += os.lstat(os.path.join(dirpath, name)).st_size
                        count += 1
            return total, count

        return await asyncio.to_thread(_du)

    # ── reading & writing ─────────────────────────────────────────────────
    async def read_text(
        self, root: Path, rel: str, *, max_bytes: int | None = None
    ) -> tuple[str, bool]:
        """Return (text, truncated).  Fixes B9 by hard-capping the read."""
        target = self.resolve(root, rel)
        if not target.is_file():
            raise FileServiceError("Not a readable file.")
        cap = int(max_bytes or CFG.max_editable_bytes)

        def _read() -> tuple[str, bool]:
            with target.open("rb") as fh:
                raw = fh.read(cap + 1)
            truncated = len(raw) > cap
            raw = raw[:cap]
            if b"\x00" in raw[:4096]:
                raise FileServiceError("Binary files cannot be shown as text.")
            return raw.decode("utf-8", errors="replace"), truncated

        return await asyncio.to_thread(_read)

    async def tail_text(self, root: Path, rel: str, *, lines: int = 100) -> str:
        target = self.resolve(root, rel)
        if not target.is_file():
            raise FileServiceError("Not a readable file.")

        def _tail() -> str:
            block = 8192
            with target.open("rb") as fh:
                fh.seek(0, os.SEEK_END)
                end = fh.tell()
                buf = b""
                while end > 0 and buf.count(b"\n") <= lines:
                    step = min(block, end)
                    end -= step
                    fh.seek(end)
                    buf = fh.read(step) + buf
            text = buf.decode("utf-8", errors="replace")
            return "\n".join(text.splitlines()[-lines:])

        return await asyncio.to_thread(_tail)

    async def write_text(
        self, project: "ProjectRecord", rel: str, content: str
    ) -> FileEntry:
        target = self.resolve(project.path, rel)
        if target == project.path.resolve():
            raise FileServiceError("Refusing to overwrite the project root.")
        data = content.encode("utf-8")
        await self._quotas.check_upload(project.user_id, len(data))

        def _write() -> None:
            target.parent.mkdir(parents=True, exist_ok=True)
            tmp = target.with_name(target.name + ".tmp~")
            tmp.write_bytes(data)
            tmp.replace(target)  # atomic within the same filesystem

        await asyncio.to_thread(_write)
        self._quotas.invalidate_storage(project.user_id)
        return await self.stat(project.path, self.rel_of(project.path, target))

    async def write_bytes(
        self, project: "ProjectRecord", rel: str, data: bytes
    ) -> FileEntry:
        target = self.resolve(project.path, rel)
        await self._quotas.check_upload(project.user_id, len(data))

        def _write() -> None:
            target.parent.mkdir(parents=True, exist_ok=True)
            tmp = target.with_name(target.name + ".tmp~")
            tmp.write_bytes(data)
            tmp.replace(target)

        await asyncio.to_thread(_write)
        self._quotas.invalidate_storage(project.user_id)
        return await self.stat(project.path, self.rel_of(project.path, target))

    # ── mutation ──────────────────────────────────────────────────────────
    async def mkdir(self, root: Path, rel: str, name: str) -> str:
        clean = sanitize_filename(name)
        if not clean:
            raise FileServiceError("Invalid folder name.")
        target = self.resolve(root, str(Path(rel) / clean))
        if target.exists():
            raise FileServiceError("A file or folder with that name exists.")
        await asyncio.to_thread(target.mkdir, 0o755, True, True)
        return self.rel_of(root, target)

    async def touch(self, root: Path, rel: str, name: str) -> str:
        clean = sanitize_filename(name)
        if not clean:
            raise FileServiceError("Invalid file name.")
        target = self.resolve(root, str(Path(rel) / clean))
        if target.exists():
            raise FileServiceError("That file already exists.")

        def _create() -> None:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.touch(0o644)

        await asyncio.to_thread(_create)
        return self.rel_of(root, target)

    async def delete(self, project: "ProjectRecord", rel: str) -> str:
        target = self.resolve(project.path, rel)
        if target == project.path.resolve():
            # B18: the root must survive deletions.
            raise FileServiceError("You cannot delete the project root.")
        if not target.exists() and not target.is_symlink():
            raise FileServiceError("That path no longer exists.")
        is_dir = target.is_dir() and not target.is_symlink()

        def _remove() -> None:
            if is_dir:
                shutil.rmtree(target, ignore_errors=False)
            else:
                target.unlink()

        try:
            await asyncio.to_thread(_remove)
        except OSError as exc:
            raise FileServiceError(f"Delete failed: {exc}") from exc
        self._quotas.invalidate_storage(project.user_id)
        return f"Deleted {'folder' if is_dir else 'file'} <code>{html_escape(rel)}</code>."

    async def rename(self, project: "ProjectRecord", rel: str, new_name: str) -> str:
        source = self.resolve(project.path, rel)
        if source == project.path.resolve():
            raise FileServiceError("You cannot rename the project root.")
        clean = sanitize_filename(new_name)
        if not clean:
            raise FileServiceError("Invalid name.")
        dest = self.resolve(project.path, str(Path(rel).parent / clean))
        if dest.exists():
            raise FileServiceError("A file with that name already exists.")
        await asyncio.to_thread(os.replace, source, dest)
        return self.rel_of(project.path, dest)

    async def move(self, project: "ProjectRecord", rel: str, dest_rel: str) -> str:
        source = self.resolve(project.path, rel)
        dest_dir = self.resolve(project.path, dest_rel)
        if source == project.path.resolve():
            raise FileServiceError("You cannot move the project root.")
        if not dest_dir.is_dir():
            raise FileServiceError("Destination is not a folder.")
        if dest_dir.is_relative_to(source):
            raise FileServiceError("Cannot move a folder inside itself.")
        dest = dest_dir / source.name
        if dest.exists():
            raise FileServiceError("Destination already contains that name.")
        await asyncio.to_thread(shutil.move, str(source), str(dest))
        return self.rel_of(project.path, dest)

    async def copy(self, project: "ProjectRecord", rel: str, dest_rel: str) -> str:
        source = self.resolve(project.path, rel)
        dest_dir = self.resolve(project.path, dest_rel)
        dest = dest_dir / source.name
        if dest.exists():
            dest = dest_dir / f"copy-{source.name}"

        def _copy() -> None:
            if source.is_dir():
                shutil.copytree(source, dest, symlinks=True)
            else:
                shutil.copy2(source, dest)

        await asyncio.to_thread(_copy)
        self._quotas.invalidate_storage(project.user_id)
        return self.rel_of(project.path, dest)

    # ── export ────────────────────────────────────────────────────────────
    async def zip_path(self, root: Path, rel: str = "") -> Path:
        source = self.resolve(root, rel)
        stamp = utcnow().strftime("%Y%m%d-%H%M%S")
        name = f"{slugify(source.name or 'project')}-{stamp}"
        out_base = Path(CFG.tmp_dir) / name
        out_base.parent.mkdir(parents=True, exist_ok=True)

        def _zip() -> Path:
            if source.is_dir():
                return Path(shutil.make_archive(str(out_base), "zip", source))
            archive = out_base.with_suffix(".zip")
            with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
                zf.write(source, arcname=source.name)
            return archive

        return await asyncio.to_thread(_zip)

    async def search(
        self, root: Path, needle: str, *, max_hits: int = 60
    ) -> list[tuple[str, int, str]]:
        """Grep-lite: returns (relative_path, line_number, line)."""
        pattern = needle.lower()
        if len(pattern) < 2:
            raise FileServiceError("Search term is too short.")

        def _grep() -> list[tuple[str, int, str]]:
            hits: list[tuple[str, int, str]] = []
            for path in Path(root).rglob("*"):
                if len(hits) >= max_hits:
                    break
                rel = path.relative_to(root)
                if BackupManager._should_skip(rel) or not path.is_file():
                    continue
                if path.suffix.lower() not in TEXT_SUFFIXES:
                    continue
                if path.stat().st_size > CFG.max_grep_bytes:
                    continue
                with contextlib.suppress(OSError, UnicodeDecodeError):
                    with path.open("r", encoding="utf-8", errors="replace") as fh:
                        for n, line in enumerate(fh, 1):
                            if pattern in line.lower():
                                hits.append((str(rel), n, line.strip()[:200]))
                                if len(hits) >= max_hits:
                                    break
            return hits

        return await asyncio.to_thread(_grep)


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 37 — UPLOAD INGESTION & ARCHIVE EXTRACTION
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B5   zip extraction used extractall() with no member validation, so a
#         crafted "zip slip" archive could write anywhere on disk.
#    B10  the uncompressed size was never checked, allowing zip bombs.
#    B21  uploads of a folder-wrapped project left everything one level deep,
#         so the entrypoint detector never found main.py.
# ═══════════════════════════════════════════════════════════════════════════════

ARCHIVE_SUFFIXES = {".zip", ".tar", ".gz", ".tgz", ".bz2", ".xz"}
ENTRYPOINT_CANDIDATES = (
    "main.py", "bot.py", "app.py", "run.py", "start.py", "index.py",
    "__main__.py", "server.py", "index.js", "app.js", "main.js", "bot.js",
)
FORBIDDEN_UPLOAD_NAMES = {"id_rsa", "id_ed25519", ".ssh", ".aws", ".netrc"}


@dataclass(slots=True)
class IngestResult:
    files_written: int
    bytes_written: int
    entrypoint: str | None
    warnings: list[str] = field(default_factory=list)

    def render(self) -> str:
        lines = [
            f"📥 Imported <b>{self.files_written}</b> files "
            f"({human_size(self.bytes_written)})."
        ]
        if self.entrypoint:
            lines.append(f"🎯 Entrypoint detected: <code>{self.entrypoint}</code>")
        else:
            lines.append("⚠️ No entrypoint detected — set one in project settings.")
        for warn in self.warnings[:5]:
            lines.append(f"• {html_escape(warn)}")
        return "\n".join(lines)


class UploadService:
    """Downloads Telegram documents and unpacks them into a project safely."""

    def __init__(
        self,
        bot: Any,
        files: FileService,
        projects: "ProjectRepository",
        quotas: "QuotaManager",
    ) -> None:
        self._bot = bot
        self._files = files
        self._projects = projects
        self._quotas = quotas

    # ── download ──────────────────────────────────────────────────────────
    async def download(self, document: Any) -> Path:
        size = int(getattr(document, "file_size", 0) or 0)
        if size > CFG.max_upload_bytes:
            raise FileServiceError(
                f"File is too large ({human_size(size)}); "
                f"limit is {human_size(CFG.max_upload_bytes)}."
            )
        tmp_dir = Path(CFG.tmp_dir) / f"upload-{uuid.uuid4().hex[:12]}"
        tmp_dir.mkdir(parents=True, exist_ok=True)
        name = sanitize_filename(getattr(document, "file_name", "") or "upload.bin")
        dest = tmp_dir / (name or "upload.bin")
        file = await self._bot.get_file(document.file_id)
        await self._bot.download_file(file.file_path, destination=dest)
        if not dest.exists():
            raise FileServiceError("Telegram download failed; please retry.")
        return dest

    # ── validation helpers ────────────────────────────────────────────────
    @staticmethod
    def _validate_member_name(name: str) -> str:
        clean = name.replace("\\", "/").strip()
        path = PurePosixPath(clean)
        if path.is_absolute() or ".." in path.parts:
            raise FileServiceError(f"Blocked unsafe archive member: {name}")
        if any(part in FORBIDDEN_UPLOAD_NAMES for part in path.parts):
            raise FileServiceError(f"Blocked sensitive path: {name}")
        return str(path)

    @staticmethod
    def _zip_manifest(path: Path) -> tuple[list[zipfile.ZipInfo], int]:
        with zipfile.ZipFile(path) as zf:
            infos = [i for i in zf.infolist() if not i.is_dir()]
        total = sum(i.file_size for i in infos)
        return infos, total

    # ── extraction ────────────────────────────────────────────────────────
    def _extract_zip(self, archive: Path, dest: Path, budget: int) -> tuple[int, int]:
        written = 0
        total = 0
        dest_root = dest.resolve()
        with zipfile.ZipFile(archive) as zf:
            for info in zf.infolist():
                safe = self._validate_member_name(info.filename)
                target = (dest / safe).resolve()
                # B5: containment check on every single member.
                if not str(target).startswith(str(dest_root)):
                    raise FileServiceError(f"Path escape blocked: {info.filename}")
                if info.is_dir():
                    target.mkdir(parents=True, exist_ok=True)
                    continue
                total += info.file_size
                if total > budget:
                    # B10: refuse decompression bombs.
                    raise FileServiceError(
                        f"Archive expands beyond the allowed "
                        f"{human_size(budget)} limit."
                    )
                target.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(info) as src, target.open("wb") as out:
                    shutil.copyfileobj(src, out, 1 << 18)
                written += 1
        return written, total

    def _extract_tar(self, archive: Path, dest: Path, budget: int) -> tuple[int, int]:
        written = 0
        total = 0
        dest_root = dest.resolve()
        with tarfile.open(archive, "r:*") as tar:
            for member in tar:
                safe = self._validate_member_name(member.name)
                target = (dest / safe).resolve()
                if not str(target).startswith(str(dest_root)):
                    raise FileServiceError(f"Path escape blocked: {member.name}")
                if member.isdir():
                    target.mkdir(parents=True, exist_ok=True)
                    continue
                if member.issym() or member.islnk():
                    continue  # links inside uploads are never trustworthy
                if not member.isfile():
                    continue
                total += member.size
                if total > budget:
                    raise FileServiceError(
                        f"Archive expands beyond the allowed "
                        f"{human_size(budget)} limit."
                    )
                src = tar.extractfile(member)
                if src is None:
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                with src, target.open("wb") as out:
                    shutil.copyfileobj(out=out, fsrc=src, length=1 << 18) \
                        if False else shutil.copyfileobj(src, out, 1 << 18)
                written += 1
        return written, total

    @staticmethod
    def _flatten_single_root(dest: Path) -> None:
        """If the archive wrapped everything in one folder, lift it up (B21)."""
        entries = [p for p in dest.iterdir() if p.name not in {"__MACOSX"}]
        if len(entries) != 1 or not entries[0].is_dir():
            return
        inner = entries[0]
        for child in list(inner.iterdir()):
            target = dest / child.name
            if target.exists():
                return  # collision: leave the structure alone
        for child in list(inner.iterdir()):
            shutil.move(str(child), str(dest / child.name))
        with contextlib.suppress(OSError):
            inner.rmdir()

    @staticmethod
    def detect_entrypoint(root: Path) -> str | None:
        for name in ENTRYPOINT_CANDIDATES:
            if (root / name).is_file():
                return name
        matches = sorted(
            (p for p in root.rglob("*.py") if "test" not in p.name.lower()),
            key=lambda p: (len(p.relative_to(root).parts), p.name),
        )
        for candidate in matches[:20]:
            with contextlib.suppress(OSError, UnicodeDecodeError):
                head = candidate.read_text("utf-8", errors="ignore")[:4000]
                if "__main__" in head or "run_polling" in head or "app.run" in head:
                    return str(candidate.relative_to(root))
        return str(matches[0].relative_to(root)) if matches else None

    @staticmethod
    def _scan_warnings(root: Path) -> list[str]:
        warnings: list[str] = []
        if (root / "requirements.txt").is_file():
            with contextlib.suppress(OSError):
                lines = (root / "requirements.txt").read_text(
                    "utf-8", errors="ignore"
                ).splitlines()
                if len(lines) > 200:
                    warnings.append("requirements.txt is unusually large.")
        else:
            warnings.append("No requirements.txt found — dependencies won't install.")
        for risky in ("id_rsa", "credentials.json", "serviceAccount.json"):
            if (root / risky).exists():
                warnings.append(f"Sensitive-looking file present: {risky}")
        if (root / ".env").is_file():
            warnings.append("A .env file was uploaded; values are visible to admins.")
        return warnings

    # ── public API ────────────────────────────────────────────────────────
    async def ingest(
        self,
        project: "ProjectRecord",
        document: Any,
        *,
        rel_dir: str = "",
        replace: bool = False,
    ) -> IngestResult:
        declared = int(getattr(document, "file_size", 0) or 0)
        await self._quotas.check_upload(project.user_id, declared)

        archive = await self.download(document)
        staging = archive.parent / "unpacked"
        staging.mkdir(parents=True, exist_ok=True)
        suffix = "".join(archive.suffixes[-2:]).lower()
        budget = min(CFG.max_extract_bytes, CFG.max_upload_bytes * 20)

        try:
            if archive.suffix.lower() == ".zip":
                written, total = await asyncio.to_thread(
                    self._extract_zip, archive, staging, budget
                )
            elif suffix.endswith((".tar", ".tar.gz", ".tgz", ".tar.bz2", ".tar.xz")) \
                    or archive.suffix.lower() in {".tar", ".tgz"}:
                written, total = await asyncio.to_thread(
                    self._extract_tar, archive, staging, budget
                )
            else:
                # Plain single-file upload.
                target_name = sanitize_filename(archive.name)
                shutil.copy2(archive, staging / target_name)
                written, total = 1, archive.stat().st_size

            await asyncio.to_thread(self._flatten_single_root, staging)
            await self._quotas.check_upload(project.user_id, total)

            dest_root = self._files.resolve(project.path, rel_dir)
            if replace and dest_root == project.path.resolve():
                await asyncio.to_thread(shutil.rmtree, dest_root, True)
                dest_root.mkdir(parents=True, exist_ok=True)

            def _merge() -> None:
                for item in staging.iterdir():
                    target = dest_root / item.name
                    if item.is_dir():
                        shutil.copytree(item, target, dirs_exist_ok=True)
                    else:
                        target.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(item, target)

            await asyncio.to_thread(_merge)

            entry = await asyncio.to_thread(self.detect_entrypoint, project.path)
            warnings = await asyncio.to_thread(self._scan_warnings, project.path)
            if entry and not project.entrypoint:
                await self._projects.update_fields(project.id, entrypoint=entry)

            self._quotas.invalidate_storage(project.user_id)
            return IngestResult(written, total, entry, warnings)
        finally:
            with contextlib.suppress(OSError):
                shutil.rmtree(archive.parent, ignore_errors=True)


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 38 — GIT INTEGRATION
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B6   the remote URL was interpolated into a shell string, allowing command
#         injection via "https://x;rm -rf /".  All git calls are argv lists now.
#    B17  access tokens were echoed back into chat and stored in plain config.
# ═══════════════════════════════════════════════════════════════════════════════

_GIT_URL_RE = re.compile(
    r"^(?:https?://|git@)"
    r"(?P<host>[A-Za-z0-9._-]+)"
    r"[:/](?P<owner>[A-Za-z0-9._-]+)/(?P<repo>[A-Za-z0-9._-]+?)(?:\.git)?/?$"
)
_ALLOWED_GIT_HOSTS = {
    "github.com", "gitlab.com", "bitbucket.org", "codeberg.org", "git.sr.ht",
}


@dataclass(slots=True)
class GitInfo:
    url: str
    host: str
    owner: str
    repo: str

    @property
    def display(self) -> str:
        return f"{self.owner}/{self.repo}"

    def with_token(self, token: str) -> str:
        if not token:
            return self.url
        return f"https://x-access-token:{token}@{self.host}/{self.owner}/{self.repo}.git"


class GitError(RuntimeError):
    """Git operation failed; message is safe to show to the user."""


class GitService:
    def __init__(self, projects: "ProjectRepository") -> None:
        self._projects = projects

    # ── parsing ───────────────────────────────────────────────────────────
    @staticmethod
    def parse_url(raw: str) -> GitInfo:
        url = (raw or "").strip()
        if not url:
            raise GitError("Please provide a repository URL.")
        if any(ch in url for ch in ";|&`$\n\r<>"):
            raise GitError("That URL contains illegal characters.")
        m = _GIT_URL_RE.match(url)
        if not m:
            raise GitError(
                "Unrecognised repository URL. Expected e.g. "
                "https://github.com/owner/repo"
            )
        host = m.group("host").lower()
        if CFG.git_host_allowlist and host not in _ALLOWED_GIT_HOSTS:
            raise GitError(f"Host {host} is not on the allowed list.")
        return GitInfo(
            url=f"https://{host}/{m.group('owner')}/{m.group('repo')}.git",
            host=host,
            owner=m.group("owner"),
            repo=m.group("repo"),
        )

    @staticmethod
    def redact(text: str) -> str:
        """Strip credentials out of git output before it reaches chat (B17)."""
        text = re.sub(r"https://[^@\s/]+:[^@\s/]+@", "https://***@", text)
        return re.sub(r"(gh[pousr]_|glpat-)[A-Za-z0-9_-]{10,}", r"\1***", text)

    # ── command runner ────────────────────────────────────────────────────
    async def _git(
        self, *args: str, cwd: Path | None = None, timeout: int = 180
    ) -> tuple[int, str]:
        cmd = [
            CFG.git_binary, "-c", "credential.helper=", "-c", "core.askPass=true",
            *args,
        ]
        env = dict(os.environ)
        env.update(
            {
                "GIT_TERMINAL_PROMPT": "0",
                "GIT_ASKPASS": "echo",
                "GCM_INTERACTIVE": "never",
                "LC_ALL": "C",
            }
        )
        try:
            proc = await asyncio.create_subprocess_exec(
                *cmd,
                cwd=str(cwd) if cwd else None,
                env=env,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.STDOUT,
            )
        except FileNotFoundError as exc:
            raise GitError("git is not installed on the host.") from exc
        try:
            out, _ = await asyncio.wait_for(proc.communicate(), timeout=timeout)
        except asyncio.TimeoutError:
            with contextlib.suppress(ProcessLookupError):
                proc.kill()
            raise GitError(f"git {args[0]} timed out after {timeout}s.") from None
        text = self.redact(out.decode("utf-8", errors="replace").strip())
        return int(proc.returncode or 0), text

    # ── operations ────────────────────────────────────────────────────────
    async def is_repo(self, path: Path) -> bool:
        return (path / ".git").exists()

    async def clone(
        self,
        info: GitInfo,
        dest: Path,
        *,
        branch: str | None = None,
        token: str = "",
        depth: int = 1,
    ) -> str:
        if dest.exists() and any(dest.iterdir()):
            raise GitError("Destination folder is not empty.")
        dest.mkdir(parents=True, exist_ok=True)
        args = ["clone", "--depth", str(max(1, depth)), "--single-branch"]
        if branch:
            args += ["--branch", shell_safe_ref(branch)]
        args += [info.with_token(token), str(dest)]
        code, out = await self._git(*args, timeout=CFG.git_clone_timeout)
        if code != 0:
            with contextlib.suppress(OSError):
                shutil.rmtree(dest, ignore_errors=True)
            raise GitError(f"Clone failed:\n{out[-600:]}")
        # Never persist the tokenised remote on disk.
        await self._git("remote", "set-url", "origin", info.url, cwd=dest)
        return out or "Cloned successfully."

    async def pull(
        self, path: Path, *, token: str = "", info: GitInfo | None = None
    ) -> str:
        if not await self.is_repo(path):
            raise GitError("This project is not a git repository.")
        if token and info:
            await self._git("remote", "set-url", "origin",
                            info.with_token(token), cwd=path)
        try:
            code, out = await self._git(
                "pull", "--ff-only", "--no-rebase", cwd=path,
                timeout=CFG.git_pull_timeout,
            )
        finally:
            if token and info:
                await self._git("remote", "set-url", "origin", info.url, cwd=path)
        if code != 0:
            raise GitError(f"Pull failed:\n{out[-600:]}")
        return out or "Already up to date."

    async def checkout(self, path: Path, ref: str) -> str:
        code, out = await self._git("checkout", shell_safe_ref(ref), cwd=path)
        if code != 0:
            raise GitError(f"Checkout failed:\n{out[-400:]}")
        return out or f"Switched to {ref}."

    async def current_ref(self, path: Path) -> str:
        code, out = await self._git("rev-parse", "--abbrev-ref", "HEAD", cwd=path)
        return out if code == 0 else "unknown"

    async def head_commit(self, path: Path) -> tuple[str, str]:
        code, out = await self._git(
            "log", "-1", "--pretty=format:%h\x1f%s", cwd=path
        )
        if code != 0 or "\x1f" not in out:
            return "", ""
        sha, _, subject = out.partition("\x1f")
        return sha, subject

    async def status(self, path: Path) -> str:
        if not await self.is_repo(path):
            return "Not a git repository."
        branch = await self.current_ref(path)
        sha, subject = await self.head_commit(path)
        code, dirty = await self._git("status", "--porcelain", cwd=path)
        changed = len([ln for ln in dirty.splitlines() if ln.strip()]) if code == 0 else 0
        lines = [
            f"🌿 Branch: <code>{html_escape(branch)}</code>",
            f"🔖 Commit: <code>{html_escape(sha or '—')}</code> {html_escape(subject[:60])}",
            f"📝 Local changes: <b>{changed}</b>",
        ]
        return "\n".join(lines)

    async def recent_commits(self, path: Path, limit: int = 5) -> list[str]:
        code, out = await self._git(
            "log", f"-{max(1, min(limit, 20))}",
            "--pretty=format:%h %ad %s", "--date=short", cwd=path,
        )
        return out.splitlines() if code == 0 else []

    async def sync_project(
        self, project: "ProjectRecord", *, token: str = ""
    ) -> str:
        """Pull (or clone if absent) and report what changed."""
        remote = str(project.config.get("git_url") or "")
        if not remote:
            raise GitError("No repository is linked to this project.")
        info = self.parse_url(remote)
        if not await self.is_repo(project.path):
            tmp = project.path.parent / f".clone-{project.id}"
            await self.clone(info, tmp, token=token,
                             branch=project.config.get("git_branch") or None)
            for item in tmp.iterdir():
                shutil.move(str(item), str(project.path / item.name))
            shutil.rmtree(tmp, ignore_errors=True)
            return f"Cloned <b>{info.display}</b>."
        before, _ = await self.head_commit(project.path)
        out = await self.pull(project.path, token=token, info=info)
        after, subject = await self.head_commit(project.path)
        if before == after:
            return f"<b>{info.display}</b> is already up to date."
        await self._projects.merge_config(project.id, {"git_commit": after})
        return (
            f"Updated <b>{info.display}</b>: "
            f"<code>{before}</code> → <code>{after}</code>\n"
            f"<i>{html_escape(subject[:80])}</i>\n{html_escape(out[-300:])}"
        )


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 39 — PERIODIC TASK SCHEDULER
# ═══════════════════════════════════════════════════════════════════════════════
#  Replaces the old "while True: sleep(60)" god-loop, which died silently on the
#  first unhandled exception and took every maintenance job with it (bug B8).
# ═══════════════════════════════════════════════════════════════════════════════


@dataclass(slots=True)
class ScheduledTask:
    name: str
    interval: float
    fn: Callable[[], Awaitable[Any]]
    jitter: float = 0.0
    initial_delay: float = 0.0
    enabled: bool = True
    runs: int = 0
    failures: int = 0
    last_run: float = 0.0
    last_error: str = ""
    last_duration: float = 0.0

    def status_line(self) -> str:
        state = "🟢" if self.enabled else "⚪️"
        last = human_delta_ts(self.last_run) if self.last_run else "never"
        err = f" · ⚠️ {html_escape(self.last_error[:60])}" if self.last_error else ""
        return (
            f"{state} <b>{self.name}</b> · every {human_seconds(self.interval)} · "
            f"runs {self.runs} / fails {self.failures} · last {last}{err}"
        )


class Scheduler:
    """Supervises independent periodic jobs; one failure never stops another."""

    def __init__(self) -> None:
        self._tasks: dict[str, ScheduledTask] = {}
        self._runners: dict[str, asyncio.Task[None]] = {}
        self._running = False

    def register(
        self,
        name: str,
        interval: float,
        fn: Callable[[], Awaitable[Any]],
        *,
        jitter: float = 0.0,
        initial_delay: float = 0.0,
        enabled: bool = True,
    ) -> ScheduledTask:
        if name in self._tasks:
            raise ValueError(f"Task {name!r} is already registered.")
        task = ScheduledTask(
            name=name,
            interval=max(1.0, float(interval)),
            fn=fn,
            jitter=max(0.0, float(jitter)),
            initial_delay=max(0.0, float(initial_delay)),
            enabled=enabled,
        )
        self._tasks[name] = task
        if self._running and task.enabled:
            self._spawn(task)
        return task

    def _spawn(self, task: ScheduledTask) -> None:
        runner = asyncio.create_task(self._run_forever(task), name=f"sched:{task.name}")
        self._runners[task.name] = runner

    async def _run_forever(self, task: ScheduledTask) -> None:
        if task.initial_delay:
            await asyncio.sleep(task.initial_delay)
        while self._running and task.enabled:
            started = time.monotonic()
            try:
                await task.fn()
                task.last_error = ""
            except asyncio.CancelledError:
                raise
            except Exception as exc:  # noqa: BLE001 - jobs must not kill the loop
                task.failures += 1
                task.last_error = f"{type(exc).__name__}: {exc}"
                log.exception("scheduled task %s failed", task.name)
            finally:
                task.runs += 1
                task.last_run = time.time()
                task.last_duration = time.monotonic() - started
            delay = task.interval
            if task.jitter:
                delay += random.uniform(-task.jitter, task.jitter)
            await asyncio.sleep(max(1.0, delay))

    async def start(self) -> None:
        if self._running:
            return
        self._running = True
        for task in self._tasks.values():
            if task.enabled:
                self._spawn(task)
        log.info("scheduler started with %s tasks", len(self._runners))

    async def stop(self) -> None:
        self._running = False
        runners = list(self._runners.values())
        self._runners.clear()
        for runner in runners:
            runner.cancel()
        for runner in runners:
            with contextlib.suppress(asyncio.CancelledError, Exception):
                await runner
        log.info("scheduler stopped")

    async def trigger(self, name: str) -> str:
        task = self._tasks.get(name)
        if not task:
            raise KeyError(name)
        started = time.monotonic()
        try:
            await task.fn()
        except Exception as exc:  # noqa: BLE001
            task.failures += 1
            task.last_error = str(exc)
            return f"❌ {name} failed: {exc}"
        finally:
            task.runs += 1
            task.last_run = time.time()
            task.last_duration = time.monotonic() - started
        return f"✅ {name} finished in {task.last_duration:.2f}s"

    def toggle(self, name: str, enabled: bool | None = None) -> bool:
        task = self._tasks[name]
        task.enabled = (not task.enabled) if enabled is None else bool(enabled)
        if task.enabled and self._running and name not in self._runners:
            self._spawn(task)
        elif not task.enabled and name in self._runners:
            self._runners.pop(name).cancel()
        return task.enabled

    @property
    def tasks(self) -> list[ScheduledTask]:
        return sorted(self._tasks.values(), key=lambda t: t.name)

    def render(self) -> str:
        if not self._tasks:
            return "No scheduled tasks registered."
        head = f"⏱ <b>Scheduler</b> — {len(self._tasks)} tasks\n"
        return head + "\n".join(t.status_line() for t in self.tasks)


def install_default_jobs(
    scheduler: Scheduler,
    *,
    users: "UserRepository",
    projects: "ProjectRepository",
    quotas: "QuotaManager",
    backups: BackupManager,
    logs: "LogStore",
    watchdog: "Watchdog",
    db: "DB",
) -> None:
    """Wire the standard maintenance jobs onto a scheduler instance."""

    async def _watchdog_tick() -> None:
        await watchdog.tick()

    async def _quota_rollover() -> None:
        await quotas.rollover_expired()

    async def _premium_expiry() -> None:
        expired = await users.expire_premium()
        if expired:
            log.info("premium expired for %s users", expired)

    async def _log_rotation() -> None:
        await logs.rotate_all(max_bytes=CFG.log_rotate_bytes)
        await logs.purge_older_than(days=CFG.log_retention_days)

    async def _auto_backups() -> None:
        stats = await backups.auto_backup_sweep()
        log.info("auto-backup sweep: %s", stats)

    async def _tmp_cleanup() -> None:
        cutoff = time.time() - 3600 * 6
        tmp = Path(CFG.tmp_dir)
        tmp.mkdir(parents=True, exist_ok=True)
        for item in tmp.iterdir():
            with contextlib.suppress(OSError):
                if item.stat().st_mtime < cutoff:
                    if item.is_dir():
                        shutil.rmtree(item, ignore_errors=True)
                    else:
                        item.unlink()

    async def _db_maintenance() -> None:
        await db.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        await db.execute("PRAGMA optimize")

    async def _storage_recount() -> None:
        quotas.invalidate_all_storage()
        await quotas.refresh_storage_usage()

    scheduler.register("watchdog", CFG.watchdog_interval, _watchdog_tick, jitter=2)
    scheduler.register("quota_rollover", 900, _quota_rollover, initial_delay=30)
    scheduler.register("premium_expiry", 3600, _premium_expiry, initial_delay=60)
    scheduler.register("log_rotation", 1800, _log_rotation, initial_delay=120)
    scheduler.register("auto_backups", 3600, _auto_backups, initial_delay=300)
    scheduler.register("tmp_cleanup", 3600, _tmp_cleanup, initial_delay=180)
    scheduler.register("db_maintenance", 21600, _db_maintenance, initial_delay=600)
    scheduler.register("storage_recount", 7200, _storage_recount, initial_delay=900)


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 40 — NOTIFICATIONS, DELIVERY & BROADCASTS
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B11  broadcasts hammered the API with no throttling and aborted entirely on
#         the first blocked user.
#    B13  notifications ignored the user's per-event preferences.
#    B19  FloodWait was never honoured, causing cascading 429s.
# ═══════════════════════════════════════════════════════════════════════════════

EVENT_DEPLOY_OK = "deploy_ok"
EVENT_DEPLOY_FAIL = "deploy_fail"
EVENT_CRASH = "crash"
EVENT_RESTART = "restart"
EVENT_QUOTA = "quota"
EVENT_ADMIN = "admin"
EVENT_DIGEST = "digest"

_EVENT_ICONS = {
    EVENT_DEPLOY_OK: "🚀",
    EVENT_DEPLOY_FAIL: "💥",
    EVENT_CRASH: "🔥",
    EVENT_RESTART: "♻️",
    EVENT_QUOTA: "📊",
    EVENT_ADMIN: "🛡",
    EVENT_DIGEST: "🗞",
}


def _retry_after_seconds(exc: BaseException) -> float | None:
    """Extract a FloodWait delay from whatever the client library raised."""
    for attr in ("retry_after", "timeout"):
        value = getattr(exc, attr, None)
        if isinstance(value, (int, float)) and value > 0:
            return float(value)
    match = re.search(r"retry after (\d+)", str(exc), re.I)
    return float(match.group(1)) if match else None


def _is_unreachable(exc: BaseException) -> bool:
    text = str(exc).lower()
    return any(
        marker in text
        for marker in (
            "bot was blocked", "user is deactivated", "chat not found",
            "forbidden", "bot can't initiate", "user_is_blocked",
        )
    )


@dataclass(slots=True)
class BroadcastReport:
    total: int = 0
    sent: int = 0
    blocked: int = 0
    failed: int = 0
    elapsed: float = 0.0

    def render(self) -> str:
        rate = (self.sent / self.elapsed) if self.elapsed else 0.0
        return (
            "📣 <b>Broadcast finished</b>\n"
            f"• Recipients: <b>{self.total}</b>\n"
            f"• Delivered: <b>{self.sent}</b>\n"
            f"• Blocked/deactivated: <b>{self.blocked}</b>\n"
            f"• Failed: <b>{self.failed}</b>\n"
            f"• Took {self.elapsed:.1f}s ({rate:.1f} msg/s)"
        )


class Notifier:
    """Single choke-point for every outbound message the bot sends itself."""

    def __init__(
        self,
        bot: Any,
        users: "UserRepository",
        prefs: "PreferenceStore",
        db: "DB",
    ) -> None:
        self._bot = bot
        self._users = users
        self._prefs = prefs
        self._db = db
        self._sem = asyncio.Semaphore(CFG.notify_concurrency)
        self._last_sent: dict[int, float] = {}
        self._suppressed: dict[tuple[int, str], float] = {}

    # ── low level delivery ────────────────────────────────────────────────
    async def _deliver(
        self,
        chat_id: int,
        text: str,
        *,
        markup: Any = None,
        preview: bool = False,
        attempts: int = 3,
    ) -> bool:
        for attempt in range(1, attempts + 1):
            try:
                async with self._sem:
                    await self._bot.send_message(
                        chat_id,
                        text[:4096],
                        reply_markup=markup,
                        disable_web_page_preview=not preview,
                    )
                self._last_sent[chat_id] = time.time()
                return True
            except asyncio.CancelledError:
                raise
            except Exception as exc:  # noqa: BLE001
                wait = _retry_after_seconds(exc)
                if wait is not None:  # B19: honour FloodWait properly.
                    await asyncio.sleep(min(wait + 0.5, 60.0))
                    continue
                if _is_unreachable(exc):
                    await self._users.set_reachable(chat_id, False)
                    return False
                if attempt == attempts:
                    log.warning("delivery to %s failed: %s", chat_id, exc)
                    return False
                await asyncio.sleep(0.6 * attempt)
        return False

    # ── event-aware sending ───────────────────────────────────────────────
    def _debounced(self, user_id: int, event: str, window: float) -> bool:
        key = (int(user_id), event)
        now = time.time()
        last = self._suppressed.get(key, 0.0)
        if now - last < window:
            return True
        self._suppressed[key] = now
        return False

    async def notify(
        self,
        user_id: int,
        event: str,
        text: str,
        *,
        markup: Any = None,
        force: bool = False,
        debounce: float = 0.0,
    ) -> bool:
        """Send *text* to *user_id* if their preferences allow *event* (B13)."""
        user_id = int(user_id)
        if not force:
            if not await self._prefs.accepts_event(user_id, event):
                return False
            if debounce and self._debounced(user_id, event, debounce):
                return False
            if await self._prefs.get(user_id, "quiet_hours") and in_quiet_hours(
                await self._prefs.get(user_id, "timezone")
            ):
                await self._queue_digest(user_id, event, text)
                return False
        icon = _EVENT_ICONS.get(event, "🔔")
        body = text if text.lstrip().startswith(icon) else f"{icon} {text}"
        ok = await self._deliver(user_id, body, markup=markup)
        await self._record(user_id, event, body, ok)
        return ok

    async def notify_owner(self, text: str, *, markup: Any = None) -> bool:
        return await self._deliver(int(CFG.owner_id), f"🛡 {text}", markup=markup)

    async def notify_admins(self, text: str, *, exclude: int | None = None) -> int:
        rows = await self._users.list_users(min_role=Role.ADMIN)
        sent = 0
        for user in rows:
            if exclude and user.id == exclude:
                continue
            if await self._deliver(user.id, f"🛡 {text}"):
                sent += 1
            await asyncio.sleep(CFG.notify_delay)
        return sent

    async def notify_project_owner(
        self, project: "ProjectRecord", event: str, text: str, **kw: Any
    ) -> bool:
        prefix = f"<b>{html_escape(project.name)}</b> — "
        return await self.notify(project.user_id, event, prefix + text, **kw)

    # ── persistence & digests ─────────────────────────────────────────────
    async def _record(self, user_id: int, event: str, text: str, ok: bool) -> None:
        with contextlib.suppress(Exception):
            await self._db.execute(
                """
                INSERT INTO notifications (user_id, event, body, delivered, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (int(user_id), event, text[:2000], 1 if ok else 0,
                 utcnow().isoformat()),
            )

    async def _queue_digest(self, user_id: int, event: str, text: str) -> None:
        await self._db.execute(
            """
            INSERT INTO notification_queue (user_id, event, body, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (int(user_id), event, text[:2000], utcnow().isoformat()),
        )

    async def flush_digests(self) -> int:
        rows = await self._db.fetchall(
            """
            SELECT user_id, COUNT(*) AS n, GROUP_CONCAT(body, '\n• ') AS bodies
            FROM notification_queue GROUP BY user_id
            """
        )
        delivered = 0
        for row in rows:
            user_id = int(row["user_id"])
            if in_quiet_hours(await self._prefs.get(user_id, "timezone")):
                continue
            body = (
                f"🗞 <b>While you were away</b> ({row['n']} events)\n• "
                f"{str(row['bodies'])[:3500]}"
            )
            if await self._deliver(user_id, body):
                delivered += 1
                await self._db.execute(
                    "DELETE FROM notification_queue WHERE user_id = ?", (user_id,)
                )
            await asyncio.sleep(CFG.notify_delay)
        return delivered

    async def history(self, user_id: int, limit: int = 20) -> list[Mapping[str, Any]]:
        return await self._db.fetchall(
            """
            SELECT * FROM notifications WHERE user_id = ?
            ORDER BY id DESC LIMIT ?
            """,
            (int(user_id), int(limit)),
        )

    # ── broadcast ─────────────────────────────────────────────────────────
    async def broadcast(
        self,
        text: str,
        *,
        audience: str = "all",
        markup: Any = None,
        progress: Callable[[BroadcastReport], Awaitable[None]] | None = None,
    ) -> BroadcastReport:
        """Throttled fan-out that survives blocked users (B11)."""
        if audience == "premium":
            targets = [u.id for u in await self._users.list_users(min_role=Role.PREMIUM)]
        elif audience == "admins":
            targets = [u.id for u in await self._users.list_users(min_role=Role.ADMIN)]
        elif audience == "active":
            targets = await self._users.active_ids(days=30)
        else:
            targets = await self._users.notifiable_ids()

        report = BroadcastReport(total=len(targets))
        started = time.monotonic()
        for index, uid in enumerate(targets, 1):
            try:
                ok = await self._deliver(uid, text, markup=markup, attempts=2)
            except asyncio.CancelledError:
                raise
            except Exception:  # noqa: BLE001
                ok = False
            if ok:
                report.sent += 1
            else:
                user = await self._users.get(uid)
                if user and not user.reachable:
                    report.blocked += 1
                else:
                    report.failed += 1
            report.elapsed = time.monotonic() - started
            if progress and index % 25 == 0:
                with contextlib.suppress(Exception):
                    await progress(report)
            await asyncio.sleep(CFG.broadcast_delay)
        report.elapsed = time.monotonic() - started
        log.info("broadcast complete: %s", report)
        return report


# ══ END OF CHUNK ══
# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 41 — INTERNATIONALISATION & TEXT RENDERING
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B16  T[lang][key] raised KeyError for any key that was not yet translated,
#         which crashed the whole handler.  Lookup now walks a fallback chain
#         (requested lang -> base lang -> English -> the key itself).
#    B20  templates were filled with str.format(), so a project name containing
#         "{" or a stray "}" raised ValueError/IndexError mid-render.  We use a
#         forgiving $-style substitution that leaves unknown tokens intact.
#    B24  user-supplied strings were interpolated into HTML captions without
#         escaping, so a project called "<b>x" broke every subsequent message.
#         All render_* helpers escape at the boundary.
# ═══════════════════════════════════════════════════════════════════════════════

DEFAULT_LANG = "en"


@dataclass(frozen=True, slots=True)
class LangSpec:
    code: str
    name: str
    native: str
    flag: str
    fallback: str = DEFAULT_LANG
    rtl: bool = False

    @property
    def label(self) -> str:
        return f"{self.flag} {self.native}"


LANGUAGES: dict[str, LangSpec] = {
    "en": LangSpec("en", "English", "English", "🇬🇧", fallback=""),
    "hi": LangSpec("hi", "Hindi", "हिन्दी", "🇮🇳"),
    "es": LangSpec("es", "Spanish", "Español", "🇪🇸"),
    "ru": LangSpec("ru", "Russian", "Русский", "🇷🇺"),
    "ar": LangSpec("ar", "Arabic", "العربية", "🇸🇦", rtl=True),
    "pt": LangSpec("pt", "Portuguese", "Português", "🇧🇷"),
    "fa": LangSpec("fa", "Persian", "فارسی", "🇮🇷", rtl=True),
}

#  ── English master catalogue ──────────────────────────────────────────────
#  Keys are dotted namespaces: <area>.<screen>.<element>.  Placeholders use
#  ${name} so that literal braces in user data are harmless (see B20).
_EN: dict[str, str] = {
    # common ---------------------------------------------------------------
    "common.yes": "Yes",
    "common.no": "No",
    "common.ok": "OK",
    "common.cancel": "Cancel",
    "common.back": "◀️ Back",
    "common.close": "✖️ Close",
    "common.refresh": "🔄 Refresh",
    "common.next": "Next ▶️",
    "common.prev": "◀️ Prev",
    "common.done": "✅ Done",
    "common.skip": "Skip",
    "common.confirm": "⚠️ Confirm",
    "common.delete": "🗑 Delete",
    "common.rename": "✏️ Rename",
    "common.edit": "📝 Edit",
    "common.save": "💾 Save",
    "common.download": "⬇️ Download",
    "common.upload": "⬆️ Upload",
    "common.loading": "⏳ Working…",
    "common.none": "—",
    "common.unknown": "unknown",
    "common.page": "Page ${page}/${pages}",
    "common.of_total": "${shown} of ${total}",
    "common.expired": "This screen expired. Please reopen it from the menu.",
    "common.cancelled": "Cancelled.",
    "common.nothing_here": "Nothing here yet.",
    # start / menu ---------------------------------------------------------
    "menu.welcome_title": "👋 Welcome, ${name}!",
    "menu.welcome_body": (
        "I host and supervise your bots and small services.\n\n"
        "• Upload a ZIP or link a git repository\n"
        "• I install dependencies and keep the process alive\n"
        "• Logs, snapshots and restarts are one tap away"
    ),
    "menu.welcome_back": "👋 Welcome back, ${name}!",
    "menu.title": "🏠 <b>Main menu</b>",
    "menu.projects": "📦 My projects",
    "menu.new_project": "➕ New project",
    "menu.stats": "📊 Statistics",
    "menu.settings": "⚙️ Settings",
    "menu.help": "❓ Help",
    "menu.admin": "🛡 Admin panel",
    "menu.premium": "⭐️ Premium",
    "menu.summary": (
        "Projects: <b>${projects}</b> · Running: <b>${running}</b>\n"
        "Storage: <b>${storage}</b> / ${storage_limit}\n"
        "Role: ${role}"
    ),
    # projects -------------------------------------------------------------
    "project.list_title": "📦 <b>Your projects</b> (${count})",
    "project.list_empty": (
        "You have no projects yet.\n\nTap <b>➕ New project</b> to create one."
    ),
    "project.create_ask_name": (
        "🆕 <b>New project</b>\n\nSend a name for it (2–32 characters, "
        "letters, digits, dashes)."
    ),
    "project.create_ask_source": "How do you want to add the code?",
    "project.source_upload": "📤 Upload archive",
    "project.source_git": "🌿 Clone git repo",
    "project.source_empty": "📄 Start empty",
    "project.created": "✅ Project <b>${name}</b> created.",
    "project.name_taken": "A project named <b>${name}</b> already exists.",
    "project.name_invalid": (
        "That name is not usable. Use 2–32 characters: letters, digits, "
        "dash or underscore."
    ),
    "project.not_found": "That project no longer exists.",
    "project.card": (
        "${badge} <b>${name}</b>\n"
        "<code>#${id}</code> · ${type}\n\n"
        "Status: <b>${status}</b>\n"
        "Entrypoint: <code>${entrypoint}</code>\n"
        "Uptime: ${uptime}\n"
        "CPU: ${cpu} · RAM: ${ram}\n"
        "Restarts: ${restarts} · Deploys: ${deploys}\n"
        "Size: ${size} · Files: ${files}\n"
        "Updated: ${updated}"
    ),
    "project.deploy": "🚀 Deploy",
    "project.start": "▶️ Start",
    "project.stop": "⏹ Stop",
    "project.restart": "♻️ Restart",
    "project.logs": "📊 Logs",
    "project.files": "📁 Files",
    "project.env": "🔑 Variables",
    "project.backups": "💾 Snapshots",
    "project.git": "🌿 Git",
    "project.settings": "⚙️ Project settings",
    "project.delete_confirm": (
        "⚠️ Delete <b>${name}</b>?\n\nThis removes the code, snapshots, "
        "variables and logs. It cannot be undone."
    ),
    "project.deleted": "🗑 Project <b>${name}</b> was deleted.",
    "project.renamed": "✏️ Renamed to <b>${name}</b>.",
    # deploy ---------------------------------------------------------------
    "deploy.queued": "🕒 Queued at position <b>${position}</b>.",
    "deploy.started": "🚀 Deploying <b>${name}</b>…",
    "deploy.step": "${icon} ${step}",
    "deploy.success": (
        "✅ <b>${name}</b> deployed in ${elapsed}.\n${detail}"
    ),
    "deploy.failed": "💥 Deployment of <b>${name}</b> failed at <b>${step}</b>.",
    "deploy.no_entrypoint": (
        "No entrypoint is set. Open <b>Project settings</b> and choose the "
        "file to run."
    ),
    "deploy.already_running": "<b>${name}</b> is already running.",
    "deploy.not_running": "<b>${name}</b> is not running.",
    "deploy.stopped": "⏹ <b>${name}</b> stopped.",
    "deploy.restarted": "♻️ <b>${name}</b> restarted.",
    "deploy.crashed": (
        "🔥 <b>${name}</b> exited with code <code>${code}</code> after "
        "${uptime}.\n${tail}"
    ),
    "deploy.auto_healed": "♻️ <b>${name}</b> crashed and was restarted "
                          "automatically (attempt ${attempt}).",
    "deploy.heal_exhausted": (
        "🛑 <b>${name}</b> keeps crashing and auto-restart is now paused. "
        "Check the logs and deploy again when it is fixed."
    ),
    # files ----------------------------------------------------------------
    "files.title": "📁 <b>${name}</b>\n<code>/${path}</code>",
    "files.empty": "This folder is empty.",
    "files.new_file": "📄 New file",
    "files.new_folder": "📁 New folder",
    "files.ask_filename": "Send a name for the new file.",
    "files.ask_foldername": "Send a name for the new folder.",
    "files.ask_content": (
        "Send the new content for <code>${path}</code>, or upload it as a "
        "document."
    ),
    "files.saved": "💾 Saved <code>${path}</code> (${size}).",
    "files.too_big_to_edit": (
        "<code>${path}</code> is ${size}; the editor handles up to ${limit}. "
        "Download it instead."
    ),
    "files.binary": "That file is binary and cannot be shown as text.",
    "files.deleted": "🗑 Deleted <code>${path}</code>.",
    "files.uploaded": "📥 Uploaded <b>${count}</b> files (${size}).",
    "files.search_prompt": "Send the text to search for inside this project.",
    "files.search_results": "🔎 <b>${count}</b> matches for <code>${needle}</code>",
    "files.search_none": "No matches for <code>${needle}</code>.",
    "files.outside_sandbox": "That path is outside the project.",
    # logs -----------------------------------------------------------------
    "logs.title": "📊 <b>${name}</b> — logs",
    "logs.empty": "No log output has been captured yet.",
    "logs.tail": "Showing the last ${lines} lines.",
    "logs.follow_on": "🔴 Live",
    "logs.follow_off": "⚪️ Paused",
    "logs.clear": "🧹 Clear",
    "logs.cleared": "🧹 Logs cleared.",
    "logs.download": "⬇️ Download full log",
    "logs.filter_all": "All",
    "logs.filter_err": "Errors",
    "logs.filter_out": "Output",
    # env ------------------------------------------------------------------
    "env.title": "🔑 <b>${name}</b> — variables (${count})",
    "env.empty": "No variables are set for this project.",
    "env.add": "➕ Add variable",
    "env.ask_key": "Send the variable name (e.g. <code>BOT_TOKEN</code>).",
    "env.ask_value": "Send the value for <code>${key}</code>.",
    "env.saved": "✅ <code>${key}</code> saved.",
    "env.deleted": "🗑 <code>${key}</code> removed.",
    "env.key_invalid": (
        "Variable names must be A–Z, digits and underscore, and start with a "
        "letter."
    ),
    "env.masked_note": "Values are hidden. Tap a variable to reveal or edit it.",
    "env.import": "📥 Import .env",
    "env.export": "📤 Export .env",
    "env.imported": "📥 Imported <b>${count}</b> variables.",
    # backups --------------------------------------------------------------
    "backup.title": "💾 <b>${name}</b> — snapshots (${count})",
    "backup.empty": "No snapshots yet. Create one before risky changes.",
    "backup.create": "📦 Create snapshot",
    "backup.creating": "📦 Creating snapshot…",
    "backup.created": "✅ Snapshot created — ${size}, ${files} files.",
    "backup.restore_confirm": (
        "⚠️ Restore snapshot from ${age}?\n\nThe current files will be "
        "replaced. A safety snapshot is taken first."
    ),
    "backup.restored": "↩️ ${detail}",
    "backup.deleted": "🗑 Snapshot removed.",
    "backup.verify_ok": "✅ Snapshot is intact (${size}).",
    "backup.verify_bad": "❌ Snapshot is damaged: ${reason}",
    # git ------------------------------------------------------------------
    "git.title": "🌿 <b>${name}</b> — repository",
    "git.not_linked": "No repository is linked to this project.",
    "git.ask_url": (
        "Send the repository URL, e.g.\n"
        "<code>https://github.com/owner/repo</code>"
    ),
    "git.ask_branch": "Send a branch name, or tap Skip for the default.",
    "git.ask_token": (
        "If the repository is private, send an access token. It is stored "
        "encrypted and never shown again. Tap Skip for public repos."
    ),
    "git.linked": "🌿 Linked to <b>${repo}</b>.",
    "git.cloning": "🌿 Cloning <b>${repo}</b>…",
    "git.pulling": "🌿 Pulling latest changes…",
    "git.sync": "🔄 Pull latest",
    "git.unlink": "🔌 Unlink repository",
    "git.unlinked": "🔌 Repository unlinked.",
    "git.invalid_url": "That does not look like a repository URL.",
    # settings -------------------------------------------------------------
    "settings.title": "⚙️ <b>Settings</b>",
    "settings.language": "🌐 Language",
    "settings.theme": "🎨 Theme",
    "settings.timezone": "🕒 Time zone",
    "settings.notifications": "🔔 Notifications",
    "settings.ask_timezone": (
        "Send your time zone, e.g. <code>Asia/Kolkata</code> or "
        "<code>UTC+5:30</code>."
    ),
    "settings.saved": "✅ Preference updated.",
    "settings.reset": "♻️ Reset to defaults",
    "settings.reset_done": "♻️ Preferences reset.",
    "settings.language_set": "🌐 Language set to ${lang}.",
    # quota ----------------------------------------------------------------
    "quota.title": "📊 <b>Usage</b>",
    "quota.denied_projects": (
        "You have reached your project limit (${limit}). Delete one or ask "
        "for an upgrade."
    ),
    "quota.denied_storage": (
        "This would exceed your storage allowance "
        "(${used} / ${limit}). Remove files or old snapshots."
    ),
    "quota.denied_deploys": (
        "You have used all ${limit} deployments for today. The counter "
        "resets in ${resets_in}."
    ),
    "quota.warning_storage": "📊 You are using ${percent}% of your storage.",
    "quota.warning_deploys": "📊 ${left} deployments left today.",
    # admin ----------------------------------------------------------------
    "admin.title": "🛡 <b>Admin panel</b>",
    "admin.users": "👥 Users",
    "admin.broadcast": "📣 Broadcast",
    "admin.system": "🖥 System",
    "admin.jobs": "⏱ Scheduled jobs",
    "admin.audit": "📜 Audit log",
    "admin.ask_broadcast": "Send the message to broadcast (HTML allowed).",
    "admin.broadcast_confirm": "Send this to <b>${count}</b> users?",
    "admin.user_card": (
        "${badge} <b>${name}</b>\n"
        "<code>#${id}</code> ${handle}\n\n"
        "Role: <b>${role}</b>\n"
        "Projects: ${projects} / ${limit}\n"
        "Storage: ${storage}\n"
        "Joined: ${joined}\n"
        "Last seen: ${seen}\n"
        "Warnings: ${warnings}"
    ),
    "admin.promote": "⬆️ Promote",
    "admin.demote": "⬇️ Demote",
    "admin.ban": "🚫 Ban",
    "admin.unban": "♻️ Unban",
    "admin.banned": "🚫 ${name} was banned.",
    "admin.unbanned": "♻️ ${name} was unbanned.",
    "admin.role_changed": "Role of ${name} is now <b>${role}</b>.",
    # errors ---------------------------------------------------------------
    "err.generic": "😞 Something went wrong. The incident was logged (${ref}).",
    "err.denied": "🔒 You do not have permission to do that.",
    "err.banned": "🚫 Your access to this bot has been revoked.",
    "err.rate_limited": "🐢 Too fast — try again in ${seconds}s.",
    "err.busy": "⏳ Another operation on this project is still running.",
    "err.invalid_input": "That input is not valid. ${hint}",
    "err.too_long": "That is too long (max ${max} characters).",
    "err.timeout": "⌛️ The operation timed out.",
    "err.maintenance": "🛠 The bot is in maintenance mode. Please try later.",
    # plurals --------------------------------------------------------------
    "plural.file.one": "${n} file",
    "plural.file.many": "${n} files",
    "plural.project.one": "${n} project",
    "plural.project.many": "${n} projects",
    "plural.day.one": "${n} day",
    "plural.day.many": "${n} days",
}

#  ── Partial catalogues.  Any missing key silently falls back to English. ──
_HI: dict[str, str] = {
    "common.yes": "हाँ",
    "common.no": "नहीं",
    "common.cancel": "रद्द करें",
    "common.back": "◀️ वापस",
    "common.close": "✖️ बंद करें",
    "common.refresh": "🔄 रिफ्रेश",
    "common.delete": "🗑 हटाएँ",
    "common.save": "💾 सेव करें",
    "common.loading": "⏳ प्रोसेस हो रहा है…",
    "common.cancelled": "रद्द कर दिया गया।",
    "menu.title": "🏠 <b>मुख्य मेनू</b>",
    "menu.projects": "📦 मेरे प्रोजेक्ट",
    "menu.new_project": "➕ नया प्रोजेक्ट",
    "menu.stats": "📊 आँकड़े",
    "menu.settings": "⚙️ सेटिंग्स",
    "menu.help": "❓ मदद",
    "menu.welcome_title": "👋 स्वागत है, ${name}!",
    "project.list_title": "📦 <b>आपके प्रोजेक्ट</b> (${count})",
    "project.list_empty": "अभी कोई प्रोजेक्ट नहीं है।\n\n<b>➕ नया प्रोजेक्ट</b> दबाएँ।",
    "project.deploy": "🚀 डिप्लॉय",
    "project.start": "▶️ चालू करें",
    "project.stop": "⏹ बंद करें",
    "project.restart": "♻️ रीस्टार्ट",
    "project.logs": "📊 लॉग",
    "project.files": "📁 फ़ाइलें",
    "project.deleted": "🗑 प्रोजेक्ट <b>${name}</b> हटा दिया गया।",
    "settings.title": "⚙️ <b>सेटिंग्स</b>",
    "settings.language": "🌐 भाषा",
    "settings.saved": "✅ सेटिंग अपडेट हो गई।",
    "err.denied": "🔒 आपको इसकी अनुमति नहीं है।",
    "err.generic": "😞 कुछ गड़बड़ हो गई। (${ref})",
}
_ES: dict[str, str] = {
    "common.yes": "Sí",
    "common.no": "No",
    "common.cancel": "Cancelar",
    "common.back": "◀️ Atrás",
    "common.close": "✖️ Cerrar",
    "common.refresh": "🔄 Actualizar",
    "common.delete": "🗑 Eliminar",
    "common.save": "💾 Guardar",
    "common.loading": "⏳ Trabajando…",
    "menu.title": "🏠 <b>Menú principal</b>",
    "menu.projects": "📦 Mis proyectos",
    "menu.new_project": "➕ Nuevo proyecto",
    "menu.settings": "⚙️ Ajustes",
    "project.deploy": "🚀 Desplegar",
    "project.stop": "⏹ Detener",
    "project.restart": "♻️ Reiniciar",
    "project.logs": "📊 Registros",
    "project.files": "📁 Archivos",
    "err.denied": "🔒 No tienes permiso para eso.",
}
_RU: dict[str, str] = {
    "common.yes": "Да",
    "common.no": "Нет",
    "common.cancel": "Отмена",
    "common.back": "◀️ Назад",
    "common.close": "✖️ Закрыть",
    "common.refresh": "🔄 Обновить",
    "common.delete": "🗑 Удалить",
    "common.save": "💾 Сохранить",
    "common.loading": "⏳ Выполняется…",
    "menu.title": "🏠 <b>Главное меню</b>",
    "menu.projects": "📦 Мои проекты",
    "menu.new_project": "➕ Новый проект",
    "menu.settings": "⚙️ Настройки",
    "project.deploy": "🚀 Развернуть",
    "project.stop": "⏹ Остановить",
    "project.restart": "♻️ Перезапустить",
    "project.logs": "📊 Логи",
    "project.files": "📁 Файлы",
    "err.denied": "🔒 У вас нет прав на это действие.",
}

CATALOGUES: dict[str, dict[str, str]] = {
    "en": _EN,
    "hi": _HI,
    "es": _ES,
    "ru": _RU,
    "ar": {},
    "pt": {},
    "fa": {},
}

_TEMPLATE_TOKEN = re.compile(r"\$\{([a-zA-Z0-9_]+)\}")


def substitute(template: str, values: Mapping[str, Any]) -> str:
    """Fill ${tokens}; unknown tokens are left as-is instead of raising (B20)."""

    def _swap(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in values:
            return match.group(0)
        value = values[key]
        return "" if value is None else str(value)

    return _TEMPLATE_TOKEN.sub(_swap, template)


class Translator:
    """Key -> localised string with a safe fallback chain (fixes B16)."""

    def __init__(self, catalogues: Mapping[str, Mapping[str, str]] | None = None) -> None:
        self._cat: dict[str, Mapping[str, str]] = dict(catalogues or CATALOGUES)
        self._missing: Counter[str] = Counter()

    # ── chain resolution ──────────────────────────────────────────────────
    @staticmethod
    def normalise(lang: str | None) -> str:
        code = (lang or DEFAULT_LANG).strip().lower().replace("_", "-")
        if code in LANGUAGES:
            return code
        base = code.split("-", 1)[0]
        return base if base in LANGUAGES else DEFAULT_LANG

    def _chain(self, lang: str) -> tuple[str, ...]:
        code = self.normalise(lang)
        seen: list[str] = []
        while code and code not in seen:
            seen.append(code)
            spec = LANGUAGES.get(code)
            code = spec.fallback if spec else ""
        if DEFAULT_LANG not in seen:
            seen.append(DEFAULT_LANG)
        return tuple(seen)

    def lookup(self, key: str, lang: str | None = None) -> str | None:
        for code in self._chain(lang or DEFAULT_LANG):
            value = self._cat.get(code, {}).get(key)
            if value:
                return value
        return None

    # ── public API ────────────────────────────────────────────────────────
    def t(self, key: str, lang: str | None = None, /, **values: Any) -> str:
        raw = self.lookup(key, lang)
        if raw is None:
            self._missing[key] += 1
            if self._missing[key] == 1:
                log.warning("i18n: missing key %r (lang=%s)", key, lang)
            #  Degrade to a readable form of the key rather than crashing.
            raw = key.rsplit(".", 1)[-1].replace("_", " ").capitalize()
        return substitute(raw, values) if values else raw

    def plural(self, base: str, n: int, lang: str | None = None, **values: Any) -> str:
        suffix = "one" if abs(int(n)) == 1 else "many"
        return self.t(f"{base}.{suffix}", lang, n=n, **values)

    def has(self, key: str, lang: str | None = None) -> bool:
        return self.lookup(key, lang) is not None

    def coverage(self, lang: str) -> float:
        total = len(self._cat.get(DEFAULT_LANG, {})) or 1
        have = len(self._cat.get(self.normalise(lang), {}))
        return round(100.0 * have / total, 1)

    @property
    def missing_report(self) -> list[tuple[str, int]]:
        return self._missing.most_common(50)

    def bind(self, lang: str | None) -> "BoundTranslator":
        return BoundTranslator(self, self.normalise(lang))


class BoundTranslator:
    """A translator pinned to one language, handed to every handler."""

    __slots__ = ("_tr", "lang")

    def __init__(self, tr: Translator, lang: str) -> None:
        self._tr = tr
        self.lang = lang

    def __call__(self, key: str, /, **values: Any) -> str:
        return self._tr.t(key, self.lang, **values)

    def plural(self, base: str, n: int, **values: Any) -> str:
        return self._tr.plural(base, n, self.lang, **values)

    @property
    def spec(self) -> LangSpec:
        return LANGUAGES.get(self.lang, LANGUAGES[DEFAULT_LANG])

    @property
    def rtl(self) -> bool:
        return self.spec.rtl


I18N = Translator()


# ── HTML-safe text builders ───────────────────────────────────────────────────
#  Every one of these escapes user data at the boundary (fixes B24) and returns
#  a ready-to-send HTML string.

def _esc(value: Any) -> str:
    return html_escape("" if value is None else str(value))


def render_welcome(t: BoundTranslator, user: "UserRecord", *, returning: bool) -> str:
    key = "menu.welcome_back" if returning else "menu.welcome_title"
    return f"{t(key, name=_esc(user.display_name))}\n\n{t('menu.welcome_body')}"


def render_main_menu(
    t: BoundTranslator,
    user: "UserRecord",
    *,
    projects: int,
    running: int,
    storage: int,
    storage_limit: int,
) -> str:
    body = t(
        "menu.summary",
        projects=projects,
        running=running,
        storage=human_size(storage),
        storage_limit=human_size(storage_limit),
        role=f"{user.role.badge} {user.role.label}",
    )
    return f"{t('menu.title')}\n\n{body}"


def render_project_card(
    t: BoundTranslator,
    project: "ProjectRecord",
    *,
    cpu: float | None = None,
    ram: int | None = None,
    size: int = 0,
    files: int = 0,
    uptime: str | None = None,
) -> str:
    return t(
        "project.card",
        badge=project.badge,
        name=_esc(project.name),
        id=project.id,
        type=project.type_badge,
        status=_esc(project.status.label if hasattr(project.status, "label")
                    else project.status),
        entrypoint=_esc(project.entrypoint or t("common.none")),
        uptime=_esc(uptime or t("common.none")),
        cpu=f"{cpu:.1f}%" if cpu is not None else t("common.none"),
        ram=human_size(ram) if ram else t("common.none"),
        restarts=project.restarts,
        deploys=project.deploys,
        size=human_size(size),
        files=files,
        updated=human_delta(project.updated_at),
    )


def render_project_list(
    t: BoundTranslator, projects: Sequence["ProjectRecord"], *, total: int
) -> str:
    if not projects:
        return t("project.list_empty")
    head = t("project.list_title", count=total)
    lines = [
        f"{p.badge} <b>{_esc(p.name)}</b> · <code>#{p.id}</code> · "
        f"{_esc(getattr(p.status, 'value', p.status))}"
        for p in projects
    ]
    return head + "\n\n" + "\n".join(lines)


def render_file_listing(
    t: BoundTranslator,
    project: "ProjectRecord",
    rel: str,
    entries: Sequence["FileEntry"],
) -> str:
    head = t("files.title", name=_esc(project.name), path=_esc(rel))
    if not entries:
        return f"{head}\n\n{t('files.empty')}"
    dirs = sum(1 for e in entries if e.is_dir)
    body = t("common.of_total", shown=len(entries), total=len(entries))
    return (
        f"{head}\n\n📁 {dirs} · 📄 {len(entries) - dirs}\n<i>{body}</i>"
    )


def render_log_view(
    t: BoundTranslator,
    project: "ProjectRecord",
    lines: Sequence[str],
    *,
    following: bool,
    limit: int,
) -> str:
    head = t("logs.title", name=_esc(project.name))
    state = t("logs.follow_on") if following else t("logs.follow_off")
    if not lines:
        return f"{head} · {state}\n\n{t('logs.empty')}"
    body = "\n".join(_esc(ln)[:400] for ln in lines[-limit:])
    return f"{head} · {state}\n\n<pre>{body}</pre>"


def render_env_list(
    t: BoundTranslator, project: "ProjectRecord", pairs: Mapping[str, str]
) -> str:
    head = t("env.title", name=_esc(project.name), count=len(pairs))
    if not pairs:
        return f"{head}\n\n{t('env.empty')}"
    lines = [
        f"• <code>{_esc(k)}</code> = <code>{mask_secret(v)}</code>"
        for k in sorted(pairs)
        for v in [pairs[k]]
    ]
    return f"{head}\n\n" + "\n".join(lines) + f"\n\n<i>{t('env.masked_note')}</i>"


def render_backup_list(
    t: BoundTranslator,
    project: "ProjectRecord",
    records: Sequence["BackupRecord"],
    *,
    total: int,
) -> str:
    head = t("backup.title", name=_esc(project.name), count=total)
    if not records:
        return f"{head}\n\n{t('backup.empty')}"
    lines = [r.summary_line(i) for i, r in enumerate(records, 1)]
    return f"{head}\n\n" + "\n".join(lines)


def render_error(t: BoundTranslator, ref: str) -> str:
    return t("err.generic", ref=_esc(ref))


def mask_secret(value: str, *, keep: int = 3) -> str:
    text = str(value or "")
    if len(text) <= keep:
        return "•" * len(text)
    return text[:keep] + "•" * min(12, len(text) - keep)


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 42 — CALLBACK-DATA CODEC & KEYBOARD FACTORY
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B23  callback_data was built with f-strings that regularly exceeded
#         Telegram's 64-byte cap, so whole keyboards were rejected with
#         BUTTON_DATA_INVALID.  pack() now measures the encoded payload and
#         spills anything oversized into an in-memory vault, sending a short
#         reference token instead.
#    B25  handlers parsed callback data with data.split(":")[1] and blew up on
#         malformed or stale payloads.  unpack() is total: it always returns a
#         Callback object, with .valid telling the handler what to do.
#    B26  vault-style tokens in the old code were global, so a forwarded button
#         let one user act on another user's project.  Tokens are now bound to
#         the issuing user id and expire.
# ═══════════════════════════════════════════════════════════════════════════════

CALLBACK_LIMIT = 64
_CB_SEP = ":"
_CB_REF_PREFIX = "@"


class Cb:
    """Short, stable action tokens.  Keep them terse — every byte counts."""

    NOOP = "x"
    CLOSE = "cl"
    HOME = "h"
    HELP = "hp"
    STATS = "st"
    # projects
    P_LIST = "pl"
    P_VIEW = "pv"
    P_NEW = "pn"
    P_NEW_SRC = "pns"
    P_DEL = "pd"
    P_DEL_OK = "pdo"
    P_RENAME = "prn"
    P_SETTINGS = "ps"
    P_SET_FIELD = "psf"
    # lifecycle
    D_DEPLOY = "dd"
    D_START = "dst"
    D_STOP = "dsp"
    D_RESTART = "drs"
    D_CANCEL = "dc"
    # files
    F_BROWSE = "fb"
    F_OPEN = "fo"
    F_EDIT = "fe"
    F_SAVE = "fs"
    F_DEL = "fd"
    F_DEL_OK = "fdo"
    F_NEW = "fn"
    F_MKDIR = "fk"
    F_RENAME = "fr"
    F_DOWNLOAD = "fdl"
    F_UPLOAD = "fu"
    F_SEARCH = "fsr"
    F_TREE = "ft"
    # logs
    L_VIEW = "lv"
    L_FOLLOW = "lf"
    L_CLEAR = "lc"
    L_CLEAR_OK = "lco"
    L_FILTER = "lft"
    L_DOWNLOAD = "ldl"
    # env
    E_LIST = "el"
    E_ADD = "ea"
    E_VIEW = "ev"
    E_DEL = "ed"
    E_IMPORT = "ei"
    E_EXPORT = "ex"
    # backups
    B_LIST = "bl"
    B_NEW = "bn"
    B_VIEW = "bv"
    B_RESTORE = "br"
    B_RESTORE_OK = "bro"
    B_DEL = "bd"
    B_VERIFY = "bvf"
    # git
    G_VIEW = "gv"
    G_LINK = "gl"
    G_SYNC = "gs"
    G_UNLINK = "gu"
    # settings
    S_MENU = "sm"
    S_LANG = "sl"
    S_LANG_SET = "sls"
    S_TOGGLE = "sg"
    S_CYCLE = "sc"
    S_TZ = "stz"
    S_RESET = "sr"
    # admin
    A_MENU = "am"
    A_USERS = "au"
    A_USER = "aus"
    A_ROLE = "ar"
    A_BAN = "ab"
    A_UNBAN = "aub"
    A_QUOTA = "aq"
    A_BCAST = "abc"
    A_BCAST_OK = "abo"
    A_JOBS = "aj"
    A_JOB_RUN = "ajr"
    A_JOB_TOGGLE = "ajt"
    A_SYSTEM = "asy"
    A_AUDIT = "aa"
    # generic
    PAGE = "pg"
    CONFIRM = "cf"
    CANCEL = "cn"


@dataclass(slots=True)
class _VaultEntry:
    payload: str
    owner: int
    created: float


class _PayloadVault:
    """Bounded store for callback payloads that do not fit in 64 bytes."""

    def __init__(self, capacity: int = 4096, ttl: float = 3600.0) -> None:
        self._items: OrderedDict[str, _VaultEntry] = OrderedDict()
        self._capacity = capacity
        self._ttl = ttl

    def put(self, payload: str, owner: int) -> str:
        self._evict()
        token = uuid.uuid4().hex[:10]
        self._items[token] = _VaultEntry(payload, int(owner), time.time())
        self._items.move_to_end(token)
        return token

    def get(self, token: str, owner: int) -> str | None:
        entry = self._items.get(token)
        if entry is None:
            return None
        if time.time() - entry.created > self._ttl:
            self._items.pop(token, None)
            return None
        # B26: refuse a token issued to somebody else.
        if entry.owner and int(owner) != entry.owner:
            log.warning("callback token %s replayed by %s", token, owner)
            return None
        self._items.move_to_end(token)
        return entry.payload

    def _evict(self) -> None:
        now = time.time()
        for token, entry in list(self._items.items()):
            if now - entry.created > self._ttl:
                self._items.pop(token, None)
        while len(self._items) > self._capacity:
            self._items.popitem(last=False)

    def __len__(self) -> int:
        return len(self._items)


VAULT = _PayloadVault()


@dataclass(slots=True)
class Callback:
    action: str
    args: tuple[str, ...] = ()
    valid: bool = True
    raw: str = ""

    def arg(self, index: int, default: str = "") -> str:
        return self.args[index] if 0 <= index < len(self.args) else default

    def int_arg(self, index: int, default: int = 0) -> int:
        return safe_int(self.arg(index), default)

    def bool_arg(self, index: int, default: bool = False) -> bool:
        value = self.arg(index).lower()
        if value in {"1", "true", "y"}:
            return True
        if value in {"0", "false", "n"}:
            return False
        return default

    def tail(self, index: int) -> str:
        """Everything from *index* onwards re-joined — for paths with colons."""
        return _CB_SEP.join(self.args[index:]) if index < len(self.args) else ""

    def __bool__(self) -> bool:
        return self.valid


def pack(action: str, *args: Any, owner: int | None = None) -> str:
    """Build callback data, spilling to the vault when it would exceed 64 bytes."""
    parts = [action]
    for arg in args:
        if arg is None:
            parts.append("")
        elif isinstance(arg, bool):
            parts.append("1" if arg else "0")
        else:
            parts.append(str(arg).replace(_CB_SEP, "%3A"))
    data = _CB_SEP.join(parts)
    if len(data.encode("utf-8")) <= CALLBACK_LIMIT:
        return data
    token = VAULT.put(data, int(owner or 0))
    spilled = f"{_CB_REF_PREFIX}{_CB_SEP}{token}"
    if len(spilled.encode("utf-8")) > CALLBACK_LIMIT:  # pragma: no cover
        raise ValueError("callback reference is impossibly long")
    return spilled


def unpack(data: str | None, *, owner: int | None = None) -> Callback:
    """Total parser: never raises, flags unusable payloads instead (B25)."""
    raw = (data or "").strip()
    if not raw:
        return Callback(action=Cb.NOOP, valid=False, raw=raw)
    if raw.startswith(_CB_REF_PREFIX + _CB_SEP):
        token = raw.split(_CB_SEP, 1)[1]
        resolved = VAULT.get(token, int(owner or 0))
        if resolved is None:
            return Callback(action=Cb.NOOP, valid=False, raw=raw)
        raw = resolved
    parts = raw.split(_CB_SEP)
    action = parts[0]
    args = tuple(p.replace("%3A", _CB_SEP) for p in parts[1:])
    return Callback(action=action, args=args, valid=bool(action), raw=raw)


# ── keyboard construction ─────────────────────────────────────────────────────

@dataclass(slots=True)
class Btn:
    text: str
    data: str | None = None
    url: str | None = None

    def build(self) -> "InlineKeyboardButton":
        if self.url:
            return InlineKeyboardButton(text=self.text, url=self.url)
        return InlineKeyboardButton(text=self.text, callback_data=self.data or Cb.NOOP)


class KB:
    """Fluent inline-keyboard builder with automatic row wrapping."""

    def __init__(self, owner: int | None = None) -> None:
        self._rows: list[list[Btn]] = []
        self._owner = owner

    # ── primitives ────────────────────────────────────────────────────────
    def row(self, *buttons: Btn | None) -> "KB":
        cells = [b for b in buttons if b is not None]
        if cells:
            self._rows.append(cells)
        return self

    def button(self, text: str, action: str, *args: Any) -> "KB":
        return self.row(Btn(text, pack(action, *args, owner=self._owner)))

    def link(self, text: str, url: str) -> "KB":
        return self.row(Btn(text, url=url))

    def cell(self, text: str, action: str, *args: Any) -> Btn:
        return Btn(text, pack(action, *args, owner=self._owner))

    def grid(self, cells: Sequence[Btn], *, per_row: int = 2) -> "KB":
        per_row = max(1, per_row)
        for i in range(0, len(cells), per_row):
            self.row(*cells[i : i + per_row])
        return self

    def extend(self, other: "KB") -> "KB":
        self._rows.extend(other._rows)
        return self

    def build(self) -> "InlineKeyboardMarkup":
        return InlineKeyboardMarkup(
            inline_keyboard=[[b.build() for b in row] for row in self._rows]
        )

    # ── reusable fragments ────────────────────────────────────────────────
    def back(self, t: BoundTranslator, action: str, *args: Any) -> "KB":
        return self.row(self.cell(t("common.back"), action, *args))

    def back_home(self, t: BoundTranslator) -> "KB":
        return self.row(
            self.cell(t("common.back"), Cb.HOME),
            self.cell(t("common.close"), Cb.CLOSE),
        )

    def pager(
        self,
        t: BoundTranslator,
        action: str,
        page: int,
        pages: int,
        *extra: Any,
    ) -> "KB":
        if pages <= 1:
            return self
        cells: list[Btn] = []
        if page > 1:
            cells.append(self.cell(t("common.prev"), action, page - 1, *extra))
        cells.append(
            self.cell(t("common.page", page=page, pages=pages), Cb.NOOP)
        )
        if page < pages:
            cells.append(self.cell(t("common.next"), action, page + 1, *extra))
        return self.row(*cells)


def kb_main_menu(t: BoundTranslator, user: "UserRecord") -> "InlineKeyboardMarkup":
    kb = KB(user.id)
    kb.row(
        kb.cell(t("menu.projects"), Cb.P_LIST, 1),
        kb.cell(t("menu.new_project"), Cb.P_NEW),
    )
    kb.row(
        kb.cell(t("menu.stats"), Cb.STATS),
        kb.cell(t("menu.settings"), Cb.S_MENU),
    )
    kb.row(kb.cell(t("menu.help"), Cb.HELP))
    if user.is_admin:
        kb.row(kb.cell(t("menu.admin"), Cb.A_MENU))
    return kb.build()


def kb_project_list(
    t: BoundTranslator,
    user: "UserRecord",
    projects: Sequence["ProjectRecord"],
    *,
    page: int,
    pages: int,
) -> "InlineKeyboardMarkup":
    kb = KB(user.id)
    for project in projects:
        kb.button(
            f"{project.badge} {project.name}"[:40], Cb.P_VIEW, project.id
        )
    kb.pager(t, Cb.P_LIST, page, pages)
    kb.row(
        kb.cell(t("menu.new_project"), Cb.P_NEW),
        kb.cell(t("common.refresh"), Cb.P_LIST, page),
    )
    kb.back_home(t)
    return kb.build()


def kb_project_menu(
    t: BoundTranslator,
    user: "UserRecord",
    project: "ProjectRecord",
    *,
    running: bool,
) -> "InlineKeyboardMarkup":
    kb = KB(user.id)
    pid = project.id
    if running:
        kb.row(
            kb.cell(t("project.restart"), Cb.D_RESTART, pid),
            kb.cell(t("project.stop"), Cb.D_STOP, pid),
        )
    else:
        kb.row(
            kb.cell(t("project.start"), Cb.D_START, pid),
            kb.cell(t("project.deploy"), Cb.D_DEPLOY, pid),
        )
    kb.row(
        kb.cell(t("project.logs"), Cb.L_VIEW, pid),
        kb.cell(t("project.files"), Cb.F_BROWSE, pid, ""),
    )
    kb.row(
        kb.cell(t("project.env"), Cb.E_LIST, pid),
        kb.cell(t("project.backups"), Cb.B_LIST, pid, 1),
    )
    kb.row(
        kb.cell(t("project.git"), Cb.G_VIEW, pid),
        kb.cell(t("project.settings"), Cb.P_SETTINGS, pid),
    )
    kb.row(
        kb.cell(t("common.refresh"), Cb.P_VIEW, pid),
        kb.cell(t("common.delete"), Cb.P_DEL, pid),
    )
    kb.row(
        kb.cell(t("common.back"), Cb.P_LIST, 1),
        kb.cell(t("common.close"), Cb.CLOSE),
    )
    return kb.build()


def kb_confirm(
    t: BoundTranslator,
    owner: int,
    yes_action: str,
    *yes_args: Any,
    cancel_action: str = Cb.HOME,
    cancel_args: Sequence[Any] = (),
    danger: bool = True,
) -> "InlineKeyboardMarkup":
    kb = KB(owner)
    label = t("common.confirm") if danger else t("common.yes")
    kb.row(
        kb.cell(label, yes_action, *yes_args),
        kb.cell(t("common.cancel"), cancel_action, *cancel_args),
    )
    return kb.build()


def kb_file_browser(
    t: BoundTranslator,
    user: "UserRecord",
    project: "ProjectRecord",
    rel: str,
    entries: Sequence["FileEntry"],
    *,
    page: int,
    pages: int,
) -> "InlineKeyboardMarkup":
    kb = KB(user.id)
    pid = project.id
    for entry in entries:
        action = Cb.F_BROWSE if entry.is_dir else Cb.F_OPEN
        kb.button(entry.display()[:40], action, pid, entry.rel)
    kb.pager(t, Cb.PAGE, page, pages, Cb.F_BROWSE, pid, rel)
    kb.row(
        kb.cell(t("files.new_file"), Cb.F_NEW, pid, rel),
        kb.cell(t("files.new_folder"), Cb.F_MKDIR, pid, rel),
    )
    kb.row(
        kb.cell(t("common.upload"), Cb.F_UPLOAD, pid, rel),
        kb.cell("🔎", Cb.F_SEARCH, pid),
        kb.cell("🌳", Cb.F_TREE, pid, rel),
    )
    if rel:
        kb.row(
            kb.cell(t("common.back"), Cb.F_BROWSE, pid, FileService.parent_of(rel)),
            kb.cell("🏠", Cb.P_VIEW, pid),
        )
    else:
        kb.row(kb.cell(t("common.back"), Cb.P_VIEW, pid))
    return kb.build()


def kb_file_actions(
    t: BoundTranslator,
    user: "UserRecord",
    project: "ProjectRecord",
    entry: "FileEntry",
) -> "InlineKeyboardMarkup":
    kb = KB(user.id)
    pid = project.id
    if entry.editable:
        kb.row(kb.cell(t("common.edit"), Cb.F_EDIT, pid, entry.rel))
    kb.row(
        kb.cell(t("common.download"), Cb.F_DOWNLOAD, pid, entry.rel),
        kb.cell(t("common.rename"), Cb.F_RENAME, pid, entry.rel),
    )
    kb.row(kb.cell(t("common.delete"), Cb.F_DEL, pid, entry.rel))
    kb.row(
        kb.cell(
            t("common.back"), Cb.F_BROWSE, pid, FileService.parent_of(entry.rel)
        )
    )
    return kb.build()


def kb_logs(
    t: BoundTranslator,
    user: "UserRecord",
    project: "ProjectRecord",
    *,
    following: bool,
    level: str = "all",
) -> "InlineKeyboardMarkup":
    kb = KB(user.id)
    pid = project.id
    kb.row(
        kb.cell(
            t("logs.follow_off") if following else t("logs.follow_on"),
            Cb.L_FOLLOW, pid, 0 if following else 1,
        ),
        kb.cell(t("common.refresh"), Cb.L_VIEW, pid),
    )
    kb.row(
        kb.cell(("• " if level == "all" else "") + t("logs.filter_all"),
                Cb.L_FILTER, pid, "all"),
        kb.cell(("• " if level == "err" else "") + t("logs.filter_err"),
                Cb.L_FILTER, pid, "err"),
        kb.cell(("• " if level == "out" else "") + t("logs.filter_out"),
                Cb.L_FILTER, pid, "out"),
    )
    kb.row(
        kb.cell(t("logs.download"), Cb.L_DOWNLOAD, pid),
        kb.cell(t("logs.clear"), Cb.L_CLEAR, pid),
    )
    kb.row(kb.cell(t("common.back"), Cb.P_VIEW, pid))
    return kb.build()


def kb_env(
    t: BoundTranslator,
    user: "UserRecord",
    project: "ProjectRecord",
    keys: Sequence[str],
) -> "InlineKeyboardMarkup":
    kb = KB(user.id)
    pid = project.id
    kb.grid(
        [kb.cell(f"🔑 {k}"[:32], Cb.E_VIEW, pid, k) for k in sorted(keys)[:30]],
        per_row=2,
    )
    kb.row(kb.cell(t("env.add"), Cb.E_ADD, pid))
    kb.row(
        kb.cell(t("env.import"), Cb.E_IMPORT, pid),
        kb.cell(t("env.export"), Cb.E_EXPORT, pid),
    )
    kb.row(kb.cell(t("common.back"), Cb.P_VIEW, pid))
    return kb.build()


def kb_backups(
    t: BoundTranslator,
    user: "UserRecord",
    project: "ProjectRecord",
    records: Sequence["BackupRecord"],
    *,
    page: int,
    pages: int,
) -> "InlineKeyboardMarkup":
    kb = KB(user.id)
    pid = project.id
    for i, rec in enumerate(records, 1):
        kb.button(f"{i}. {rec.label} · {rec.age}"[:40], Cb.B_VIEW, rec.id)
    kb.pager(t, Cb.B_LIST, page, pages, pid)
    kb.row(kb.cell(t("backup.create"), Cb.B_NEW, pid))
    kb.row(kb.cell(t("common.back"), Cb.P_VIEW, pid))
    return kb.build()


def kb_language(t: BoundTranslator, owner: int, current: str) -> "InlineKeyboardMarkup":
    kb = KB(owner)
    cells = [
        kb.cell(
            ("• " if code == current else "") + spec.label, Cb.S_LANG_SET, code
        )
        for code, spec in LANGUAGES.items()
    ]
    kb.grid(cells, per_row=2)
    kb.row(kb.cell(t("common.back"), Cb.S_MENU))
    return kb.build()


def kb_settings(
    t: BoundTranslator, owner: int, prefs: Mapping[str, Any]
) -> "InlineKeyboardMarkup":
    kb = KB(owner)
    lang = LANGUAGES.get(str(prefs.get("language", DEFAULT_LANG)))
    kb.row(
        kb.cell(
            f"{t('settings.language')}: {lang.flag if lang else '🌐'}", Cb.S_LANG
        )
    )
    kb.row(kb.cell(f"{t('settings.theme')}: {prefs.get('theme', 'auto')}",
                   Cb.S_CYCLE, "theme"))
    kb.row(kb.cell(f"{t('settings.timezone')}: {prefs.get('timezone', 'UTC')}",
                   Cb.S_TZ))
    for key in ("notify_deploy", "notify_crash", "notify_quota", "quiet_hours"):
        state = "🔔" if prefs.get(key) else "🔕"
        spec = PREF_INDEX.get(key)
        label = spec.label if spec else key
        kb.row(kb.cell(f"{state} {label}", Cb.S_TOGGLE, key))
    kb.row(kb.cell(t("settings.reset"), Cb.S_RESET))
    kb.back_home(t)
    return kb.build()


def kb_admin_menu(t: BoundTranslator, user: "UserRecord") -> "InlineKeyboardMarkup":
    kb = KB(user.id)
    kb.row(
        kb.cell(t("admin.users"), Cb.A_USERS, 1),
        kb.cell(t("admin.broadcast"), Cb.A_BCAST),
    )
    kb.row(
        kb.cell(t("admin.system"), Cb.A_SYSTEM),
        kb.cell(t("admin.jobs"), Cb.A_JOBS),
    )
    if user.is_owner:
        kb.row(kb.cell(t("admin.audit"), Cb.A_AUDIT, 1))
    kb.back_home(t)
    return kb.build()


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 43 — PAGINATION, VIEW STATE & SCREEN REGISTRY
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B27  page numbers came straight from callback data, so ?page=99999 produced
#         an empty screen with no way back.  Page is now clamped to range.
#    B28  every refresh called edit_message_text even when nothing changed,
#         producing a stream of "message is not modified" API errors.  The view
#         layer fingerprints the rendered screen and skips no-op edits.
# ═══════════════════════════════════════════════════════════════════════════════

T = TypeVar("T")


@dataclass(slots=True)
class Page(Generic[T]):
    items: list[T]
    page: int
    pages: int
    total: int
    per_page: int

    @property
    def offset(self) -> int:
        return (self.page - 1) * self.per_page

    @property
    def has_prev(self) -> bool:
        return self.page > 1

    @property
    def has_next(self) -> bool:
        return self.page < self.pages

    @property
    def is_empty(self) -> bool:
        return not self.items

    def label(self, t: BoundTranslator) -> str:
        return t("common.page", page=self.page, pages=self.pages)


def paginate(
    items: Sequence[T], page: int = 1, per_page: int = 8
) -> Page[T]:
    per_page = max(1, int(per_page))
    total = len(items)
    pages = max(1, math.ceil(total / per_page))
    #  B27: clamp instead of trusting the callback payload.
    page = min(max(1, safe_int(page, 1)), pages)
    start = (page - 1) * per_page
    return Page(list(items[start : start + per_page]), page, pages, total, per_page)


def clamp_page(page: Any, total: int, per_page: int) -> int:
    pages = max(1, math.ceil(max(0, int(total)) / max(1, int(per_page))))
    return min(max(1, safe_int(page, 1)), pages)


@dataclass(slots=True)
class Screen:
    """A fully rendered screen: text plus optional keyboard."""

    text: str
    markup: Any = None
    preview: bool = False
    alert: str | None = None

    @property
    def fingerprint(self) -> str:
        payload = self.text + "|" + repr(getattr(self.markup, "inline_keyboard", None))
        return hashlib.blake2s(payload.encode("utf-8"), digest_size=8).hexdigest()


@dataclass(slots=True)
class ViewState:
    """Per-user, per-message navigation memory."""

    user_id: int
    chat_id: int = 0
    message_id: int = 0
    stack: list[str] = field(default_factory=list)
    fingerprint: str = ""
    context: dict[str, Any] = field(default_factory=dict)
    touched: float = field(default_factory=time.time)

    def push(self, route: str) -> None:
        if not self.stack or self.stack[-1] != route:
            self.stack.append(route)
        del self.stack[:-20]  # keep the trail bounded
        self.touched = time.time()

    def pop(self) -> str | None:
        if len(self.stack) > 1:
            self.stack.pop()
            return self.stack[-1]
        return self.stack[0] if self.stack else None

    def replace(self, route: str) -> None:
        if self.stack:
            self.stack[-1] = route
        else:
            self.stack.append(route)

    @property
    def current(self) -> str:
        return self.stack[-1] if self.stack else ""

    def set(self, key: str, value: Any) -> None:
        self.context[key] = value
        self.touched = time.time()

    def get(self, key: str, default: Any = None) -> Any:
        return self.context.get(key, default)


class ViewStore:
    """Keeps ViewState per (user, message) with idle eviction."""

    def __init__(self, ttl: float = 7200.0, capacity: int = 5000) -> None:
        self._states: OrderedDict[tuple[int, int], ViewState] = OrderedDict()
        self._ttl = ttl
        self._capacity = capacity

    def key(self, user_id: int, message_id: int) -> tuple[int, int]:
        return int(user_id), int(message_id)

    def get(self, user_id: int, message_id: int, chat_id: int = 0) -> ViewState:
        key = self.key(user_id, message_id)
        state = self._states.get(key)
        if state is None:
            state = ViewState(
                user_id=int(user_id), chat_id=int(chat_id), message_id=int(message_id)
            )
            self._states[key] = state
        self._states.move_to_end(key)
        self._sweep()
        return state

    def drop(self, user_id: int, message_id: int) -> None:
        self._states.pop(self.key(user_id, message_id), None)

    def _sweep(self) -> None:
        now = time.time()
        for key, state in list(self._states.items()):
            if now - state.touched > self._ttl:
                self._states.pop(key, None)
        while len(self._states) > self._capacity:
            self._states.popitem(last=False)

    def __len__(self) -> int:
        return len(self._states)


VIEWS = ViewStore()


class ScreenPresenter:
    """Sends or edits a Screen, suppressing redundant edits (fixes B28)."""

    def __init__(self, bot: Any, views: ViewStore = VIEWS) -> None:
        self._bot = bot
        self._views = views

    async def send(self, chat_id: int, user_id: int, screen: Screen) -> Any:
        msg = await self._bot.send_message(
            chat_id,
            screen.text[:4096],
            reply_markup=screen.markup,
            disable_web_page_preview=not screen.preview,
        )
        state = self._views.get(user_id, getattr(msg, "message_id", 0), chat_id)
        state.fingerprint = screen.fingerprint
        return msg

    async def edit(self, query: Any, user_id: int, screen: Screen) -> bool:
        message = getattr(query, "message", None)
        if message is None:
            return False
        state = self._views.get(user_id, message.message_id, message.chat.id)
        if state.fingerprint == screen.fingerprint:
            with contextlib.suppress(Exception):
                await query.answer(screen.alert or "")
            return False
        try:
            await message.edit_text(
                screen.text[:4096],
                reply_markup=screen.markup,
                disable_web_page_preview=not screen.preview,
            )
            state.fingerprint = screen.fingerprint
        except Exception as exc:  # noqa: BLE001
            if "not modified" in str(exc).lower():
                state.fingerprint = screen.fingerprint
                return False
            log.debug("edit failed, falling back to send: %s", exc)
            await self.send(message.chat.id, user_id, screen)
        with contextlib.suppress(Exception):
            await query.answer(screen.alert or "")
        return True

    async def toast(self, query: Any, text: str, *, alert: bool = False) -> None:
        with contextlib.suppress(Exception):
            await query.answer(text[:190], show_alert=alert)


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 44 — CONVERSATION STATES & FORM ENGINE
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B29  the old bot kept a single module-level dict of "awaiting_input" flags,
#         so two users typing at once overwrote each other's step and one user's
#         project name landed in another user's env var.  Sessions are keyed by
#         (user_id, chat_id).
#    B30  an abandoned prompt stayed active forever, hijacking every later
#         message the user sent.  Sessions expire.
#    B31  free-text steps accepted arbitrary length and control characters.
# ═══════════════════════════════════════════════════════════════════════════════


class Flow(str, Enum):
    """Named multi-step conversations."""

    NONE = "none"
    PROJECT_NAME = "project.name"
    PROJECT_RENAME = "project.rename"
    PROJECT_ENTRYPOINT = "project.entrypoint"
    UPLOAD_WAIT = "upload.wait"
    FILE_NEW_NAME = "file.new_name"
    FILE_NEW_FOLDER = "file.new_folder"
    FILE_RENAME = "file.rename"
    FILE_CONTENT = "file.content"
    FILE_SEARCH = "file.search"
    ENV_KEY = "env.key"
    ENV_VALUE = "env.value"
    ENV_IMPORT = "env.import"
    GIT_URL = "git.url"
    GIT_BRANCH = "git.branch"
    GIT_TOKEN = "git.token"
    BACKUP_NOTE = "backup.note"
    SETTINGS_TZ = "settings.tz"
    ADMIN_BROADCAST = "admin.broadcast"
    ADMIN_QUOTA = "admin.quota"
    ADMIN_USER_LOOKUP = "admin.user_lookup"


class ValidationError(ValueError):
    """Raised by a field validator; message is shown to the user verbatim."""


#  ── validators ────────────────────────────────────────────────────────────
_CTRL_CHARS = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
_PROJECT_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 _-]{1,31}$")
_ENV_KEY_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]{0,63}$")


def clean_input(text: str, *, max_len: int = 4000) -> str:
    """Strip control characters and cap length (fixes B31)."""
    cleaned = _CTRL_CHARS.sub("", str(text or "")).strip()
    if len(cleaned) > max_len:
        raise ValidationError(f"Too long — maximum {max_len} characters.")
    return cleaned


def validate_project_name(text: str) -> str:
    name = clean_input(text, max_len=32)
    if not _PROJECT_NAME_RE.match(name):
        raise ValidationError(
            "Use 2–32 characters: letters, digits, space, dash or underscore."
        )
    if name.lower() in {"con", "prn", "aux", "nul", ".", ".."}:
        raise ValidationError("That name is reserved.")
    return name


def validate_env_key(text: str) -> str:
    key = clean_input(text, max_len=64).upper()
    if not _ENV_KEY_RE.match(key):
        raise ValidationError(
            "Names must start with a letter and contain only A–Z, 0–9 and _."
        )
    return key


def validate_env_value(text: str) -> str:
    return clean_input(text, max_len=4000)


def validate_filename(text: str) -> str:
    name = sanitize_filename(clean_input(text, max_len=120))
    if not name:
        raise ValidationError("That file name cannot be used.")
    return name


def validate_search(text: str) -> str:
    needle = clean_input(text, max_len=120)
    if len(needle) < 2:
        raise ValidationError("Search for at least 2 characters.")
    return needle


def validate_timezone(text: str) -> str:
    raw = clean_input(text, max_len=40)
    if not raw:
        raise ValidationError("Send a time zone name.")
    with contextlib.suppress(Exception):
        ZoneInfo(raw)
        return raw
    if re.match(r"^UTC[+-]\d{1,2}(:\d{2})?$", raw, re.I):
        return raw.upper()
    raise ValidationError("Unknown time zone. Try e.g. Asia/Kolkata.")


def validate_git_url(text: str) -> str:
    return GitService.parse_url(clean_input(text, max_len=300)).url


def validate_git_ref(text: str) -> str:
    ref = clean_input(text, max_len=100)
    if not re.match(r"^[A-Za-z0-9._/-]{1,100}$", ref):
        raise ValidationError("Branch names may contain letters, digits, . _ - /")
    return ref


def validate_note(text: str) -> str:
    return clean_input(text, max_len=200)


VALIDATORS: dict[Flow, Callable[[str], str]] = {
    Flow.PROJECT_NAME: validate_project_name,
    Flow.PROJECT_RENAME: validate_project_name,
    Flow.PROJECT_ENTRYPOINT: validate_filename,
    Flow.FILE_NEW_NAME: validate_filename,
    Flow.FILE_NEW_FOLDER: validate_filename,
    Flow.FILE_RENAME: validate_filename,
    Flow.FILE_CONTENT: lambda s: clean_input(s, max_len=CFG.max_editable_chars),
    Flow.FILE_SEARCH: validate_search,
    Flow.ENV_KEY: validate_env_key,
    Flow.ENV_VALUE: validate_env_value,
    Flow.GIT_URL: validate_git_url,
    Flow.GIT_BRANCH: validate_git_ref,
    Flow.GIT_TOKEN: lambda s: clean_input(s, max_len=200),
    Flow.BACKUP_NOTE: validate_note,
    Flow.SETTINGS_TZ: validate_timezone,
    Flow.ADMIN_BROADCAST: lambda s: clean_input(s, max_len=3500),
}

#  Flows whose input is a credential: the prompt message is deleted after the
#  value is consumed so the token does not linger in chat history (B17 again).
SENSITIVE_FLOWS = frozenset({Flow.GIT_TOKEN, Flow.ENV_VALUE})


@dataclass(slots=True)
class FormSession:
    user_id: int
    chat_id: int
    flow: Flow
    project_id: int = 0
    prompt_message_id: int = 0
    origin_message_id: int = 0
    data: dict[str, Any] = field(default_factory=dict)
    attempts: int = 0
    created: float = field(default_factory=time.time)

    @property
    def age(self) -> float:
        return time.time() - self.created

    @property
    def sensitive(self) -> bool:
        return self.flow in SENSITIVE_FLOWS

    def validate(self, text: str) -> str:
        validator = VALIDATORS.get(self.flow, clean_input)
        return validator(text)


class FormManager:
    """Per-user conversation state with expiry (fixes B29 and B30)."""

    def __init__(self, ttl: float = 600.0, max_attempts: int = 5) -> None:
        self._sessions: dict[tuple[int, int], FormSession] = {}
        self._ttl = ttl
        self._max_attempts = max_attempts

    @staticmethod
    def _key(user_id: int, chat_id: int) -> tuple[int, int]:
        return int(user_id), int(chat_id)

    def open(
        self,
        user_id: int,
        chat_id: int,
        flow: Flow,
        *,
        project_id: int = 0,
        origin_message_id: int = 0,
        **data: Any,
    ) -> FormSession:
        session = FormSession(
            user_id=int(user_id),
            chat_id=int(chat_id),
            flow=flow,
            project_id=int(project_id),
            origin_message_id=int(origin_message_id),
            data=dict(data),
        )
        self._sessions[self._key(user_id, chat_id)] = session
        return session

    def get(self, user_id: int, chat_id: int) -> FormSession | None:
        key = self._key(user_id, chat_id)
        session = self._sessions.get(key)
        if session is None:
            return None
        if session.age > self._ttl:
            self._sessions.pop(key, None)
            return None
        return session

    def expect(self, user_id: int, chat_id: int, *flows: Flow) -> FormSession | None:
        session = self.get(user_id, chat_id)
        if session and (not flows or session.flow in flows):
            return session
        return None

    def advance(self, session: FormSession, flow: Flow, **data: Any) -> FormSession:
        session.flow = flow
        session.data.update(data)
        session.attempts = 0
        session.created = time.time()
        self._sessions[self._key(session.user_id, session.chat_id)] = session
        return session

    def fail(self, session: FormSession) -> bool:
        """Count a bad input; returns True when the session should be closed."""
        session.attempts += 1
        if session.attempts >= self._max_attempts:
            self.close(session.user_id, session.chat_id)
            return True
        return False

    def close(self, user_id: int, chat_id: int) -> FormSession | None:
        return self._sessions.pop(self._key(user_id, chat_id), None)

    def close_all_for(self, user_id: int) -> int:
        keys = [k for k in self._sessions if k[0] == int(user_id)]
        for key in keys:
            self._sessions.pop(key, None)
        return len(keys)

    def sweep(self) -> int:
        stale = [k for k, s in self._sessions.items() if s.age > self._ttl]
        for key in stale:
            self._sessions.pop(key, None)
        return len(stale)

    @property
    def active(self) -> int:
        return len(self._sessions)


FORMS = FormManager()


@dataclass(slots=True)
class Prompt:
    """Describes a question to ask; handlers turn this into a Screen."""

    flow: Flow
    text_key: str
    values: dict[str, Any] = field(default_factory=dict)
    cancel_action: str = Cb.CANCEL
    cancel_args: tuple[Any, ...] = ()
    skippable: bool = False
    skip_action: str = Cb.CONFIRM
    skip_args: tuple[Any, ...] = ()

    def screen(self, t: BoundTranslator, owner: int) -> Screen:
        kb = KB(owner)
        cells: list[Btn] = []
        if self.skippable:
            cells.append(kb.cell(t("common.skip"), self.skip_action, *self.skip_args))
        cells.append(kb.cell(t("common.cancel"), self.cancel_action, *self.cancel_args))
        kb.row(*cells)
        return Screen(t(self.text_key, **self.values), kb.build())


PROMPTS: dict[Flow, Prompt] = {
    Flow.PROJECT_NAME: Prompt(Flow.PROJECT_NAME, "project.create_ask_name"),
    Flow.FILE_NEW_NAME: Prompt(Flow.FILE_NEW_NAME, "files.ask_filename"),
    Flow.FILE_NEW_FOLDER: Prompt(Flow.FILE_NEW_FOLDER, "files.ask_foldername"),
    Flow.FILE_SEARCH: Prompt(Flow.FILE_SEARCH, "files.search_prompt"),
    Flow.ENV_KEY: Prompt(Flow.ENV_KEY, "env.ask_key"),
    Flow.GIT_URL: Prompt(Flow.GIT_URL, "git.ask_url"),
    Flow.GIT_BRANCH: Prompt(Flow.GIT_BRANCH, "git.ask_branch", skippable=True),
    Flow.GIT_TOKEN: Prompt(Flow.GIT_TOKEN, "git.ask_token", skippable=True),
    Flow.SETTINGS_TZ: Prompt(Flow.SETTINGS_TZ, "settings.ask_timezone"),
    Flow.ADMIN_BROADCAST: Prompt(Flow.ADMIN_BROADCAST, "admin.ask_broadcast"),
}


# ══ END OF CHUNK ══
# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 45 — SERVICE CONTAINER & REQUEST CONTEXT
# ═══════════════════════════════════════════════════════════════════════════════
#  The legacy file reached into module-level globals from inside every handler
#  (`db`, `bot`, `PROJECTS`, `running`, …).  That made ordering bugs invisible
#  and testing impossible.  Everything a handler needs now arrives through one
#  immutable Services container and a per-update Ctx object.
#
#  Legacy bugs fixed here:
#    B32  handlers trusted `update.effective_user.id` as the project owner, so
#         any user who guessed a project id could act on it.  Ctx.project()
#         performs the ownership/permission check centrally.
#    B33  the old code answered callback queries at the *end* of long operations,
#         so Telegram showed a spinner for 30s and often timed out.  Ctx.busy()
#         acknowledges immediately and then edits.
# ═══════════════════════════════════════════════════════════════════════════════


@dataclass(slots=True)
class Services:
    """Everything the handler layer is allowed to touch."""

    bot: Any
    db: "DB"
    users: "UserRepository"
    prefs: "PreferenceStore"
    quotas: "QuotaManager"
    projects: "ProjectRepository"
    processes: "ProcessManager"
    deployer: "DeploymentPipeline"
    queue: "DeployQueue"
    watchdog: "Watchdog"
    logs: "LogStore"
    files: FileService
    uploads: UploadService
    backups: BackupManager
    git: GitService
    notifier: Notifier
    scheduler: Scheduler
    presenter: ScreenPresenter
    i18n: Translator = I18N
    forms: FormManager = FORMS
    views: ViewStore = VIEWS
    started_at: float = field(default_factory=time.time)
    maintenance: bool = False
    maintenance_note: str = ""

    @property
    def uptime(self) -> float:
        return time.time() - self.started_at


class Denied(Exception):
    """Raised inside a handler when the actor may not perform the action."""

    def __init__(self, message_key: str = "err.denied", **values: Any) -> None:
        super().__init__(message_key)
        self.key = message_key
        self.values = values


class Abort(Exception):
    """Raised to end a handler early with a user-facing message."""

    def __init__(self, text: str, *, alert: bool = False) -> None:
        super().__init__(text)
        self.text = text
        self.alert = alert


@dataclass(slots=True)
class Ctx:
    """One request: who, where, in which language, with which services."""

    svc: Services
    user: "UserRecord"
    t: BoundTranslator
    chat_id: int
    message: Any = None
    query: Any = None
    cb: Callback | None = None
    state: ViewState | None = None
    ref: str = field(default_factory=lambda: uuid.uuid4().hex[:8])

    # ── shorthands ────────────────────────────────────────────────────────
    @property
    def uid(self) -> int:
        return self.user.id

    @property
    def is_callback(self) -> bool:
        return self.query is not None

    @property
    def message_id(self) -> int:
        target = self.message or getattr(self.query, "message", None)
        return int(getattr(target, "message_id", 0) or 0)

    def kb(self) -> KB:
        return KB(self.uid)

    # ── permission helpers ────────────────────────────────────────────────
    def require(self, perm: str) -> None:
        if not self.user.has(perm):
            raise Denied()

    def require_admin(self) -> None:
        if not self.user.is_admin:
            raise Denied()

    def require_owner(self) -> None:
        if not self.user.is_owner:
            raise Denied()

    async def project(
        self, project_id: Any, *, perm: str | None = None, writable: bool = True
    ) -> "ProjectRecord":
        """Load a project the actor is actually allowed to see (fixes B32)."""
        pid = safe_int(project_id, 0)
        if pid <= 0:
            raise Abort(self.t("project.not_found"))
        record = await self.svc.projects.get(pid)
        if record is None or record.archived:
            raise Abort(self.t("project.not_found"))
        owns = record.user_id == self.uid
        if not owns and not self.user.has(Perm.PROJECT_VIEW_ANY):
            raise Denied()
        if writable and not owns and not self.user.has(Perm.PROJECT_EDIT_ANY):
            raise Denied()
        if perm:
            self.require(perm)
        return record

    # ── output helpers ────────────────────────────────────────────────────
    async def show(self, screen: Screen) -> Any:
        if self.query is not None:
            return await self.svc.presenter.edit(self.query, self.uid, screen)
        return await self.svc.presenter.send(self.chat_id, self.uid, screen)

    async def reply(self, text: str, markup: Any = None) -> Any:
        return await self.show(Screen(text, markup))

    async def toast(self, text: str, *, alert: bool = False) -> None:
        if self.query is not None:
            await self.svc.presenter.toast(self.query, text, alert=alert)
        else:
            await self.svc.bot.send_message(self.chat_id, text[:4096])

    async def busy(self, key: str = "common.loading") -> None:
        """Acknowledge the tap right away so Telegram stops spinning (B33)."""
        if self.query is not None:
            with contextlib.suppress(Exception):
                await self.query.answer(self.t(key)[:190])

    async def send_document(
        self, path: Path, *, caption: str = "", filename: str | None = None
    ) -> Any:
        return await self.svc.bot.send_document(
            self.chat_id,
            FSInputFile(str(path), filename=filename or path.name),
            caption=caption[:1000] or None,
        )

    # ── navigation ────────────────────────────────────────────────────────
    def route(self, name: str) -> None:
        if self.state is not None:
            self.state.push(name)

    async def audit(self, action: str, detail: str = "", target: Any = None) -> None:
        await audit_log(
            self.svc, actor=self.uid, action=action, detail=detail, target=target
        )


async def audit_log(
    svc: Services,
    *,
    actor: int,
    action: str,
    detail: str = "",
    target: Any = None,
) -> None:
    """Append-only trail of privileged/destructive actions."""
    with contextlib.suppress(Exception):
        await svc.db.execute(
            """
            INSERT INTO audit_log (actor_id, action, target, detail, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                int(actor),
                str(action)[:64],
                str(target or "")[:64],
                str(detail)[:1000],
                utcnow().isoformat(),
            ),
        )


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 46 — MIDDLEWARE CHAIN
# ═══════════════════════════════════════════════════════════════════════════════
#  Order matters and is asserted in build_app(): Throttle -> Identity ->
#  Maintenance -> Context -> Errors.
#
#  Legacy bugs fixed here:
#    B34  every handler started with the same six lines of "get user, create if
#         missing, check ban".  One handler forgot the ban check, which let
#         banned users keep deploying.  Identity middleware makes it structural.
#    B35  the old throttle counted *all* users in one bucket, so one spammer
#         locked out everybody.  Buckets are per user and per bucket-class.
#    B36  unhandled exceptions propagated to aiogram's default handler, which
#         logged them and left the user staring at a spinner forever.
# ═══════════════════════════════════════════════════════════════════════════════


class TokenBucket:
    """Classic leaky bucket: `rate` tokens per second, burst `capacity`."""

    __slots__ = ("capacity", "rate", "_tokens", "_stamp")

    def __init__(self, capacity: int, rate: float) -> None:
        self.capacity = max(1, int(capacity))
        self.rate = max(0.01, float(rate))
        self._tokens = float(self.capacity)
        self._stamp = time.monotonic()

    def take(self, amount: float = 1.0) -> tuple[bool, float]:
        now = time.monotonic()
        self._tokens = min(
            self.capacity, self._tokens + (now - self._stamp) * self.rate
        )
        self._stamp = now
        if self._tokens >= amount:
            self._tokens -= amount
            return True, 0.0
        deficit = amount - self._tokens
        return False, deficit / self.rate


class RateLimiter:
    """Per-user, per-class rate limiting with idle eviction (fixes B35)."""

    CLASSES: dict[str, tuple[int, float]] = {
        "message": (12, 2.0),
        "callback": (25, 5.0),
        "upload": (4, 0.1),
        "deploy": (3, 0.05),
        "heavy": (2, 0.03),
    }

    def __init__(self) -> None:
        self._buckets: dict[tuple[int, str], TokenBucket] = {}
        self._seen: dict[tuple[int, str], float] = {}
        self._strikes: Counter[int] = Counter()

    def _bucket(self, user_id: int, kind: str) -> TokenBucket:
        key = (int(user_id), kind)
        bucket = self._buckets.get(key)
        if bucket is None:
            capacity, rate = self.CLASSES.get(kind, (10, 1.0))
            bucket = TokenBucket(capacity, rate)
            self._buckets[key] = bucket
        self._seen[key] = time.time()
        return bucket

    def check(self, user_id: int, kind: str = "message") -> tuple[bool, float]:
        ok, wait = self._bucket(user_id, kind).take()
        if ok:
            self._strikes.pop(int(user_id), None)
        else:
            self._strikes[int(user_id)] += 1
        return ok, wait

    def strikes(self, user_id: int) -> int:
        return int(self._strikes.get(int(user_id), 0))

    def sweep(self, idle: float = 900.0) -> int:
        cutoff = time.time() - idle
        stale = [k for k, seen in self._seen.items() if seen < cutoff]
        for key in stale:
            self._buckets.pop(key, None)
            self._seen.pop(key, None)
        return len(stale)


LIMITER = RateLimiter()

#  Callback actions that are cheap enough to skip the heavier throttle class.
_LIGHT_ACTIONS = frozenset({Cb.NOOP, Cb.CLOSE, Cb.HOME, Cb.PAGE, Cb.HELP})
#  Actions that consume real resources.
_HEAVY_ACTIONS = frozenset(
    {
        Cb.D_DEPLOY, Cb.D_START, Cb.D_RESTART, Cb.B_NEW, Cb.B_RESTORE_OK,
        Cb.G_SYNC, Cb.F_DOWNLOAD, Cb.L_DOWNLOAD, Cb.A_BCAST_OK,
    }
)


def _throttle_class(event: Any) -> str:
    if isinstance(event, CallbackQuery):
        cb = unpack(event.data, owner=event.from_user.id)
        if cb.action in _HEAVY_ACTIONS:
            return "heavy"
        if cb.action in _LIGHT_ACTIONS:
            return "callback"
        return "callback"
    if isinstance(event, Message) and getattr(event, "document", None):
        return "upload"
    return "message"


class ThrottleMiddleware(BaseMiddleware):
    def __init__(self, limiter: RateLimiter = LIMITER) -> None:
        self._limiter = limiter

    async def __call__(self, handler, event, data):  # type: ignore[override]
        user = getattr(event, "from_user", None)
        if user is None or getattr(user, "is_bot", False):
            return await handler(event, data)
        kind = _throttle_class(event)
        ok, wait = self._limiter.check(user.id, kind)
        if ok:
            return await handler(event, data)
        seconds = max(1, int(math.ceil(wait)))
        text = I18N.t("err.rate_limited", None, seconds=seconds)
        if isinstance(event, CallbackQuery):
            with contextlib.suppress(Exception):
                await event.answer(text[:190], show_alert=False)
        elif self._limiter.strikes(user.id) <= 3:
            # Stay quiet after repeated strikes so we do not amplify a flood.
            with contextlib.suppress(Exception):
                await event.answer(text)
        return None


class IdentityMiddleware(BaseMiddleware):
    """Resolves (or creates) the UserRecord and enforces bans (fixes B34)."""

    def __init__(self, svc_ref: Callable[[], Services]) -> None:
        self._svc_ref = svc_ref

    async def __call__(self, handler, event, data):  # type: ignore[override]
        svc = self._svc_ref()
        tg_user = getattr(event, "from_user", None)
        if tg_user is None or getattr(tg_user, "is_bot", False):
            return None

        record = await svc.users.upsert(
            user_id=tg_user.id,
            username=tg_user.username or "",
            first_name=tg_user.first_name or "",
            last_name=tg_user.last_name or "",
            language=Translator.normalise(tg_user.language_code),
        )
        if record.role is Role.BANNED:
            lang = record.language or DEFAULT_LANG
            text = I18N.t("err.banned", lang)
            if isinstance(event, CallbackQuery):
                with contextlib.suppress(Exception):
                    await event.answer(text[:190], show_alert=True)
            else:
                with contextlib.suppress(Exception):
                    await event.answer(text)
            return None

        await svc.users.touch(record.id)
        data["user"] = record
        data["svc"] = svc
        return await handler(event, data)


class MaintenanceMiddleware(BaseMiddleware):
    """Blocks non-admins while the operator has the bot in maintenance mode."""

    def __init__(self, svc_ref: Callable[[], Services]) -> None:
        self._svc_ref = svc_ref

    async def __call__(self, handler, event, data):  # type: ignore[override]
        svc = self._svc_ref()
        user: "UserRecord | None" = data.get("user")
        if not svc.maintenance or (user and user.is_admin):
            return await handler(event, data)
        lang = user.language if user else DEFAULT_LANG
        text = I18N.t("err.maintenance", lang)
        if svc.maintenance_note:
            text += f"\n\n<i>{html_escape(svc.maintenance_note)}</i>"
        if isinstance(event, CallbackQuery):
            with contextlib.suppress(Exception):
                await event.answer(I18N.t("err.maintenance", lang)[:190],
                                   show_alert=True)
        else:
            with contextlib.suppress(Exception):
                await event.answer(text)
        return None


class ContextMiddleware(BaseMiddleware):
    """Builds the Ctx object every handler signature asks for."""

    def __init__(self, svc_ref: Callable[[], Services]) -> None:
        self._svc_ref = svc_ref

    async def __call__(self, handler, event, data):  # type: ignore[override]
        svc = self._svc_ref()
        user: "UserRecord" = data["user"]
        lang = await svc.prefs.language(user.id) or user.language
        bound = svc.i18n.bind(lang)

        if isinstance(event, CallbackQuery):
            message = getattr(event, "message", None)
            chat_id = int(getattr(getattr(message, "chat", None), "id", user.id))
            state = svc.views.get(
                user.id, int(getattr(message, "message_id", 0) or 0), chat_id
            )
            ctx = Ctx(
                svc=svc, user=user, t=bound, chat_id=chat_id,
                query=event, message=message, state=state,
                cb=data.get("cb") or unpack(event.data, owner=user.id),
            )
        else:
            chat_id = int(getattr(getattr(event, "chat", None), "id", user.id))
            ctx = Ctx(
                svc=svc, user=user, t=bound, chat_id=chat_id, message=event
            )
        data["ctx"] = ctx
        return await handler(event, data)


class ErrorMiddleware(BaseMiddleware):
    """Last line of defence: no exception ever reaches the user raw (B36)."""

    async def __call__(self, handler, event, data):  # type: ignore[override]
        ctx: Ctx | None = data.get("ctx")
        try:
            return await handler(event, data)
        except asyncio.CancelledError:
            raise
        except Abort as exc:
            if ctx:
                await ctx.toast(exc.text, alert=exc.alert) if exc.alert else None
                if not exc.alert:
                    await ctx.reply(exc.text)
            return None
        except Denied as exc:
            if ctx:
                await ctx.toast(ctx.t(exc.key, **exc.values), alert=True)
            return None
        except (QuotaDenied,) as exc:
            if ctx:
                await ctx.reply(str(exc))
            return None
        except (FileServiceError, BackupError, GitError, ValidationError) as exc:
            if ctx:
                await ctx.reply(f"⚠️ {html_escape(str(exc))}")
            return None
        except Exception as exc:  # noqa: BLE001
            ref = ctx.ref if ctx else uuid.uuid4().hex[:8]
            log.exception("handler crashed [ref=%s]", ref)
            if ctx:
                with contextlib.suppress(Exception):
                    await ctx.reply(render_error(ctx.t, ref))
                with contextlib.suppress(Exception):
                    await ctx.svc.notifier.notify_owner(
                        f"Handler error <code>{ref}</code>\n"
                        f"user <code>{ctx.uid}</code>\n"
                        f"<code>{html_escape(type(exc).__name__)}: "
                        f"{html_escape(str(exc)[:300])}</code>"
                    )
            return None


class Action(BaseFilter):
    """Callback filter that also injects the parsed payload as `cb`."""

    def __init__(self, *actions: str) -> None:
        self.actions = frozenset(actions)

    async def __call__(self, query: CallbackQuery) -> bool | dict[str, Any]:
        cb = unpack(query.data, owner=query.from_user.id)
        if cb.action not in self.actions:
            return False
        if not cb.valid:
            # Stale vault token or forwarded button — tell the user politely.
            with contextlib.suppress(Exception):
                lang = Translator.normalise(query.from_user.language_code)
                await query.answer(I18N.t("common.expired", lang)[:190],
                                   show_alert=True)
            return False
        return {"cb": cb}


class InFlow(BaseFilter):
    """Matches a plain message when the sender has an open form session."""

    def __init__(self, *flows: Flow) -> None:
        self.flows = frozenset(flows)

    async def __call__(self, message: Message) -> bool | dict[str, Any]:
        chat = getattr(message, "chat", None)
        session = FORMS.expect(
            message.from_user.id, int(getattr(chat, "id", 0)), *self.flows
        )
        return {"session": session} if session else False


class AnyFlow(BaseFilter):
    """Matches when *some* form session is open, whatever its flow."""

    async def __call__(self, message: Message) -> bool | dict[str, Any]:
        chat = getattr(message, "chat", None)
        session = FORMS.get(message.from_user.id, int(getattr(chat, "id", 0)))
        return {"session": session} if session else False


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 47 — ENTRY COMMANDS, MAIN MENU, HELP & STATISTICS
# ═══════════════════════════════════════════════════════════════════════════════

core_router = Router(name="core")


async def _menu_screen(ctx: Ctx) -> Screen:
    svc = ctx.svc
    projects = await svc.projects.list_for_user(ctx.uid, limit=500)
    running = 0
    for project in projects:
        if await svc.processes.is_running(project.id):
            running += 1
    snapshot = await svc.quotas.snapshot(ctx.uid)
    text = render_main_menu(
        ctx.t,
        ctx.user,
        projects=len(projects),
        running=running,
        storage=snapshot.storage_used,
        storage_limit=snapshot.storage_limit,
    )
    return Screen(text, kb_main_menu(ctx.t, ctx.user))


@core_router.message(CommandStart())
async def cmd_start(message: Message, ctx: Ctx, **_: Any) -> None:
    ctx.svc.forms.close_all_for(ctx.uid)
    returning = ctx.user.deploys > 0 or ctx.user.seen_count > 1
    await ctx.reply(render_welcome(ctx.t, ctx.user, returning=returning))
    screen = await _menu_screen(ctx)
    ctx.route("home")
    await ctx.svc.presenter.send(ctx.chat_id, ctx.uid, screen)


@core_router.message(Command("menu", "home"))
async def cmd_menu(message: Message, ctx: Ctx, **_: Any) -> None:
    ctx.svc.forms.close_all_for(ctx.uid)
    ctx.route("home")
    await ctx.show(await _menu_screen(ctx))


@core_router.callback_query(Action(Cb.HOME))
async def cb_home(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    ctx.svc.forms.close_all_for(ctx.uid)
    ctx.route("home")
    await ctx.show(await _menu_screen(ctx))


@core_router.callback_query(Action(Cb.NOOP))
async def cb_noop(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    await ctx.toast("")


@core_router.callback_query(Action(Cb.CLOSE))
async def cb_close(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    ctx.svc.forms.close_all_for(ctx.uid)
    ctx.svc.views.drop(ctx.uid, ctx.message_id)
    with contextlib.suppress(Exception):
        await ctx.message.delete()
    await ctx.toast("")


@core_router.callback_query(Action(Cb.CANCEL))
async def cb_cancel(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    session = ctx.svc.forms.close(ctx.uid, ctx.chat_id)
    await ctx.toast(ctx.t("common.cancelled"))
    if session and session.project_id:
        await _show_project(ctx, session.project_id)
    else:
        await ctx.show(await _menu_screen(ctx))


@core_router.message(Command("cancel"))
async def cmd_cancel(message: Message, ctx: Ctx, **_: Any) -> None:
    closed = ctx.svc.forms.close_all_for(ctx.uid)
    await ctx.reply(
        ctx.t("common.cancelled") if closed else ctx.t("common.nothing_here")
    )


_HELP_BODY = """
❓ <b>How this works</b>

<b>1. Create a project</b>
Tap <b>➕ New project</b>, give it a name, then upload a ZIP/TAR archive or link
a git repository.

<b>2. Configure it</b>
Set the entrypoint (the file I should run) and add any secrets under
<b>🔑 Variables</b> — they are injected as environment variables, never written
into your code.

<b>3. Deploy</b>
<b>🚀 Deploy</b> installs dependencies from <code>requirements.txt</code> (or
<code>package.json</code>) into an isolated virtualenv and starts the process.
I keep it alive, restart it if it crashes, and record everything in
<b>📊 Logs</b>.

<b>Safety net</b>
<b>💾 Snapshots</b> archive your files before risky changes; restoring takes a
safety copy first, so nothing is ever lost in one step.

<b>Commands</b>
/start — open the bot
/menu — main menu
/projects — jump to your project list
/new — create a project
/stats — your usage
/settings — language, time zone, notifications
/cancel — abort whatever I am currently asking you
/id — show your Telegram id
"""


@core_router.message(Command("help"))
async def cmd_help(message: Message, ctx: Ctx, **_: Any) -> None:
    await _show_help(ctx)


@core_router.callback_query(Action(Cb.HELP))
async def cb_help(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    await _show_help(ctx)


async def _show_help(ctx: Ctx) -> None:
    kb = ctx.kb()
    kb.row(
        kb.cell(ctx.t("menu.new_project"), Cb.P_NEW),
        kb.cell(ctx.t("menu.projects"), Cb.P_LIST, 1),
    )
    kb.back_home(ctx.t)
    ctx.route("help")
    await ctx.show(Screen(_HELP_BODY.strip(), kb.build()))


@core_router.message(Command("id", "whoami"))
async def cmd_whoami(message: Message, ctx: Ctx, **_: Any) -> None:
    user = ctx.user
    body = (
        f"{user.role.badge} <b>{html_escape(user.display_name)}</b>\n"
        f"ID: <code>{user.id}</code>\n"
        f"Handle: {html_escape(user.handle or '—')}\n"
        f"Role: <b>{user.role.label}</b>\n"
        f"Language: {ctx.t.spec.label}\n"
        f"Joined: {human_delta(user.created_at)}"
    )
    await ctx.reply(body)


@core_router.message(Command("stats", "usage"))
async def cmd_stats(message: Message, ctx: Ctx, **_: Any) -> None:
    await _show_stats(ctx)


@core_router.callback_query(Action(Cb.STATS))
async def cb_stats(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    await _show_stats(ctx)


async def _show_stats(ctx: Ctx) -> None:
    svc = ctx.svc
    snapshot = await svc.quotas.snapshot(ctx.uid)
    projects = await svc.projects.list_for_user(ctx.uid, limit=500)
    running = [p for p in projects if await svc.processes.is_running(p.id)]
    faulted = [p for p in projects if p.status.is_faulted]
    backup_bytes = await svc.backups.total_size_for_user(ctx.uid)

    lines = [
        ctx.t("quota.title"),
        "",
        f"📦 {ctx.t.plural('plural.project', len(projects))} · "
        f"🟢 {len(running)} running · 🔴 {len(faulted)} faulted",
        "",
        snapshot.render(),
        "",
        f"💾 Snapshots: <b>{human_size(backup_bytes)}</b>",
        f"🚀 Lifetime deploys: <b>{ctx.user.deploys}</b>",
    ]
    if running:
        lines.append("\n<b>Live now</b>")
        for project in running[:8]:
            stats = await svc.processes.sample(project.id)
            lines.append(
                f"• {project.badge} <b>{html_escape(project.name)}</b> — "
                f"{human_seconds(stats.uptime if stats else 0)} · "
                f"CPU {stats.cpu:.0f}% · RAM {human_size(stats.rss if stats else 0)}"
            )

    kb = ctx.kb()
    kb.row(
        kb.cell(ctx.t("common.refresh"), Cb.STATS),
        kb.cell(ctx.t("menu.projects"), Cb.P_LIST, 1),
    )
    kb.back_home(ctx.t)
    ctx.route("stats")
    await ctx.show(Screen("\n".join(lines), kb.build()))


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 48 — PROJECT LIFECYCLE SCREENS
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B37  the create wizard wrote a DB row *before* validating the name, leaving
#         half-created rows whenever validation failed.  Creation is now a
#         single transactional step at the end of the wizard.
#    B38  deleting a project removed the DB row but left the directory, the
#         running process and the port reservation behind.  _delete_project()
#         tears down in the correct order.
#    B39  "project card" rendering sampled CPU synchronously in a loop, so a
#         user with 20 projects blocked the event loop for seconds.  Sampling is
#         only done for the single project being displayed.
# ═══════════════════════════════════════════════════════════════════════════════

project_router = Router(name="projects")

PROJECTS_PER_PAGE = 8


@project_router.message(Command("projects", "list", "ls"))
async def cmd_projects(message: Message, ctx: Ctx, **_: Any) -> None:
    await _show_project_list(ctx, 1)


@project_router.callback_query(Action(Cb.P_LIST))
async def cb_project_list(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    await _show_project_list(ctx, cb.int_arg(0, 1))


async def _show_project_list(ctx: Ctx, page: int) -> None:
    records = await ctx.svc.projects.list_for_user(ctx.uid, limit=500)
    pageset = paginate(records, page, PROJECTS_PER_PAGE)
    text = render_project_list(ctx.t, pageset.items, total=pageset.total)
    markup = kb_project_list(
        ctx.t, ctx.user, pageset.items, page=pageset.page, pages=pageset.pages
    )
    ctx.route(f"projects:{pageset.page}")
    await ctx.show(Screen(text, markup))


async def _project_screen(ctx: Ctx, project: "ProjectRecord") -> Screen:
    svc = ctx.svc
    running = await svc.processes.is_running(project.id)
    stats = await svc.processes.sample(project.id) if running else None  # B39
    size, files = await svc.files.disk_usage(project.path)
    text = render_project_card(
        ctx.t,
        project,
        cpu=stats.cpu if stats else None,
        ram=stats.rss if stats else None,
        size=size,
        files=files,
        uptime=human_seconds(stats.uptime) if stats else None,
    )
    if project.last_error:
        text += f"\n\n⚠️ <i>{html_escape(project.last_error[:200])}</i>"
    return Screen(text, kb_project_menu(ctx.t, ctx.user, project, running=running))


async def _show_project(ctx: Ctx, project_id: Any) -> None:
    project = await ctx.project(project_id, writable=False)
    ctx.route(f"project:{project.id}")
    if ctx.state is not None:
        ctx.state.set("project_id", project.id)
    await ctx.show(await _project_screen(ctx, project))


@project_router.callback_query(Action(Cb.P_VIEW))
async def cb_project_view(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    await _show_project(ctx, cb.int_arg(0))


@project_router.message(Command("project"))
async def cmd_project(message: Message, ctx: Ctx, command: Any, **_: Any) -> None:
    arg = (getattr(command, "args", "") or "").strip()
    if not arg:
        await _show_project_list(ctx, 1)
        return
    project = await ctx.svc.projects.resolve(ctx.uid, arg)
    if project is None:
        raise Abort(ctx.t("project.not_found"))
    await _show_project(ctx, project.id)


# ── creation wizard ──────────────────────────────────────────────────────────

@project_router.message(Command("new", "create"))
async def cmd_new_project(message: Message, ctx: Ctx, **_: Any) -> None:
    await _begin_create(ctx)


@project_router.callback_query(Action(Cb.P_NEW))
async def cb_new_project(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    await _begin_create(ctx)


async def _begin_create(ctx: Ctx) -> None:
    ctx.require(Perm.PROJECT_CREATE)
    #  Fail fast on the quota rather than after the user typed a name.
    await ctx.svc.quotas.check_new_project(ctx.uid)
    ctx.svc.forms.open(
        ctx.uid, ctx.chat_id, Flow.PROJECT_NAME, origin_message_id=ctx.message_id
    )
    ctx.route("project:new")
    await ctx.show(PROMPTS[Flow.PROJECT_NAME].screen(ctx.t, ctx.uid))


@project_router.message(InFlow(Flow.PROJECT_NAME), F.text)
async def on_project_name(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    try:
        name = session.validate(message.text or "")
    except ValidationError as exc:
        if ctx.svc.forms.fail(session):
            await ctx.reply(ctx.t("common.cancelled"))
            return
        await ctx.reply(ctx.t("err.invalid_input", hint=html_escape(str(exc))))
        return

    if await ctx.svc.projects.get_by_name(ctx.uid, name):
        await ctx.reply(ctx.t("project.name_taken", name=html_escape(name)))
        return

    #  B37: nothing is persisted until this single call succeeds.
    project = await ctx.svc.projects.create(ctx.uid, name)
    ctx.svc.forms.close(ctx.uid, ctx.chat_id)
    await ctx.audit("project.create", detail=name, target=project.id)
    await ctx.reply(ctx.t("project.created", name=html_escape(project.name)))
    await _ask_source(ctx, project)


async def _ask_source(ctx: Ctx, project: "ProjectRecord") -> None:
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("project.source_upload"), Cb.F_UPLOAD, project.id, ""))
    kb.row(kb.cell(ctx.t("project.source_git"), Cb.G_LINK, project.id))
    kb.row(kb.cell(ctx.t("project.source_empty"), Cb.P_VIEW, project.id))
    await ctx.svc.presenter.send(
        ctx.chat_id, ctx.uid, Screen(ctx.t("project.create_ask_source"), kb.build())
    )


# ── rename ───────────────────────────────────────────────────────────────────

@project_router.callback_query(Action(Cb.P_RENAME))
async def cb_project_rename(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    project = await ctx.project(cb.int_arg(0))
    ctx.svc.forms.open(
        ctx.uid, ctx.chat_id, Flow.PROJECT_RENAME,
        project_id=project.id, origin_message_id=ctx.message_id,
    )
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.P_VIEW, project.id))
    await ctx.show(
        Screen(ctx.t("project.create_ask_name"), kb.build())
    )


@project_router.message(InFlow(Flow.PROJECT_RENAME), F.text)
async def on_project_rename(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    project = await ctx.project(session.project_id)
    try:
        name = session.validate(message.text or "")
    except ValidationError as exc:
        await ctx.reply(ctx.t("err.invalid_input", hint=html_escape(str(exc))))
        return
    if await ctx.svc.projects.get_by_name(ctx.uid, name):
        await ctx.reply(ctx.t("project.name_taken", name=html_escape(name)))
        return
    await ctx.svc.projects.rename(project.id, name)
    ctx.svc.forms.close(ctx.uid, ctx.chat_id)
    await ctx.audit("project.rename", detail=f"{project.name} -> {name}",
                    target=project.id)
    await ctx.reply(ctx.t("project.renamed", name=html_escape(name)))
    await _show_project(ctx, project.id)


# ── settings ─────────────────────────────────────────────────────────────────

_SETTABLE_FIELDS: dict[str, tuple[str, str]] = {
    "entrypoint": ("🎯 Entrypoint", "text"),
    "python_version": ("🐍 Runtime", "cycle"),
    "auto_restart": ("♻️ Auto-restart on crash", "bool"),
    "auto_backup": ("💾 Scheduled snapshots", "bool"),
    "notify_crash": ("🔥 Notify me on crash", "bool"),
    "install_deps": ("📦 Install dependencies on deploy", "bool"),
}


@project_router.callback_query(Action(Cb.P_SETTINGS))
async def cb_project_settings(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    project = await ctx.project(cb.int_arg(0))
    await _show_project_settings(ctx, project)


async def _show_project_settings(ctx: Ctx, project: "ProjectRecord") -> None:
    kb = ctx.kb()
    lines = [
        f"⚙️ <b>{html_escape(project.name)}</b> — settings",
        "",
        f"🎯 Entrypoint: <code>{html_escape(project.entrypoint or '—')}</code>",
        f"🐍 Runtime: <code>{html_escape(project.python_version or 'default')}</code>",
        f"📦 Type: {project.type_badge}",
        f"🔌 Port: <code>{project.port or '—'}</code>",
    ]
    for key, (label, kind) in _SETTABLE_FIELDS.items():
        if kind == "bool":
            state = "✅" if project.config.get(key, True) else "❌"
            kb.row(kb.cell(f"{state} {label}", Cb.P_SET_FIELD, project.id, key))
        else:
            kb.row(kb.cell(label, Cb.P_SET_FIELD, project.id, key))
    kb.row(
        kb.cell(ctx.t("common.rename"), Cb.P_RENAME, project.id),
        kb.cell(ctx.t("common.delete"), Cb.P_DEL, project.id),
    )
    kb.row(kb.cell(ctx.t("common.back"), Cb.P_VIEW, project.id))
    ctx.route(f"project:{project.id}:settings")
    await ctx.show(Screen("\n".join(lines), kb.build()))


@project_router.callback_query(Action(Cb.P_SET_FIELD))
async def cb_project_set_field(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    project = await ctx.project(cb.int_arg(0))
    key = cb.arg(1)
    if key not in _SETTABLE_FIELDS:
        raise Abort(ctx.t("err.invalid_input", hint=""))
    _, kind = _SETTABLE_FIELDS[key]

    if kind == "bool":
        current = bool(project.config.get(key, True))
        await ctx.svc.projects.merge_config(project.id, {key: not current})
        project = await ctx.project(project.id)
        await ctx.toast(ctx.t("settings.saved"))
        await _show_project_settings(ctx, project)
        return

    if key == "python_version":
        options = list(CFG.python_runtimes)
        if options:
            current = project.python_version or options[0]
            nxt = options[(options.index(current) + 1) % len(options)] \
                if current in options else options[0]
            await ctx.svc.projects.update_fields(project.id, python_version=nxt)
            await ctx.toast(nxt)
            await _show_project_settings(ctx, await ctx.project(project.id))
        return

    if key == "entrypoint":
        candidates = await _entrypoint_candidates(ctx, project)
        kb = ctx.kb()
        kb.grid(
            [kb.cell(name[:34], Cb.P_SET_FIELD, project.id, "ep", name)
             for name in candidates[:12]],
            per_row=2,
        )
        kb.row(kb.cell(ctx.t("common.cancel"), Cb.P_SETTINGS, project.id))
        await ctx.show(Screen("🎯 Choose the file to run:", kb.build()))
        return

    if key == "ep":  # chosen from the list above
        chosen = cb.tail(2)
        await ctx.svc.projects.update_fields(project.id, entrypoint=chosen)
        await ctx.toast(ctx.t("settings.saved"))
        await _show_project_settings(ctx, await ctx.project(project.id))


async def _entrypoint_candidates(ctx: Ctx, project: "ProjectRecord") -> list[str]:
    def _scan() -> list[str]:
        root = project.path
        hits: list[str] = []
        for name in ENTRYPOINT_CANDIDATES:
            if (root / name).is_file():
                hits.append(name)
        for path in sorted(root.rglob("*.py"))[:200]:
            rel = str(path.relative_to(root))
            if rel not in hits and not FileService._is_noise(rel):
                hits.append(rel)
        return hits[:20]

    return await asyncio.to_thread(_scan)


# ── deletion ─────────────────────────────────────────────────────────────────

@project_router.callback_query(Action(Cb.P_DEL))
async def cb_project_delete_ask(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    project = await ctx.project(cb.int_arg(0))
    markup = kb_confirm(
        ctx.t, ctx.uid, Cb.P_DEL_OK, project.id,
        cancel_action=Cb.P_VIEW, cancel_args=(project.id,),
    )
    await ctx.show(
        Screen(
            ctx.t("project.delete_confirm", name=html_escape(project.name)), markup
        )
    )


@project_router.callback_query(Action(Cb.P_DEL_OK))
async def cb_project_delete(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    project = await ctx.project(cb.int_arg(0))
    await ctx.busy()
    name = project.name
    await _delete_project(ctx.svc, project)
    await ctx.audit("project.delete", detail=name, target=project.id)
    await ctx.reply(ctx.t("project.deleted", name=html_escape(name)))
    await _show_project_list(ctx, 1)


async def _delete_project(svc: Services, project: "ProjectRecord") -> None:
    """Ordered teardown so nothing is orphaned (fixes B38)."""
    with contextlib.suppress(Exception):
        await svc.queue.cancel_for_project(project.id)
    with contextlib.suppress(Exception):
        await svc.processes.stop(project.id, reason="project deleted", force=True)
    with contextlib.suppress(Exception):
        svc.watchdog.forget(project.id)
    with contextlib.suppress(Exception):
        await svc.backups.purge_project(project.id)
    with contextlib.suppress(Exception):
        await svc.logs.purge_project(project.id)
    await svc.projects.delete(project.id)  # cascades rows, frees port, rmtree


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 49 — FILE BROWSER, VIEWER & EDITOR
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B40  the browser stored the current directory in a module-level variable,
#         so two users browsing at once saw each other's folder.  The path now
#         travels inside the callback payload (spilling to the vault when long).
#    B41  editing a file sent the whole content as a normal message, which broke
#         at 4096 characters and mangled code with HTML entities.  Long files
#         are delivered as documents and content is escaped inside <pre>.
#    B42  "download" streamed the file even when it was 400 MB.
# ═══════════════════════════════════════════════════════════════════════════════

files_router = Router(name="files")

FILES_PER_PAGE = 10


@files_router.callback_query(Action(Cb.F_BROWSE))
async def cb_browse(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), writable=False)
    await _show_browser(ctx, project, cb.tail(1), page=1)


@files_router.callback_query(Action(Cb.PAGE))
async def cb_page(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    """Generic pager: PAGE:<n>:<inner-action>:<inner-args…>"""
    page = cb.int_arg(0, 1)
    inner = cb.arg(1)
    if inner == Cb.F_BROWSE:
        project = await ctx.project(cb.int_arg(2), writable=False)
        await _show_browser(ctx, project, cb.tail(3), page=page)
        return
    if inner == Cb.B_LIST:
        await ctx.toast("")
        return
    await ctx.toast(ctx.t("common.expired"))


async def _show_browser(
    ctx: Ctx, project: "ProjectRecord", rel: str, *, page: int = 1
) -> None:
    show_hidden = bool(await ctx.svc.prefs.get(ctx.uid, "show_hidden_files"))
    entries = await ctx.svc.files.list_dir(
        project.path, rel, show_hidden=show_hidden
    )
    pageset = paginate(entries, page, FILES_PER_PAGE)
    text = render_file_listing(ctx.t, project, rel, pageset.items)
    if pageset.pages > 1:
        text += f"\n<i>{pageset.label(ctx.t)}</i>"
    markup = kb_file_browser(
        ctx.t, ctx.user, project, rel, pageset.items,
        page=pageset.page, pages=pageset.pages,
    )
    ctx.route(f"files:{project.id}:{rel}")
    if ctx.state is not None:
        ctx.state.set("cwd", rel)
        ctx.state.set("project_id", project.id)
    await ctx.show(Screen(text, markup))


@files_router.callback_query(Action(Cb.F_OPEN))
async def cb_file_open(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), writable=False)
    rel = cb.tail(1)
    entry = await ctx.svc.files.stat(project.path, rel)

    head = (
        f"{entry.icon} <b>{html_escape(entry.name)}</b>\n"
        f"<code>/{html_escape(entry.rel)}</code>\n\n"
        f"Size: {human_size(entry.size)}\n"
        f"Modified: {human_delta_ts(entry.mtime)}"
    )
    if entry.editable:
        try:
            content, truncated = await ctx.svc.files.read_text(
                project.path, rel, max_bytes=2800
            )
        except FileServiceError:
            content, truncated = "", False
        if content:
            body = html_escape(content)
            head += f"\n\n<pre>{body}</pre>"
            if truncated:
                head += f"\n<i>…truncated, {human_size(entry.size)} total</i>"
    elif not entry.is_dir:
        head += f"\n\n<i>{ctx.t('files.binary')}</i>"

    ctx.route(f"file:{project.id}:{rel}")
    await ctx.show(Screen(head, kb_file_actions(ctx.t, ctx.user, project, entry)))


@files_router.callback_query(Action(Cb.F_EDIT))
async def cb_file_edit(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0))
    rel = cb.tail(1)
    entry = await ctx.svc.files.stat(project.path, rel)
    if not entry.editable:
        raise Abort(
            ctx.t(
                "files.too_big_to_edit",
                path=html_escape(rel),
                size=human_size(entry.size),
                limit=human_size(CFG.max_editable_bytes),
            )
        )

    content, truncated = await ctx.svc.files.read_text(project.path, rel)
    session = ctx.svc.forms.open(
        ctx.uid, ctx.chat_id, Flow.FILE_CONTENT,
        project_id=project.id, origin_message_id=ctx.message_id, rel=rel,
    )
    session.data["truncated"] = truncated

    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.F_OPEN, project.id, rel))
    prompt = ctx.t("files.ask_content", path=html_escape(rel))
    if truncated:
        prompt += (
            "\n\n⚠️ <i>The file is larger than the editor window; saving will "
            "replace the whole file with what you send.</i>"
        )
    await ctx.show(Screen(prompt, kb.build()))

    #  B41: deliver the current content in a form the user can copy back.
    if len(content) > 3000:
        tmp = Path(CFG.tmp_dir) / f"edit-{project.id}-{uuid.uuid4().hex[:6]}-{entry.name}"
        tmp.parent.mkdir(parents=True, exist_ok=True)
        await asyncio.to_thread(tmp.write_text, content, "utf-8")
        with contextlib.suppress(Exception):
            await ctx.send_document(tmp, caption=f"/{rel}", filename=entry.name)
        with contextlib.suppress(OSError):
            tmp.unlink()
    elif content:
        await ctx.svc.bot.send_message(
            ctx.chat_id, f"<pre>{html_escape(content)}</pre>"
        )


@files_router.message(InFlow(Flow.FILE_CONTENT), F.text | F.document)
async def on_file_content(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    project = await ctx.project(session.project_id)
    rel = str(session.data.get("rel") or "")
    if not rel:
        ctx.svc.forms.close(ctx.uid, ctx.chat_id)
        raise Abort(ctx.t("common.expired"))

    if getattr(message, "document", None):
        path = await ctx.svc.uploads.download(message.document)
        try:
            data = await asyncio.to_thread(path.read_bytes)
        finally:
            with contextlib.suppress(OSError):
                shutil.rmtree(path.parent, ignore_errors=True)
        entry = await ctx.svc.files.write_bytes(project, rel, data)
    else:
        try:
            content = session.validate(message.text or "")
        except ValidationError as exc:
            await ctx.reply(ctx.t("err.invalid_input", hint=html_escape(str(exc))))
            return
        entry = await ctx.svc.files.write_text(project, rel, content)

    ctx.svc.forms.close(ctx.uid, ctx.chat_id)
    await ctx.audit("file.write", detail=rel, target=project.id)
    await ctx.reply(
        ctx.t("files.saved", path=html_escape(rel), size=human_size(entry.size))
    )
    if await ctx.svc.processes.is_running(project.id):
        kb = ctx.kb()
        kb.row(
            kb.cell(ctx.t("project.restart"), Cb.D_RESTART, project.id),
            kb.cell(ctx.t("common.back"), Cb.F_BROWSE, project.id,
                    FileService.parent_of(rel)),
        )
        await ctx.svc.presenter.send(
            ctx.chat_id, ctx.uid,
            Screen("♻️ The process is running — restart to pick up the change?",
                   kb.build()),
        )
    else:
        await _show_browser(ctx, project, FileService.parent_of(rel))


# ── create / rename / delete ─────────────────────────────────────────────────

@files_router.callback_query(Action(Cb.F_NEW, Cb.F_MKDIR))
async def cb_file_new(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0))
    rel = cb.tail(1)
    flow = Flow.FILE_NEW_NAME if cb.action == Cb.F_NEW else Flow.FILE_NEW_FOLDER
    ctx.svc.forms.open(
        ctx.uid, ctx.chat_id, flow, project_id=project.id,
        origin_message_id=ctx.message_id, cwd=rel,
    )
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.F_BROWSE, project.id, rel))
    await ctx.show(Screen(PROMPTS[flow].text_key and ctx.t(PROMPTS[flow].text_key),
                          kb.build()))


@files_router.message(InFlow(Flow.FILE_NEW_NAME, Flow.FILE_NEW_FOLDER), F.text)
async def on_file_new_name(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    project = await ctx.project(session.project_id)
    cwd = str(session.data.get("cwd") or "")
    try:
        name = session.validate(message.text or "")
    except ValidationError as exc:
        await ctx.reply(ctx.t("err.invalid_input", hint=html_escape(str(exc))))
        return

    if session.flow is Flow.FILE_NEW_FOLDER:
        rel = await ctx.svc.files.mkdir(project.path, cwd, name)
        ctx.svc.forms.close(ctx.uid, ctx.chat_id)
        await ctx.reply(f"📁 Created <code>{html_escape(rel)}</code>.")
        await _show_browser(ctx, project, rel)
        return

    rel = await ctx.svc.files.touch(project.path, cwd, name)
    ctx.svc.forms.advance(session, Flow.FILE_CONTENT, rel=rel)
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.skip"), Cb.F_BROWSE, project.id, cwd))
    await ctx.reply(ctx.t("files.ask_content", path=html_escape(rel)), kb.build())


@files_router.callback_query(Action(Cb.F_RENAME))
async def cb_file_rename(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0))
    rel = cb.tail(1)
    ctx.svc.forms.open(
        ctx.uid, ctx.chat_id, Flow.FILE_RENAME, project_id=project.id,
        origin_message_id=ctx.message_id, rel=rel,
    )
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.F_OPEN, project.id, rel))
    await ctx.show(
        Screen(f"✏️ New name for <code>{html_escape(rel)}</code>:", kb.build())
    )


@files_router.message(InFlow(Flow.FILE_RENAME), F.text)
async def on_file_rename(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    project = await ctx.project(session.project_id)
    rel = str(session.data.get("rel") or "")
    try:
        name = session.validate(message.text or "")
    except ValidationError as exc:
        await ctx.reply(ctx.t("err.invalid_input", hint=html_escape(str(exc))))
        return
    new_rel = await ctx.svc.files.rename(project, rel, name)
    ctx.svc.forms.close(ctx.uid, ctx.chat_id)
    await ctx.reply(f"✏️ <code>{html_escape(rel)}</code> → "
                    f"<code>{html_escape(new_rel)}</code>")
    await _show_browser(ctx, project, FileService.parent_of(new_rel))


@files_router.callback_query(Action(Cb.F_DEL))
async def cb_file_delete_ask(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    project = await ctx.project(cb.int_arg(0))
    rel = cb.tail(1)
    markup = kb_confirm(
        ctx.t, ctx.uid, Cb.F_DEL_OK, project.id, rel,
        cancel_action=Cb.F_OPEN, cancel_args=(project.id, rel),
    )
    await ctx.show(
        Screen(f"⚠️ Delete <code>{html_escape(rel)}</code>?", markup)
    )


@files_router.callback_query(Action(Cb.F_DEL_OK))
async def cb_file_delete(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0))
    rel = cb.tail(1)
    await ctx.busy()
    result = await ctx.svc.files.delete(project, rel)
    await ctx.audit("file.delete", detail=rel, target=project.id)
    await ctx.toast("🗑")
    await ctx.svc.presenter.send(ctx.chat_id, ctx.uid, Screen(result))
    await _show_browser(ctx, project, FileService.parent_of(rel))


# ── download / upload ────────────────────────────────────────────────────────

@files_router.callback_query(Action(Cb.F_DOWNLOAD))
async def cb_file_download(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    project = await ctx.project(cb.int_arg(0), writable=False)
    rel = cb.tail(1)
    entry = await ctx.svc.files.stat(project.path, rel)
    await ctx.busy()

    if entry.is_dir:
        archive = await ctx.svc.files.zip_path(project.path, rel)
        try:
            if archive.stat().st_size > CFG.max_send_bytes:
                raise Abort(
                    f"That folder compresses to {human_size(archive.stat().st_size)}, "
                    f"which is above the {human_size(CFG.max_send_bytes)} send limit."
                )
            await ctx.send_document(archive, caption=f"📁 /{rel or project.name}")
        finally:
            with contextlib.suppress(OSError):
                archive.unlink()
        return

    #  B42: never try to stream something Telegram will reject anyway.
    if entry.size > CFG.max_send_bytes:
        raise Abort(
            f"<code>{html_escape(entry.name)}</code> is {human_size(entry.size)}; "
            f"the limit is {human_size(CFG.max_send_bytes)}."
        )
    path = ctx.svc.files.resolve(project.path, rel)
    await ctx.send_document(path, caption=f"/{rel}")


@files_router.callback_query(Action(Cb.F_UPLOAD))
async def cb_file_upload(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0))
    rel = cb.tail(1)
    snapshot = await ctx.svc.quotas.snapshot(ctx.uid)
    ctx.svc.forms.open(
        ctx.uid, ctx.chat_id, Flow.UPLOAD_WAIT, project_id=project.id,
        origin_message_id=ctx.message_id, cwd=rel,
    )
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.F_BROWSE, project.id, rel))
    body = (
        f"⬆️ Send a file or a <code>.zip</code>/<code>.tar.gz</code> archive to "
        f"place into <code>/{html_escape(rel) or '.'}</code>.\n\n"
        f"Max per file: {human_size(CFG.max_upload_bytes)}\n"
        f"Space left: {human_size(max(0, snapshot.storage_left))}"
    )
    await ctx.show(Screen(body, kb.build()))


@files_router.message(InFlow(Flow.UPLOAD_WAIT), F.document)
async def on_upload(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    project = await ctx.project(session.project_id)
    cwd = str(session.data.get("cwd") or "")
    notice = await ctx.svc.bot.send_message(ctx.chat_id, ctx.t("common.loading"))
    try:
        result = await ctx.svc.uploads.ingest(project, message.document, rel_dir=cwd)
    finally:
        with contextlib.suppress(Exception):
            await notice.delete()
    ctx.svc.forms.close(ctx.uid, ctx.chat_id)
    await ctx.audit(
        "file.upload",
        detail=f"{message.document.file_name} -> /{cwd}",
        target=project.id,
    )
    kb = ctx.kb()
    kb.row(
        kb.cell(ctx.t("project.deploy"), Cb.D_DEPLOY, project.id),
        kb.cell(ctx.t("project.files"), Cb.F_BROWSE, project.id, cwd),
    )
    kb.row(kb.cell(ctx.t("common.back"), Cb.P_VIEW, project.id))
    await ctx.reply(result.render(), kb.build())


@files_router.message(F.document, ~AnyFlow())
async def on_stray_document(message: Message, ctx: Ctx, **_: Any) -> None:
    """A document arrived with no upload prompt open — offer a destination."""
    projects = await ctx.svc.projects.list_for_user(ctx.uid, limit=20)
    if not projects:
        await ctx.reply(ctx.t("project.list_empty"), kb_main_menu(ctx.t, ctx.user))
        return
    kb = ctx.kb()
    kb.grid(
        [kb.cell(f"{p.badge} {p.name}"[:34], Cb.F_UPLOAD, p.id, "")
         for p in projects],
        per_row=2,
    )
    kb.row(kb.cell(ctx.t("menu.new_project"), Cb.P_NEW))
    kb.back_home(ctx.t)
    await ctx.reply("📥 Which project should this go into?", kb.build())


# ── search & tree ────────────────────────────────────────────────────────────

@files_router.callback_query(Action(Cb.F_SEARCH))
async def cb_file_search(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), writable=False)
    ctx.svc.forms.open(
        ctx.uid, ctx.chat_id, Flow.FILE_SEARCH, project_id=project.id,
        origin_message_id=ctx.message_id,
    )
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.F_BROWSE, project.id, ""))
    await ctx.show(Screen(ctx.t("files.search_prompt"), kb.build()))


@files_router.message(InFlow(Flow.FILE_SEARCH), F.text)
async def on_file_search(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    project = await ctx.project(session.project_id, writable=False)
    try:
        needle = session.validate(message.text or "")
    except ValidationError as exc:
        await ctx.reply(ctx.t("err.invalid_input", hint=html_escape(str(exc))))
        return
    ctx.svc.forms.close(ctx.uid, ctx.chat_id)

    hits = await ctx.svc.files.search(project.path, needle)
    kb = ctx.kb()
    if not hits:
        kb.row(kb.cell(ctx.t("common.back"), Cb.F_BROWSE, project.id, ""))
        await ctx.reply(
            ctx.t("files.search_none", needle=html_escape(needle)), kb.build()
        )
        return

    lines = [ctx.t("files.search_results", count=len(hits),
                   needle=html_escape(needle)), ""]
    seen: list[str] = []
    for rel, lineno, text in hits[:25]:
        lines.append(
            f"<code>{html_escape(rel)}:{lineno}</code>\n"
            f"  <i>{html_escape(text[:120])}</i>"
        )
        if rel not in seen:
            seen.append(rel)
    kb.grid(
        [kb.cell(f"📄 {Path(rel).name}"[:34], Cb.F_OPEN, project.id, rel)
         for rel in seen[:8]],
        per_row=2,
    )
    kb.row(kb.cell(ctx.t("common.back"), Cb.F_BROWSE, project.id, ""))
    await ctx.reply("\n".join(lines)[:4000], kb.build())


@files_router.callback_query(Action(Cb.F_TREE))
async def cb_file_tree(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), writable=False)
    rel = cb.tail(1)
    await ctx.busy()
    tree = await ctx.svc.files.tree(project.path, rel, depth=4, limit=300)
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.back"), Cb.F_BROWSE, project.id, rel))
    body = f"🌳 <b>{html_escape(project.name)}</b>\n<pre>{html_escape(tree)}</pre>"
    await ctx.show(Screen(body[:4000], kb.build()))


# ══ END OF CHUNK ══
# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 50 — DEPLOY, START, STOP & RESTART HANDLERS
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B43  the deploy handler awaited the whole pipeline inline, so a 90-second
#         pip install blocked the handler slot and Telegram retried the update,
#         launching the *same* deployment two or three times.  Deployments now
#         go through the queue, and a per-project guard rejects duplicates.
#    B44  progress was reported by sending a new message per step, spamming the
#         chat with a dozen messages per deploy.  A single message is edited.
#    B45  a failed deploy left the project marked "running", so the watchdog
#         kept trying to restart a process that had never started.
#    B46  stop() only signalled the direct child, leaving pip/node grandchildren
#         holding the port.  Handled in Section 28, wired through here.
# ═══════════════════════════════════════════════════════════════════════════════

deploy_router = Router(name="deploy")

#  Projects with an operation in flight.  Guards against double taps and the
#  Telegram update-retry storm that caused B43.
_IN_FLIGHT: dict[int, str] = {}


@contextlib.asynccontextmanager
async def _operation(ctx: Ctx, project: "ProjectRecord", label: str):
    current = _IN_FLIGHT.get(project.id)
    if current:
        raise Abort(ctx.t("err.busy"), alert=True)
    _IN_FLIGHT[project.id] = label
    try:
        yield
    finally:
        _IN_FLIGHT.pop(project.id, None)


class ProgressReporter:
    """Edits one message as the pipeline walks its steps (fixes B44)."""

    def __init__(self, ctx: Ctx, project: "ProjectRecord") -> None:
        self._ctx = ctx
        self._project = project
        self._message: Any = None
        self._lines: list[str] = []
        self._last_edit = 0.0
        self._title = ctx.t("deploy.started", name=html_escape(project.name))

    async def open(self) -> None:
        self._message = await self._ctx.svc.bot.send_message(
            self._ctx.chat_id, self._title
        )

    async def step(self, name: str, state: str = "run", detail: str = "") -> None:
        icon = {"run": "⏳", "ok": "✅", "fail": "❌", "skip": "⏭"}.get(state, "•")
        line = f"{icon} {html_escape(name)}"
        if detail:
            line += f" <i>— {html_escape(detail[:80])}</i>"
        #  Replace the line if this step is already listed (run -> ok).
        for i, existing in enumerate(self._lines):
            if existing.split(" ", 1)[-1].startswith(html_escape(name)):
                self._lines[i] = line
                break
        else:
            self._lines.append(line)
        await self._flush()

    async def _flush(self, *, force: bool = False) -> None:
        if self._message is None:
            return
        now = time.monotonic()
        if not force and now - self._last_edit < 1.2:
            return  # do not burn API quota on every micro-step
        self._last_edit = now
        body = self._title + "\n\n" + "\n".join(self._lines[-14:])
        with contextlib.suppress(Exception):
            await self._message.edit_text(body[:4096])

    async def finish(self, text: str, markup: Any = None) -> None:
        await self._flush(force=True)
        if self._message is None:
            await self._ctx.reply(text, markup)
            return
        with contextlib.suppress(Exception):
            await self._message.edit_text(text[:4096], reply_markup=markup)


def _after_deploy_kb(ctx: Ctx, project: "ProjectRecord", *, running: bool) -> Any:
    kb = ctx.kb()
    kb.row(
        kb.cell(ctx.t("project.logs"), Cb.L_VIEW, project.id),
        kb.cell(
            ctx.t("project.restart") if running else ctx.t("project.deploy"),
            Cb.D_RESTART if running else Cb.D_DEPLOY,
            project.id,
        ),
    )
    kb.row(kb.cell(ctx.t("common.back"), Cb.P_VIEW, project.id))
    return kb.build()


@deploy_router.callback_query(Action(Cb.D_DEPLOY))
async def cb_deploy(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), perm=Perm.PROJECT_DEPLOY)
    await ctx.busy()
    await _run_deploy(ctx, project)


@deploy_router.message(Command("deploy"))
async def cmd_deploy(message: Message, ctx: Ctx, command: Any, **_: Any) -> None:
    arg = (getattr(command, "args", "") or "").strip()
    project = await ctx.svc.projects.resolve(ctx.uid, arg) if arg else None
    if project is None:
        await _show_project_list(ctx, 1)
        return
    await _run_deploy(ctx, await ctx.project(project.id, perm=Perm.PROJECT_DEPLOY))


async def _run_deploy(ctx: Ctx, project: "ProjectRecord") -> None:
    svc = ctx.svc
    if not project.entrypoint:
        kb = ctx.kb()
        kb.row(kb.cell("🎯 Set entrypoint", Cb.P_SET_FIELD, project.id, "entrypoint"))
        kb.row(kb.cell(ctx.t("common.back"), Cb.P_VIEW, project.id))
        await ctx.show(Screen(ctx.t("deploy.no_entrypoint"), kb.build()))
        return

    await svc.quotas.check_deploy(ctx.uid)

    async with _operation(ctx, project, "deploy"):
        #  B43: the queue owns concurrency; we only observe.
        job = await svc.queue.submit(project.id, requested_by=ctx.uid)
        if job.position > 0:
            await ctx.reply(ctx.t("deploy.queued", position=job.position))

        reporter = ProgressReporter(ctx, project)
        await reporter.open()

        #  Take a pre-deploy snapshot when the project has code worth keeping.
        if project.deploys > 0 and project.config.get("snapshot_on_deploy", True):
            await reporter.step("Snapshot", "run")
            try:
                await svc.backups.create(
                    project, user_id=ctx.uid, kind=BACKUP_KIND_PRE_DEPLOY,
                    note="before deploy", enforce_quota=False,
                )
                await reporter.step("Snapshot", "ok")
            except BackupError as exc:
                await reporter.step("Snapshot", "skip", str(exc))

        outcome = await svc.deployer.run(
            project,
            on_step=lambda step, state, detail="": reporter.step(step, state, detail),
        )

        if outcome.ok:
            await svc.users.bump_deploys(ctx.uid)
            await svc.quotas.consume_deploy(ctx.uid)
            await ctx.audit("project.deploy", detail="ok", target=project.id)
            detail = outcome.summary()
            await reporter.finish(
                ctx.t(
                    "deploy.success",
                    name=html_escape(project.name),
                    elapsed=human_seconds(outcome.elapsed),
                    detail=html_escape(detail),
                ),
                _after_deploy_kb(ctx, project, running=True),
            )
            await svc.notifier.notify_project_owner(
                project, EVENT_DEPLOY_OK,
                f"deployed successfully in {human_seconds(outcome.elapsed)}.",
            )
        else:
            #  B45: never leave a phantom "running" status behind.
            await svc.projects.set_status(project.id, ProjectStatus.FAILED)
            await svc.projects.update_fields(
                project.id, last_error=outcome.error[:500]
            )
            await ctx.audit(
                "project.deploy", detail=f"failed at {outcome.failed_step}",
                target=project.id,
            )
            kb = ctx.kb()
            kb.row(
                kb.cell(ctx.t("project.logs"), Cb.L_VIEW, project.id),
                kb.cell("🔁 Retry", Cb.D_DEPLOY, project.id),
            )
            kb.row(kb.cell(ctx.t("common.back"), Cb.P_VIEW, project.id))
            body = ctx.t(
                "deploy.failed",
                name=html_escape(project.name),
                step=html_escape(outcome.failed_step or "?"),
            )
            if outcome.error:
                body += f"\n\n<pre>{html_escape(outcome.error[-1200:])}</pre>"
            await reporter.finish(body, kb.build())
            await svc.notifier.notify_project_owner(
                project, EVENT_DEPLOY_FAIL,
                f"deployment failed at <b>{html_escape(outcome.failed_step)}</b>.",
            )

        await svc.quotas.warn_if_near_limit(
            ctx.uid, notifier=svc.notifier, t=ctx.t
        )


@deploy_router.callback_query(Action(Cb.D_START))
async def cb_start(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), perm=Perm.PROJECT_DEPLOY)
    await ctx.busy()

    if await ctx.svc.processes.is_running(project.id):
        raise Abort(ctx.t("deploy.already_running", name=html_escape(project.name)))
    if not project.entrypoint:
        await _run_deploy(ctx, project)
        return
    if not project.venv_ready:
        #  Never started before: a plain start would fail on missing deps.
        await _run_deploy(ctx, project)
        return

    async with _operation(ctx, project, "start"):
        try:
            await ctx.svc.processes.start(project.id)
        except Exception as exc:  # noqa: BLE001
            await ctx.svc.projects.set_status(project.id, ProjectStatus.FAILED)
            raise Abort(f"❌ Could not start: {html_escape(str(exc)[:300])}") from exc
        await ctx.audit("project.start", target=project.id)
        await ctx.toast("▶️")
        await _show_project(ctx, project.id)


@deploy_router.callback_query(Action(Cb.D_STOP))
async def cb_stop(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), perm=Perm.PROJECT_DEPLOY)
    await ctx.busy()
    if not await ctx.svc.processes.is_running(project.id):
        raise Abort(ctx.t("deploy.not_running", name=html_escape(project.name)))

    async with _operation(ctx, project, "stop"):
        #  Suspend auto-heal first so the watchdog does not fight the user.
        ctx.svc.watchdog.suppress(project.id, seconds=120)
        await ctx.svc.processes.stop(project.id, reason=f"stopped by {ctx.uid}")
        await ctx.audit("project.stop", target=project.id)
        await ctx.svc.presenter.send(
            ctx.chat_id, ctx.uid,
            Screen(ctx.t("deploy.stopped", name=html_escape(project.name))),
        )
        await _show_project(ctx, project.id)


@deploy_router.callback_query(Action(Cb.D_RESTART))
async def cb_restart(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), perm=Perm.PROJECT_DEPLOY)
    await ctx.busy()

    async with _operation(ctx, project, "restart"):
        ctx.svc.watchdog.suppress(project.id, seconds=60)
        try:
            await ctx.svc.processes.restart(project.id, reason=f"user {ctx.uid}")
        except Exception as exc:  # noqa: BLE001
            await ctx.svc.projects.set_status(project.id, ProjectStatus.FAILED)
            raise Abort(f"❌ Restart failed: {html_escape(str(exc)[:300])}") from exc
        await ctx.svc.projects.reset_restarts(project.id)
        await ctx.audit("project.restart", target=project.id)
        await ctx.toast("♻️")
        await _show_project(ctx, project.id)


@deploy_router.callback_query(Action(Cb.D_CANCEL))
async def cb_cancel_deploy(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    project = await ctx.project(cb.int_arg(0), perm=Perm.PROJECT_DEPLOY)
    cancelled = await ctx.svc.queue.cancel_for_project(project.id)
    await ctx.toast("🛑 Cancelled" if cancelled else ctx.t("common.nothing_here"))
    await _show_project(ctx, project.id)


@deploy_router.message(Command("stopall"))
async def cmd_stop_all(message: Message, ctx: Ctx, **_: Any) -> None:
    projects = await ctx.svc.projects.list_for_user(ctx.uid, limit=500)
    stopped = 0
    for project in projects:
        if await ctx.svc.processes.is_running(project.id):
            ctx.svc.watchdog.suppress(project.id, seconds=120)
            with contextlib.suppress(Exception):
                await ctx.svc.processes.stop(project.id, reason="stopall")
                stopped += 1
    await ctx.audit("project.stopall", detail=str(stopped))
    await ctx.reply(f"⏹ Stopped <b>{stopped}</b> processes.")


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 51 — LOG VIEWER & LIVE FOLLOW
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B47  "live logs" spawned an unbounded background task per tap that kept
#         editing the message forever, even after the user navigated away.  The
#         follow sessions are now registered, capped, and expire on their own.
#    B48  log text was injected into HTML without escaping, so any log line
#         containing "<" broke the message and the viewer showed nothing.
#    B49  clearing logs truncated the file but left the in-memory ring, so the
#         old lines reappeared on the next refresh.
# ═══════════════════════════════════════════════════════════════════════════════

logs_router = Router(name="logs")

LOG_LINES_DEFAULT = 30
FOLLOW_TTL = 180.0
FOLLOW_INTERVAL = 3.0
FOLLOW_MAX_SESSIONS = 40


@dataclass(slots=True)
class FollowSession:
    user_id: int
    chat_id: int
    message_id: int
    project_id: int
    level: str
    task: asyncio.Task[None] | None = None
    started: float = field(default_factory=time.time)

    @property
    def key(self) -> tuple[int, int]:
        return (self.user_id, self.message_id)


class FollowRegistry:
    """Bounded set of live log tails (fixes B47)."""

    def __init__(self) -> None:
        self._sessions: dict[tuple[int, int], FollowSession] = {}

    def is_following(self, user_id: int, message_id: int) -> bool:
        return (int(user_id), int(message_id)) in self._sessions

    def add(self, session: FollowSession) -> bool:
        if len(self._sessions) >= FOLLOW_MAX_SESSIONS:
            oldest = min(self._sessions.values(), key=lambda s: s.started)
            self.stop(oldest.user_id, oldest.message_id)
        self._sessions[session.key] = session
        return True

    def stop(self, user_id: int, message_id: int) -> bool:
        session = self._sessions.pop((int(user_id), int(message_id)), None)
        if session and session.task:
            session.task.cancel()
        return session is not None

    def stop_all_for_user(self, user_id: int) -> int:
        keys = [k for k in self._sessions if k[0] == int(user_id)]
        for key in keys:
            self.stop(*key)
        return len(keys)

    def stop_all(self) -> int:
        count = len(self._sessions)
        for key in list(self._sessions):
            self.stop(*key)
        return count

    @property
    def count(self) -> int:
        return len(self._sessions)


FOLLOWS = FollowRegistry()


async def _log_screen(
    ctx: Ctx, project: "ProjectRecord", *, level: str, following: bool
) -> Screen:
    lines = await ctx.svc.logs.tail(
        project.id, lines=LOG_LINES_DEFAULT, level=None if level == "all" else level
    )
    #  render_log_view escapes every line (fixes B48).
    text = render_log_view(
        ctx.t, project, lines, following=following, limit=LOG_LINES_DEFAULT
    )
    if following:
        text += f"\n<i>updated {utcnow().strftime('%H:%M:%S')} UTC</i>"
    return Screen(text, kb_logs(ctx.t, ctx.user, project, following=following,
                                level=level))


@logs_router.callback_query(Action(Cb.L_VIEW))
async def cb_logs(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), writable=False)
    level = cb.arg(1, "all") or "all"
    following = FOLLOWS.is_following(ctx.uid, ctx.message_id)
    ctx.route(f"logs:{project.id}")
    await ctx.show(await _log_screen(ctx, project, level=level, following=following))


@logs_router.message(Command("logs"))
async def cmd_logs(message: Message, ctx: Ctx, command: Any, **_: Any) -> None:
    arg = (getattr(command, "args", "") or "").strip()
    project = await ctx.svc.projects.resolve(ctx.uid, arg) if arg else None
    if project is None:
        await _show_project_list(ctx, 1)
        return
    record = await ctx.project(project.id, writable=False)
    await ctx.show(await _log_screen(ctx, record, level="all", following=False))


@logs_router.callback_query(Action(Cb.L_FILTER))
async def cb_log_filter(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), writable=False)
    level = cb.arg(1, "all") or "all"
    if level not in {"all", "err", "out"}:
        level = "all"
    following = FOLLOWS.is_following(ctx.uid, ctx.message_id)
    await ctx.show(await _log_screen(ctx, project, level=level, following=following))


@logs_router.callback_query(Action(Cb.L_FOLLOW))
async def cb_log_follow(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), writable=False)
    want = cb.bool_arg(1, True)
    message_id = ctx.message_id

    if not want:
        FOLLOWS.stop(ctx.uid, message_id)
        await ctx.toast(ctx.t("logs.follow_off"))
        await ctx.show(await _log_screen(ctx, project, level="all", following=False))
        return

    session = FollowSession(
        user_id=ctx.uid, chat_id=ctx.chat_id, message_id=message_id,
        project_id=project.id, level="all",
    )

    async def _pump() -> None:
        """Edit the message every few seconds until TTL or cancellation."""
        try:
            while time.time() - session.started < FOLLOW_TTL:
                await asyncio.sleep(FOLLOW_INTERVAL)
                if not FOLLOWS.is_following(session.user_id, session.message_id):
                    return
                screen = await _log_screen(
                    ctx, project, level=session.level, following=True
                )
                state = ctx.svc.views.get(
                    session.user_id, session.message_id, session.chat_id
                )
                if state.fingerprint == screen.fingerprint:
                    continue  # nothing new: skip the edit (see B28)
                try:
                    await ctx.svc.bot.edit_message_text(
                        chat_id=session.chat_id,
                        message_id=session.message_id,
                        text=screen.text[:4096],
                        reply_markup=screen.markup,
                        disable_web_page_preview=True,
                    )
                    state.fingerprint = screen.fingerprint
                except Exception as exc:  # noqa: BLE001
                    if "not modified" not in str(exc).lower():
                        log.debug("follow edit stopped: %s", exc)
                        return
        except asyncio.CancelledError:
            raise
        finally:
            FOLLOWS.stop(session.user_id, session.message_id)
            with contextlib.suppress(Exception):
                screen = await _log_screen(
                    ctx, project, level=session.level, following=False
                )
                await ctx.svc.bot.edit_message_text(
                    chat_id=session.chat_id,
                    message_id=session.message_id,
                    text=screen.text[:4096],
                    reply_markup=screen.markup,
                    disable_web_page_preview=True,
                )

    session.task = asyncio.create_task(_pump(), name=f"follow:{project.id}:{ctx.uid}")
    FOLLOWS.add(session)
    await ctx.toast(ctx.t("logs.follow_on"))
    await ctx.show(await _log_screen(ctx, project, level="all", following=True))


@logs_router.callback_query(Action(Cb.L_CLEAR))
async def cb_log_clear_ask(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    project = await ctx.project(cb.int_arg(0))
    markup = kb_confirm(
        ctx.t, ctx.uid, Cb.L_CLEAR_OK, project.id,
        cancel_action=Cb.L_VIEW, cancel_args=(project.id,),
    )
    await ctx.show(
        Screen(f"⚠️ Clear all logs for <b>{html_escape(project.name)}</b>?", markup)
    )


@logs_router.callback_query(Action(Cb.L_CLEAR_OK))
async def cb_log_clear(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0))
    #  B49: wipe the ring buffer *and* the persisted file/rows together.
    await ctx.svc.logs.clear(project.id)
    await ctx.audit("logs.clear", target=project.id)
    await ctx.toast(ctx.t("logs.cleared"))
    await ctx.show(await _log_screen(ctx, project, level="all", following=False))


@logs_router.callback_query(Action(Cb.L_DOWNLOAD))
async def cb_log_download(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    project = await ctx.project(cb.int_arg(0), writable=False)
    await ctx.busy()
    path = await ctx.svc.logs.export(project.id)
    if path is None:
        raise Abort(ctx.t("logs.empty"))
    try:
        size = path.stat().st_size
        if size > CFG.max_send_bytes:
            raise Abort(
                f"The log file is {human_size(size)}, above the "
                f"{human_size(CFG.max_send_bytes)} send limit. It has been "
                f"rotated — try again after the next rotation."
            )
        await ctx.send_document(
            path,
            caption=f"📊 {project.name} — {human_size(size)}",
            filename=f"{slugify(project.name)}.log",
        )
    finally:
        with contextlib.suppress(OSError):
            path.unlink()


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 52 — ENVIRONMENT VARIABLE EDITOR
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B50  values were echoed back in full, so bot tokens sat in the chat history
#         (and in Telegram's cloud) forever.  Values are masked by default, the
#         reveal is a deliberate extra tap, and the user's own message carrying
#         a secret is deleted once consumed.
#    B51  .env import used split("=") and lost everything after a second "=",
#         mangling base64 and URL values.
#    B52  variables were written to a .env file inside the project, which then
#         got committed by git-linked projects.  They live in the DB and are
#         injected into the process environment at launch instead.
# ═══════════════════════════════════════════════════════════════════════════════

env_router = Router(name="env")

_SECRET_HINTS = ("token", "secret", "password", "passwd", "key", "api", "dsn",
                 "webhook", "private", "credential", "auth")


def _looks_secret(key: str) -> bool:
    lowered = key.lower()
    return any(hint in lowered for hint in _SECRET_HINTS)


@env_router.callback_query(Action(Cb.E_LIST))
async def cb_env_list(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0))
    await _show_env(ctx, project)


async def _show_env(ctx: Ctx, project: "ProjectRecord") -> None:
    pairs = await ctx.svc.projects.env_vars(project.id)
    ctx.route(f"env:{project.id}")
    await ctx.show(
        Screen(
            render_env_list(ctx.t, project, pairs),
            kb_env(ctx.t, ctx.user, project, list(pairs)),
        )
    )


@env_router.callback_query(Action(Cb.E_VIEW))
async def cb_env_view(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0))
    key = cb.arg(1)
    pairs = await ctx.svc.projects.env_vars(project.id)
    if key not in pairs:
        raise Abort(ctx.t("common.expired"))

    reveal = cb.bool_arg(2, False)
    value = pairs[key]
    shown = html_escape(value) if reveal else mask_secret(value)
    body = (
        f"🔑 <b>{html_escape(key)}</b>\n\n"
        f"<code>{shown}</code>\n\n"
        f"<i>{len(value)} characters</i>"
    )
    kb = ctx.kb()
    if not reveal and _looks_secret(key):
        kb.row(kb.cell("👁 Reveal", Cb.E_VIEW, project.id, key, 1))
    elif reveal:
        kb.row(kb.cell("🙈 Hide", Cb.E_VIEW, project.id, key, 0))
    kb.row(
        kb.cell(ctx.t("common.edit"), Cb.E_ADD, project.id, key),
        kb.cell(ctx.t("common.delete"), Cb.E_DEL, project.id, key),
    )
    kb.row(kb.cell(ctx.t("common.back"), Cb.E_LIST, project.id))
    await ctx.show(Screen(body, kb.build()))


@env_router.callback_query(Action(Cb.E_ADD))
async def cb_env_add(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0))
    preset = cb.arg(1)

    if preset:
        #  Editing an existing key: skip straight to the value prompt.
        session = ctx.svc.forms.open(
            ctx.uid, ctx.chat_id, Flow.ENV_VALUE, project_id=project.id,
            origin_message_id=ctx.message_id, key=preset,
        )
        session.prompt_message_id = ctx.message_id
        kb = ctx.kb()
        kb.row(kb.cell(ctx.t("common.cancel"), Cb.E_LIST, project.id))
        await ctx.show(
            Screen(ctx.t("env.ask_value", key=html_escape(preset)), kb.build())
        )
        return

    ctx.svc.forms.open(
        ctx.uid, ctx.chat_id, Flow.ENV_KEY, project_id=project.id,
        origin_message_id=ctx.message_id,
    )
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.E_LIST, project.id))
    await ctx.show(Screen(ctx.t("env.ask_key"), kb.build()))


@env_router.message(InFlow(Flow.ENV_KEY), F.text)
async def on_env_key(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    project = await ctx.project(session.project_id)
    try:
        key = session.validate(message.text or "")
    except ValidationError as exc:
        if ctx.svc.forms.fail(session):
            await ctx.reply(ctx.t("common.cancelled"))
            return
        await ctx.reply(ctx.t("env.key_invalid") + f"\n<i>{html_escape(str(exc))}</i>")
        return

    ctx.svc.forms.advance(session, Flow.ENV_VALUE, key=key)
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.E_LIST, project.id))
    await ctx.reply(ctx.t("env.ask_value", key=html_escape(key)), kb.build())


@env_router.message(InFlow(Flow.ENV_VALUE), F.text)
async def on_env_value(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    project = await ctx.project(session.project_id)
    key = str(session.data.get("key") or "")
    if not key:
        ctx.svc.forms.close(ctx.uid, ctx.chat_id)
        raise Abort(ctx.t("common.expired"))

    try:
        value = session.validate(message.text or "")
    except ValidationError as exc:
        await ctx.reply(ctx.t("err.invalid_input", hint=html_escape(str(exc))))
        return

    await ctx.svc.projects.set_env(project.id, key, value)
    ctx.svc.forms.close(ctx.uid, ctx.chat_id)

    #  B50: remove the message that contained the raw secret.
    if _looks_secret(key):
        with contextlib.suppress(Exception):
            await message.delete()

    await ctx.audit("env.set", detail=key, target=project.id)
    await ctx.svc.presenter.send(
        ctx.chat_id, ctx.uid, Screen(ctx.t("env.saved", key=html_escape(key)))
    )
    if await ctx.svc.processes.is_running(project.id):
        kb = ctx.kb()
        kb.row(
            kb.cell(ctx.t("project.restart"), Cb.D_RESTART, project.id),
            kb.cell(ctx.t("common.back"), Cb.E_LIST, project.id),
        )
        await ctx.svc.presenter.send(
            ctx.chat_id, ctx.uid,
            Screen(
                "♻️ Variables are read at launch — restart to apply the change.",
                kb.build(),
            ),
        )
    else:
        await _show_env(ctx, project)


@env_router.callback_query(Action(Cb.E_DEL))
async def cb_env_delete(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0))
    key = cb.arg(1)
    confirmed = cb.bool_arg(2, False)
    if not confirmed:
        markup = kb_confirm(
            ctx.t, ctx.uid, Cb.E_DEL, project.id, key, 1,
            cancel_action=Cb.E_VIEW, cancel_args=(project.id, key),
        )
        await ctx.show(
            Screen(f"⚠️ Remove <code>{html_escape(key)}</code>?", markup)
        )
        return
    await ctx.svc.projects.delete_env(project.id, key)
    await ctx.audit("env.delete", detail=key, target=project.id)
    await ctx.toast(ctx.t("env.deleted", key=key))
    await _show_env(ctx, project)


@env_router.callback_query(Action(Cb.E_IMPORT))
async def cb_env_import(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0))
    ctx.svc.forms.open(
        ctx.uid, ctx.chat_id, Flow.ENV_IMPORT, project_id=project.id,
        origin_message_id=ctx.message_id,
    )
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.E_LIST, project.id))
    body = (
        "📥 Send a <code>.env</code> file, or paste the lines directly:\n\n"
        "<pre>KEY=value\nOTHER_KEY=another value</pre>\n"
        "Lines starting with <code>#</code> are ignored."
    )
    await ctx.show(Screen(body, kb.build()))


def parse_env_text(text: str) -> tuple[dict[str, str], list[str]]:
    """Parse .env content.  Splits on the *first* '=' only (fixes B51)."""
    pairs: dict[str, str] = {}
    bad: list[str] = []
    for raw in str(text or "").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.lower().startswith("export "):
            line = line[7:].lstrip()
        if "=" not in line:
            bad.append(line[:40])
            continue
        key, _, value = line.partition("=")  # B51
        key = key.strip().upper()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        if not _ENV_KEY_RE.match(key):
            bad.append(key[:40])
            continue
        pairs[key] = value[:4000]
    return pairs, bad


@env_router.message(InFlow(Flow.ENV_IMPORT), F.text | F.document)
async def on_env_import(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    project = await ctx.project(session.project_id)

    if getattr(message, "document", None):
        if int(getattr(message.document, "file_size", 0) or 0) > 256 * 1024:
            raise Abort("That file is too large to be a .env file.")
        path = await ctx.svc.uploads.download(message.document)
        try:
            text = await asyncio.to_thread(
                path.read_text, "utf-8", "replace"
            )
        finally:
            with contextlib.suppress(OSError):
                shutil.rmtree(path.parent, ignore_errors=True)
    else:
        text = message.text or ""

    pairs, bad = parse_env_text(text)
    if not pairs:
        raise Abort("No usable <code>KEY=value</code> lines were found.")

    for key, value in pairs.items():
        await ctx.svc.projects.set_env(project.id, key, value)

    ctx.svc.forms.close(ctx.uid, ctx.chat_id)
    with contextlib.suppress(Exception):
        await message.delete()  # the import almost certainly held secrets

    await ctx.audit("env.import", detail=f"{len(pairs)} keys", target=project.id)
    body = ctx.t("env.imported", count=len(pairs))
    if bad:
        body += (
            f"\n⚠️ Skipped {len(bad)} unparsable line(s): "
            f"<code>{html_escape(', '.join(bad[:5]))}</code>"
        )
    await ctx.svc.presenter.send(ctx.chat_id, ctx.uid, Screen(body))
    await _show_env(ctx, project)


@env_router.callback_query(Action(Cb.E_EXPORT))
async def cb_env_export(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0))
    pairs = await ctx.svc.projects.env_vars(project.id)
    if not pairs:
        raise Abort(ctx.t("env.empty"))
    await ctx.busy()

    #  B52: the export is a throwaway temp file, never written into the project.
    tmp = Path(CFG.tmp_dir) / f"env-{project.id}-{uuid.uuid4().hex[:6]}.env"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    lines = [f"# {project.name} — exported {utcnow().strftime('%Y-%m-%d %H:%M')} UTC"]
    lines += [f"{k}={pairs[k]}" for k in sorted(pairs)]
    await asyncio.to_thread(tmp.write_text, "\n".join(lines) + "\n", "utf-8")
    try:
        await ctx.send_document(
            tmp,
            caption="🔐 Contains secrets — delete this message when done.",
            filename=".env",
        )
        await ctx.audit("env.export", detail=f"{len(pairs)} keys", target=project.id)
    finally:
        with contextlib.suppress(OSError):
            tmp.unlink()


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 53 — SNAPSHOT SCREENS
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B53  restore ran with no confirmation at all — a single mis-tap wiped the
#         live code.  Restore is now a two-step confirm and always takes a
#         safety snapshot first (see Section 35).
#    B54  the snapshot list showed rows whose archive file had been deleted from
#         disk, and restoring them failed with a traceback.
# ═══════════════════════════════════════════════════════════════════════════════

backup_router = Router(name="backups")

BACKUPS_PER_PAGE = 6


@backup_router.callback_query(Action(Cb.B_LIST))
async def cb_backup_list(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), writable=False)
    await _show_backups(ctx, project, cb.int_arg(1, 1))


async def _show_backups(ctx: Ctx, project: "ProjectRecord", page: int) -> None:
    total = await ctx.svc.backups.count_for_project(project.id)
    page = clamp_page(page, total, BACKUPS_PER_PAGE)
    records = await ctx.svc.backups.list_for_project(
        project.id, limit=BACKUPS_PER_PAGE, offset=(page - 1) * BACKUPS_PER_PAGE
    )
    pages = max(1, math.ceil(total / BACKUPS_PER_PAGE))
    text = render_backup_list(ctx.t, project, records, total=total)
    markup = kb_backups(
        ctx.t, ctx.user, project, records, page=page, pages=pages
    )
    ctx.route(f"backups:{project.id}:{page}")
    await ctx.show(Screen(text, markup))


@backup_router.callback_query(Action(Cb.B_NEW))
async def cb_backup_new(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), perm=Perm.BACKUP_CREATE)
    await ctx.busy(key="backup.creating")

    async with _operation(ctx, project, "backup"):
        notice = await ctx.svc.bot.send_message(
            ctx.chat_id, ctx.t("backup.creating")
        )
        try:
            record = await ctx.svc.backups.create(
                project, user_id=ctx.uid, kind=BACKUP_KIND_MANUAL
            )
        finally:
            with contextlib.suppress(Exception):
                await notice.delete()
        await ctx.audit("backup.create", detail=str(record.id), target=project.id)
        await ctx.svc.presenter.send(
            ctx.chat_id, ctx.uid,
            Screen(
                ctx.t(
                    "backup.created",
                    size=human_size(record.size),
                    files=record.file_count,
                )
            ),
        )
        await _show_backups(ctx, project, 1)


@backup_router.callback_query(Action(Cb.B_VIEW))
async def cb_backup_view(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    record = await ctx.svc.backups.get(cb.int_arg(0))
    if record is None:
        raise Abort(ctx.t("common.expired"))
    project = await ctx.project(record.project_id, writable=False)

    #  B54: tell the truth about archives that vanished from disk.
    exists = ctx.svc.backups.path_of(record).is_file()
    body = (
        f"{record.label}\n\n"
        f"Project: <b>{html_escape(project.name)}</b>\n"
        f"Created: {record.age}\n"
        f"Size: <code>{human_size(record.size)}</code>\n"
        f"Files: <b>{record.file_count}</b>\n"
        f"Checksum: <code>{record.short_hash}</code>"
    )
    if record.note:
        body += f"\nNote: <i>{html_escape(record.note)}</i>"
    if not exists:
        body += "\n\n❌ <b>The archive file is missing from disk.</b>"

    kb = ctx.kb()
    if exists:
        kb.row(
            kb.cell("↩️ Restore", Cb.B_RESTORE, record.id),
            kb.cell("🔍 Verify", Cb.B_VERIFY, record.id),
        )
        if record.size <= CFG.max_send_bytes:
            kb.row(kb.cell(ctx.t("common.download"), Cb.B_VERIFY, record.id, 1))
    kb.row(kb.cell(ctx.t("common.delete"), Cb.B_DEL, record.id))
    kb.row(kb.cell(ctx.t("common.back"), Cb.B_LIST, project.id, 1))
    await ctx.show(Screen(body, kb.build()))


@backup_router.callback_query(Action(Cb.B_VERIFY))
async def cb_backup_verify(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    record = await ctx.svc.backups.get(cb.int_arg(0))
    if record is None:
        raise Abort(ctx.t("common.expired"))
    project = await ctx.project(record.project_id, writable=False)
    download = cb.bool_arg(1, False)
    await ctx.busy()

    ok, reason = await ctx.svc.backups.verify(record)
    if download and ok:
        await ctx.send_document(
            ctx.svc.backups.path_of(record),
            caption=f"💾 {project.name} — {record.age}",
            filename=record.filename,
        )
        return

    text = (
        ctx.t("backup.verify_ok", size=human_size(record.size))
        if ok
        else ctx.t("backup.verify_bad", reason=html_escape(reason))
    )
    await ctx.toast(text, alert=not ok)


@backup_router.callback_query(Action(Cb.B_RESTORE))
async def cb_backup_restore_ask(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    record = await ctx.svc.backups.get(cb.int_arg(0))
    if record is None:
        raise Abort(ctx.t("common.expired"))
    project = await ctx.project(record.project_id, perm=Perm.BACKUP_RESTORE)
    #  B53: explicit confirmation, always.
    markup = kb_confirm(
        ctx.t, ctx.uid, Cb.B_RESTORE_OK, record.id,
        cancel_action=Cb.B_VIEW, cancel_args=(record.id,),
    )
    body = ctx.t("backup.restore_confirm", age=record.age)
    body += (
        f"\n\nProject: <b>{html_escape(project.name)}</b>\n"
        f"Snapshot: {record.label} · {human_size(record.size)} · "
        f"{record.file_count} files"
    )
    await ctx.show(Screen(body, markup))


@backup_router.callback_query(Action(Cb.B_RESTORE_OK))
async def cb_backup_restore(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    record = await ctx.svc.backups.get(cb.int_arg(0))
    if record is None:
        raise Abort(ctx.t("common.expired"))
    project = await ctx.project(record.project_id, perm=Perm.BACKUP_RESTORE)
    await ctx.busy()

    async with _operation(ctx, project, "restore"):
        ctx.svc.watchdog.suppress(project.id, seconds=180)
        notice = await ctx.svc.bot.send_message(
            ctx.chat_id, "↩️ Restoring — the process will be stopped briefly…"
        )
        try:
            detail = await ctx.svc.backups.restore(project, record)
        finally:
            with contextlib.suppress(Exception):
                await notice.delete()
        await ctx.audit("backup.restore", detail=str(record.id), target=project.id)
        await ctx.svc.presenter.send(
            ctx.chat_id, ctx.uid,
            Screen(ctx.t("backup.restored", detail=html_escape(detail))),
        )
        await _show_project(ctx, project.id)


@backup_router.callback_query(Action(Cb.B_DEL))
async def cb_backup_delete(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    record = await ctx.svc.backups.get(cb.int_arg(0))
    if record is None:
        raise Abort(ctx.t("common.expired"))
    project = await ctx.project(record.project_id)
    confirmed = cb.bool_arg(1, False)
    if not confirmed:
        markup = kb_confirm(
            ctx.t, ctx.uid, Cb.B_DEL, record.id, 1,
            cancel_action=Cb.B_VIEW, cancel_args=(record.id,),
        )
        await ctx.show(
            Screen(f"⚠️ Delete this snapshot from {record.age}?", markup)
        )
        return
    await ctx.svc.backups.delete(record)
    await ctx.audit("backup.delete", detail=str(record.id), target=project.id)
    await ctx.toast(ctx.t("backup.deleted"))
    await _show_backups(ctx, project, 1)


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 54 — GIT SCREENS
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B55  the token the user typed stayed in chat history and was echoed back in
#         the confirmation message.  The prompt message and the user's message
#         are both deleted, and the token is stored encrypted (see Section 38).
#    B56  linking a repo to a non-empty project silently clobbered files; now
#         the user is warned and a snapshot is taken first.
# ═══════════════════════════════════════════════════════════════════════════════

git_router = Router(name="git")


@git_router.callback_query(Action(Cb.G_VIEW))
async def cb_git_view(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0))
    await _show_git(ctx, project)


async def _show_git(ctx: Ctx, project: "ProjectRecord") -> None:
    remote = str(project.config.get("git_url") or "")
    kb = ctx.kb()
    head = ctx.t("git.title", name=html_escape(project.name))

    if not remote:
        kb.row(kb.cell("🔗 Link a repository", Cb.G_LINK, project.id))
        kb.row(kb.cell(ctx.t("common.back"), Cb.P_VIEW, project.id))
        ctx.route(f"git:{project.id}")
        await ctx.show(Screen(f"{head}\n\n{ctx.t('git.not_linked')}", kb.build()))
        return

    try:
        info = GitService.parse_url(remote)
        display = info.display
    except GitError:
        display = remote

    body = [head, "", f"📦 <b>{html_escape(display)}</b>"]
    if project.config.get("git_branch"):
        body.append(f"🌿 Tracking: <code>"
                    f"{html_escape(str(project.config['git_branch']))}</code>")
    if project.config.get("git_token_set"):
        body.append("🔐 Access token: stored")

    if await ctx.svc.git.is_repo(project.path):
        body.append("")
        body.append(await ctx.svc.git.status(project.path))
        commits = await ctx.svc.git.recent_commits(project.path, 5)
        if commits:
            body.append("")
            body.append("<b>Recent commits</b>")
            body += [f"<code>{html_escape(c)}</code>" for c in commits]
    else:
        body.append("\n<i>Not cloned yet — pull to fetch the code.</i>")

    kb.row(
        kb.cell(ctx.t("git.sync"), Cb.G_SYNC, project.id),
        kb.cell(ctx.t("common.refresh"), Cb.G_VIEW, project.id),
    )
    kb.row(kb.cell(ctx.t("git.unlink"), Cb.G_UNLINK, project.id))
    kb.row(kb.cell(ctx.t("common.back"), Cb.P_VIEW, project.id))
    ctx.route(f"git:{project.id}")
    await ctx.show(Screen("\n".join(body)[:4000], kb.build()))


@git_router.callback_query(Action(Cb.G_LINK))
async def cb_git_link(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), perm=Perm.GIT_USE)
    ctx.svc.forms.open(
        ctx.uid, ctx.chat_id, Flow.GIT_URL, project_id=project.id,
        origin_message_id=ctx.message_id,
    )
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.P_VIEW, project.id))
    body = ctx.t("git.ask_url")
    #  B56: warn before we are in a position to overwrite anything.
    size, files = await ctx.svc.files.disk_usage(project.path)
    if files > 0:
        body += (
            f"\n\n⚠️ This project already contains {files} file(s) "
            f"({human_size(size)}). A snapshot will be taken before cloning."
        )
    await ctx.show(Screen(body, kb.build()))


@git_router.message(InFlow(Flow.GIT_URL), F.text)
async def on_git_url(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    project = await ctx.project(session.project_id)
    try:
        url = session.validate(message.text or "")
    except (ValidationError, GitError) as exc:
        if ctx.svc.forms.fail(session):
            await ctx.reply(ctx.t("common.cancelled"))
            return
        await ctx.reply(f"{ctx.t('git.invalid_url')}\n<i>{html_escape(str(exc))}</i>")
        return

    ctx.svc.forms.advance(session, Flow.GIT_BRANCH, url=url)
    kb = ctx.kb()
    kb.row(
        kb.cell(ctx.t("common.skip"), Cb.CONFIRM, "gitbranch", project.id),
        kb.cell(ctx.t("common.cancel"), Cb.P_VIEW, project.id),
    )
    await ctx.reply(ctx.t("git.ask_branch"), kb.build())


@git_router.message(InFlow(Flow.GIT_BRANCH), F.text)
async def on_git_branch(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    project = await ctx.project(session.project_id)
    try:
        branch = session.validate(message.text or "")
    except ValidationError as exc:
        await ctx.reply(ctx.t("err.invalid_input", hint=html_escape(str(exc))))
        return
    await _ask_git_token(ctx, session, project, branch=branch)


@git_router.callback_query(Action(Cb.CONFIRM))
async def cb_confirm_generic(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    """Skip buttons inside the git wizard route through here."""
    kind = cb.arg(0)
    session = ctx.svc.forms.get(ctx.uid, ctx.chat_id)
    if kind == "gitbranch" and session:
        project = await ctx.project(cb.int_arg(1))
        await _ask_git_token(ctx, session, project, branch="")
        return
    if kind == "gittoken" and session:
        project = await ctx.project(cb.int_arg(1))
        await _finish_git_link(ctx, session, project, token="")
        return
    await ctx.toast(ctx.t("common.expired"))


async def _ask_git_token(
    ctx: Ctx, session: FormSession, project: "ProjectRecord", *, branch: str
) -> None:
    ctx.svc.forms.advance(session, Flow.GIT_TOKEN, branch=branch)
    kb = ctx.kb()
    kb.row(
        kb.cell(ctx.t("common.skip"), Cb.CONFIRM, "gittoken", project.id),
        kb.cell(ctx.t("common.cancel"), Cb.P_VIEW, project.id),
    )
    await ctx.reply(ctx.t("git.ask_token"), kb.build())


@git_router.message(InFlow(Flow.GIT_TOKEN), F.text)
async def on_git_token(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    project = await ctx.project(session.project_id)
    token = clean_input(message.text or "", max_len=200)
    #  B55: the raw token must not survive in the chat.
    with contextlib.suppress(Exception):
        await message.delete()
    await _finish_git_link(ctx, session, project, token=token)


async def _finish_git_link(
    ctx: Ctx, session: FormSession, project: "ProjectRecord", *, token: str
) -> None:
    url = str(session.data.get("url") or "")
    branch = str(session.data.get("branch") or "")
    if not url:
        ctx.svc.forms.close(ctx.uid, ctx.chat_id)
        raise Abort(ctx.t("common.expired"))

    info = GitService.parse_url(url)
    ctx.svc.forms.close(ctx.uid, ctx.chat_id)

    config: dict[str, Any] = {"git_url": info.url, "git_branch": branch}
    if token:
        await ctx.svc.projects.set_secret(project.id, "git_token", token)
        config["git_token_set"] = True
    await ctx.svc.projects.merge_config(project.id, config)
    await ctx.audit("git.link", detail=info.display, target=project.id)

    await ctx.svc.presenter.send(
        ctx.chat_id, ctx.uid,
        Screen(ctx.t("git.linked", repo=html_escape(info.display))),
    )
    await _run_git_sync(ctx, await ctx.project(project.id), initial=True)


@git_router.callback_query(Action(Cb.G_SYNC))
async def cb_git_sync(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), perm=Perm.GIT_USE)
    await ctx.busy()
    await _run_git_sync(ctx, project)


async def _run_git_sync(
    ctx: Ctx, project: "ProjectRecord", *, initial: bool = False
) -> None:
    async with _operation(ctx, project, "git"):
        token = await ctx.svc.projects.get_secret(project.id, "git_token") or ""
        notice = await ctx.svc.bot.send_message(
            ctx.chat_id,
            ctx.t("git.cloning", repo="…") if initial else ctx.t("git.pulling"),
        )

        #  B56: snapshot before we let git touch existing files.
        if initial:
            size, files = await ctx.svc.files.disk_usage(project.path)
            if files > 0:
                with contextlib.suppress(BackupError):
                    await ctx.svc.backups.create(
                        project, user_id=ctx.uid, kind=BACKUP_KIND_MANUAL,
                        note="before git clone", enforce_quota=False,
                    )

        try:
            result = await ctx.svc.git.sync_project(project, token=token)
        finally:
            with contextlib.suppress(Exception):
                await notice.delete()

        await ctx.audit("git.sync", target=project.id)

        entry = await asyncio.to_thread(
            UploadService.detect_entrypoint, project.path
        )
        if entry and not project.entrypoint:
            await ctx.svc.projects.update_fields(project.id, entrypoint=entry)
            result += f"\n🎯 Entrypoint: <code>{html_escape(entry)}</code>"

        kb = ctx.kb()
        kb.row(
            kb.cell(ctx.t("project.deploy"), Cb.D_DEPLOY, project.id),
            kb.cell(ctx.t("project.files"), Cb.F_BROWSE, project.id, ""),
        )
        kb.row(kb.cell(ctx.t("common.back"), Cb.G_VIEW, project.id))
        await ctx.svc.presenter.send(ctx.chat_id, ctx.uid, Screen(result, kb.build()))


@git_router.callback_query(Action(Cb.G_UNLINK))
async def cb_git_unlink(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    project = await ctx.project(cb.int_arg(0), perm=Perm.GIT_USE)
    confirmed = cb.bool_arg(1, False)
    if not confirmed:
        markup = kb_confirm(
            ctx.t, ctx.uid, Cb.G_UNLINK, project.id, 1,
            cancel_action=Cb.G_VIEW, cancel_args=(project.id,), danger=False,
        )
        await ctx.show(
            Screen(
                "🔌 Unlink the repository?\n\n"
                "<i>Your files stay exactly as they are; only the remote link "
                "and stored token are removed.</i>",
                markup,
            )
        )
        return
    await ctx.svc.projects.merge_config(
        project.id,
        {"git_url": "", "git_branch": "", "git_token_set": False, "git_commit": ""},
    )
    await ctx.svc.projects.delete_secret(project.id, "git_token")
    await ctx.audit("git.unlink", target=project.id)
    await ctx.toast(ctx.t("git.unlinked"))
    await _show_git(ctx, await ctx.project(project.id))


# ══ END OF CHUNK ══
# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 55 — SETTINGS & PREFERENCES UI
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B57  changing the language edited the message with the *old* translator, so
#         the user had to tap twice before the UI switched.  The bound
#         translator is rebuilt immediately after the write.
#    B58  the timezone field accepted any string and was later fed to
#         ZoneInfo() during notification rendering, crashing the scheduler.
#         Validation happens at input time (Section 44).
# ═══════════════════════════════════════════════════════════════════════════════

settings_router = Router(name="settings")


@settings_router.message(Command("settings", "prefs"))
async def cmd_settings(message: Message, ctx: Ctx, **_: Any) -> None:
    await _show_settings(ctx)


@settings_router.callback_query(Action(Cb.S_MENU))
async def cb_settings(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    await _show_settings(ctx)


async def _show_settings(ctx: Ctx) -> None:
    prefs = await ctx.svc.prefs.all(ctx.uid)
    lang = LANGUAGES.get(str(prefs.get("language", DEFAULT_LANG)))
    lines = [
        ctx.t("settings.title"),
        "",
        f"🌐 {ctx.t('settings.language')}: <b>{lang.native if lang else '—'}</b>"
        f" <i>({ctx.svc.i18n.coverage(ctx.t.lang):.0f}% translated)</i>",
        f"🕒 {ctx.t('settings.timezone')}: <code>"
        f"{html_escape(str(prefs.get('timezone', 'UTC')))}</code>",
        f"🎨 {ctx.t('settings.theme')}: <code>"
        f"{html_escape(str(prefs.get('theme', 'auto')))}</code>",
        "",
        f"🕓 Local time: <b>{local_time_str(str(prefs.get('timezone', 'UTC')))}</b>",
    ]
    ctx.route("settings")
    await ctx.show(Screen("\n".join(lines), kb_settings(ctx.t, ctx.uid, prefs)))


@settings_router.callback_query(Action(Cb.S_LANG))
async def cb_language_menu(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    current = await ctx.svc.prefs.get(ctx.uid, "language") or DEFAULT_LANG
    body = "🌐 <b>Choose a language</b>\n\n<i>Missing strings fall back to English.</i>"
    await ctx.show(Screen(body, kb_language(ctx.t, ctx.uid, str(current))))


@settings_router.callback_query(Action(Cb.S_LANG_SET))
async def cb_language_set(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    code = Translator.normalise(cb.arg(0))
    await ctx.svc.prefs.set(ctx.uid, "language", code)
    #  B57: swap the translator before rendering the next screen.
    ctx.t = ctx.svc.i18n.bind(code)
    ctx.user = await ctx.svc.users.get_or_owner(ctx.uid)
    spec = LANGUAGES.get(code)
    await ctx.toast(ctx.t("settings.language_set", lang=spec.native if spec else code))
    await _show_settings(ctx)


@settings_router.callback_query(Action(Cb.S_TOGGLE))
async def cb_pref_toggle(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    key = cb.arg(0)
    if key not in PREF_INDEX:
        raise Abort(ctx.t("common.expired"))
    value = await ctx.svc.prefs.toggle(ctx.uid, key)
    await ctx.toast("🔔" if value else "🔕")
    await _show_settings(ctx)


@settings_router.callback_query(Action(Cb.S_CYCLE))
async def cb_pref_cycle(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    key = cb.arg(0)
    if key not in PREF_INDEX:
        raise Abort(ctx.t("common.expired"))
    value = await ctx.svc.prefs.cycle(ctx.uid, key)
    await ctx.toast(str(value))
    await _show_settings(ctx)


@settings_router.callback_query(Action(Cb.S_TZ))
async def cb_timezone_ask(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    ctx.svc.forms.open(
        ctx.uid, ctx.chat_id, Flow.SETTINGS_TZ, origin_message_id=ctx.message_id
    )
    kb = ctx.kb()
    kb.grid(
        [kb.cell(zone, Cb.S_TZ, zone) for zone in CFG.common_timezones[:8]],
        per_row=2,
    )
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.S_MENU))
    await ctx.show(Screen(ctx.t("settings.ask_timezone"), kb.build()))


@settings_router.message(InFlow(Flow.SETTINGS_TZ), F.text)
async def on_timezone(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    try:
        zone = session.validate(message.text or "")  # B58: validated here
    except ValidationError as exc:
        await ctx.reply(ctx.t("err.invalid_input", hint=html_escape(str(exc))))
        return
    await ctx.svc.prefs.set(ctx.uid, "timezone", zone)
    ctx.svc.forms.close(ctx.uid, ctx.chat_id)
    await ctx.reply(
        f"{ctx.t('settings.saved')}\n🕓 {local_time_str(zone)}"
    )
    await _show_settings(ctx)


@settings_router.callback_query(Action(Cb.S_RESET))
async def cb_pref_reset(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    if not cb.bool_arg(0, False):
        markup = kb_confirm(
            ctx.t, ctx.uid, Cb.S_RESET, 1,
            cancel_action=Cb.S_MENU, danger=False,
        )
        await ctx.show(Screen(f"⚠️ {ctx.t('settings.reset')}?", markup))
        return
    await ctx.svc.prefs.reset(ctx.uid)
    ctx.t = ctx.svc.i18n.bind(await ctx.svc.prefs.language(ctx.uid))
    await ctx.toast(ctx.t("settings.reset_done"))
    await _show_settings(ctx)


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 56 — ADMIN PANEL
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B59  /promote and /ban were guarded by `if user_id == OWNER_ID` inline in
#         each handler, and two of them were missing the check entirely.  Every
#         handler here goes through ctx.require_admin()/require_owner().
#    B60  an admin could demote or ban the owner (and themselves), locking the
#         instance out of administration.
#    B61  the broadcast ran inside the callback handler, so Telegram's 60-second
#         timeout killed it half-way through the user list.  It runs as a
#         tracked background task with progress edits.
# ═══════════════════════════════════════════════════════════════════════════════

admin_router = Router(name="admin")

USERS_PER_PAGE = 8
AUDIT_PER_PAGE = 10


@admin_router.message(Command("admin"))
async def cmd_admin(message: Message, ctx: Ctx, **_: Any) -> None:
    ctx.require_admin()
    await _show_admin(ctx)


@admin_router.callback_query(Action(Cb.A_MENU))
async def cb_admin(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    ctx.require_admin()
    await _show_admin(ctx)


async def _show_admin(ctx: Ctx) -> None:
    svc = ctx.svc
    stats = await svc.users.stats()
    projects = await svc.projects.stats()
    running = len(await svc.projects.list_running())
    lines = [
        ctx.t("admin.title"),
        "",
        f"👥 Users: <b>{stats.get('total', 0)}</b> "
        f"(🟢 {stats.get('active_7d', 0)} active · "
        f"⭐️ {stats.get('premium', 0)} premium · "
        f"🚫 {stats.get('banned', 0)} banned)",
        f"📦 Projects: <b>{projects.get('total', 0)}</b> "
        f"(▶️ {running} running · 🔴 {projects.get('failed', 0)} failed)",
        f"💾 Disk: <b>{human_size(projects.get('bytes', 0))}</b>",
        f"⏱ Uptime: <b>{human_seconds(svc.uptime)}</b>",
    ]
    if svc.maintenance:
        lines.append("\n🛠 <b>Maintenance mode is ON</b>")
    ctx.route("admin")
    await ctx.show(Screen("\n".join(lines), kb_admin_menu(ctx.t, ctx.user)))


# ── user management ──────────────────────────────────────────────────────────

@admin_router.callback_query(Action(Cb.A_USERS))
async def cb_admin_users(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    ctx.require_admin()
    await _show_users(ctx, cb.int_arg(0, 1), cb.arg(1))


async def _show_users(ctx: Ctx, page: int, needle: str = "") -> None:
    records = (
        await ctx.svc.users.search(needle, limit=200)
        if needle
        else await ctx.svc.users.list_users(limit=500)
    )
    pageset = paginate(records, page, USERS_PER_PAGE)
    lines = [f"👥 <b>Users</b> — {pageset.total}"]
    if needle:
        lines.append(f"<i>filter: {html_escape(needle)}</i>")
    lines.append("")
    for record in pageset.items:
        lines.append(
            f"{record.role.badge} <b>{html_escape(record.display_name)}</b> "
            f"<code>#{record.id}</code> · {human_delta(record.last_seen)}"
        )

    kb = ctx.kb()
    kb.grid(
        [
            kb.cell(f"{u.role.badge} {u.display_name}"[:32], Cb.A_USER, u.id)
            for u in pageset.items
        ],
        per_row=2,
    )
    kb.pager(ctx.t, Cb.A_USERS, pageset.page, pageset.pages, needle)
    kb.row(
        kb.cell("🔎 Find user", Cb.A_USER, 0),
        kb.cell(ctx.t("common.refresh"), Cb.A_USERS, pageset.page, needle),
    )
    kb.row(kb.cell(ctx.t("common.back"), Cb.A_MENU))
    ctx.route(f"admin:users:{pageset.page}")
    await ctx.show(Screen("\n".join(lines), kb.build()))


@admin_router.callback_query(Action(Cb.A_USER))
async def cb_admin_user(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    ctx.require_admin()
    target_id = cb.int_arg(0)
    if target_id == 0:
        ctx.svc.forms.open(
            ctx.uid, ctx.chat_id, Flow.ADMIN_USER_LOOKUP,
            origin_message_id=ctx.message_id,
        )
        kb = ctx.kb()
        kb.row(kb.cell(ctx.t("common.cancel"), Cb.A_USERS, 1))
        await ctx.show(
            Screen("🔎 Send a user id, @username or part of a name.", kb.build())
        )
        return
    await _show_user_card(ctx, target_id)


@admin_router.message(InFlow(Flow.ADMIN_USER_LOOKUP), F.text)
async def on_user_lookup(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    ctx.require_admin()
    needle = clean_input(message.text or "", max_len=64)
    ctx.svc.forms.close(ctx.uid, ctx.chat_id)
    if needle.lstrip("-").isdigit():
        record = await ctx.svc.users.get(int(needle))
        if record:
            await _show_user_card(ctx, record.id)
            return
    await _show_users(ctx, 1, needle)


async def _show_user_card(ctx: Ctx, target_id: int) -> None:
    record = await ctx.svc.users.get(target_id)
    if record is None:
        raise Abort("No such user.")
    snapshot = await ctx.svc.quotas.snapshot(record.id)
    projects = await ctx.svc.projects.count_for_user(record.id)
    body = ctx.t(
        "admin.user_card",
        badge=record.role.badge,
        name=html_escape(record.display_name),
        id=record.id,
        handle=html_escape(record.handle or ""),
        role=record.role.label,
        projects=projects,
        limit=record.project_limit,
        storage=human_size(snapshot.storage_used),
        joined=human_delta(record.created_at),
        seen=human_delta(record.last_seen),
        warnings=record.warnings,
    )
    if not record.reachable:
        body += "\n\n🔇 <i>The bot is blocked by this user.</i>"

    kb = ctx.kb()
    #  B60: the owner is untouchable, and nobody may act on themselves.
    protected = record.is_owner or record.id == ctx.uid
    if not protected and ctx.user.has(Perm.USER_SET_ROLE):
        kb.row(
            kb.cell(ctx.t("admin.promote"), Cb.A_ROLE, record.id, "up"),
            kb.cell(ctx.t("admin.demote"), Cb.A_ROLE, record.id, "down"),
        )
        kb.row(
            kb.cell(
                ctx.t("admin.unban") if record.role is Role.BANNED
                else ctx.t("admin.ban"),
                Cb.A_UNBAN if record.role is Role.BANNED else Cb.A_BAN,
                record.id,
            ),
            kb.cell("📊 Quotas", Cb.A_QUOTA, record.id),
        )
    kb.row(
        kb.cell("📦 Their projects", Cb.A_USER, record.id, "projects"),
        kb.cell(ctx.t("common.refresh"), Cb.A_USER, record.id),
    )
    kb.row(kb.cell(ctx.t("common.back"), Cb.A_USERS, 1))

    if cb_arg_is_projects(ctx):
        pass  # handled below by the dedicated branch
    ctx.route(f"admin:user:{record.id}")
    await ctx.show(Screen(body, kb.build()))


def cb_arg_is_projects(ctx: Ctx) -> bool:
    return bool(ctx.cb and ctx.cb.arg(1) == "projects")


@admin_router.callback_query(Action(Cb.A_ROLE))
async def cb_admin_role(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    ctx.require(Perm.USER_SET_ROLE)
    record = await ctx.svc.users.get(cb.int_arg(0))
    if record is None:
        raise Abort("No such user.")
    if record.is_owner or record.id == ctx.uid:
        raise Denied()  # B60

    direction = cb.arg(1)
    if direction == "up":
        updated = await ctx.svc.users.promote(record.id, by=ctx.uid)
    else:
        updated = await ctx.svc.users.demote(record.id, by=ctx.uid)

    await ctx.audit("user.role", detail=updated.role.value, target=record.id)
    await ctx.toast(
        ctx.t(
            "admin.role_changed",
            name=updated.display_name,
            role=updated.role.label,
        )
    )
    with contextlib.suppress(Exception):
        await ctx.svc.notifier.notify(
            record.id, EVENT_ADMIN,
            f"Your role is now <b>{updated.role.label}</b>.", force=True,
        )
    await _show_user_card(ctx, record.id)


@admin_router.callback_query(Action(Cb.A_BAN, Cb.A_UNBAN))
async def cb_admin_ban(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    ctx.require(Perm.USER_BAN)
    record = await ctx.svc.users.get(cb.int_arg(0))
    if record is None:
        raise Abort("No such user.")
    if record.is_owner or record.id == ctx.uid:
        raise Denied()

    if cb.action == Cb.A_UNBAN:
        await ctx.svc.users.unban(record.id)
        await ctx.audit("user.unban", target=record.id)
        await ctx.toast(ctx.t("admin.unbanned", name=record.display_name))
        await _show_user_card(ctx, record.id)
        return

    if not cb.bool_arg(1, False):
        markup = kb_confirm(
            ctx.t, ctx.uid, Cb.A_BAN, record.id, 1,
            cancel_action=Cb.A_USER, cancel_args=(record.id,),
        )
        await ctx.show(
            Screen(
                f"⚠️ Ban <b>{html_escape(record.display_name)}</b>?\n\n"
                f"<i>Their processes will be stopped. Projects are kept.</i>",
                markup,
            )
        )
        return

    await ctx.svc.users.ban(record.id, by=ctx.uid)
    stopped = 0
    for project in await ctx.svc.projects.list_for_user(record.id, limit=500):
        if await ctx.svc.processes.is_running(project.id):
            ctx.svc.watchdog.suppress(project.id, seconds=86400)
            with contextlib.suppress(Exception):
                await ctx.svc.processes.stop(project.id, reason="owner banned")
                stopped += 1
    await ctx.audit("user.ban", detail=f"{stopped} stopped", target=record.id)
    await ctx.toast(ctx.t("admin.banned", name=record.display_name))
    await _show_user_card(ctx, record.id)


@admin_router.callback_query(Action(Cb.A_QUOTA))
async def cb_admin_quota(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    ctx.require(Perm.USER_SET_QUOTA)
    record = await ctx.svc.users.get(cb.int_arg(0))
    if record is None:
        raise Abort("No such user.")
    field = cb.arg(1)

    if field == "projects":
        delta = cb.int_arg(2, 0)
        limit = max(0, record.max_projects + delta)
        await ctx.svc.users.set_max_projects(record.id, limit)
        await ctx.audit("user.quota", detail=f"projects={limit}", target=record.id)
        record = await ctx.svc.users.get(record.id)  # refresh
    elif field == "premium":
        days = cb.int_arg(2, 30)
        await ctx.svc.users.grant_premium(record.id, days=days, by=ctx.uid)
        await ctx.audit("user.premium", detail=f"+{days}d", target=record.id)
        with contextlib.suppress(Exception):
            await ctx.svc.notifier.notify(
                record.id, EVENT_ADMIN,
                f"⭐️ Premium activated for {days} days.", force=True,
            )
        record = await ctx.svc.users.get(record.id)

    snapshot = await ctx.svc.quotas.snapshot(record.id)
    body = (
        f"📊 <b>{html_escape(record.display_name)}</b> — limits\n\n"
        f"{snapshot.render()}\n\n"
        f"Project cap: <b>{record.max_projects}</b>"
    )
    kb = ctx.kb()
    kb.row(
        kb.cell("➖ project", Cb.A_QUOTA, record.id, "projects", -1),
        kb.cell("➕ project", Cb.A_QUOTA, record.id, "projects", 1),
    )
    kb.row(
        kb.cell("⭐️ +30d premium", Cb.A_QUOTA, record.id, "premium", 30),
        kb.cell("⭐️ +365d", Cb.A_QUOTA, record.id, "premium", 365),
    )
    kb.row(kb.cell(ctx.t("common.back"), Cb.A_USER, record.id))
    await ctx.show(Screen(body, kb.build()))


# ── broadcast ────────────────────────────────────────────────────────────────

_BROADCASTS: dict[int, asyncio.Task[None]] = {}


@admin_router.callback_query(Action(Cb.A_BCAST))
async def cb_broadcast_ask(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    ctx.require(Perm.BROADCAST)
    ctx.svc.forms.open(
        ctx.uid, ctx.chat_id, Flow.ADMIN_BROADCAST, origin_message_id=ctx.message_id
    )
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.A_MENU))
    await ctx.show(Screen(ctx.t("admin.ask_broadcast"), kb.build()))


@admin_router.message(InFlow(Flow.ADMIN_BROADCAST), F.text)
async def on_broadcast_text(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    ctx.require(Perm.BROADCAST)
    try:
        text = session.validate(message.text or "")
    except ValidationError as exc:
        await ctx.reply(ctx.t("err.invalid_input", hint=html_escape(str(exc))))
        return
    session.data["text"] = text
    ctx.svc.forms.advance(session, Flow.ADMIN_BROADCAST, text=text)

    count = len(await ctx.svc.users.notifiable_ids())
    kb = ctx.kb()
    kb.row(
        kb.cell("📣 All users", Cb.A_BCAST_OK, "all"),
        kb.cell("🟢 Active", Cb.A_BCAST_OK, "active"),
    )
    kb.row(
        kb.cell("⭐️ Premium", Cb.A_BCAST_OK, "premium"),
        kb.cell("🛡 Admins", Cb.A_BCAST_OK, "admins"),
    )
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.A_MENU))
    await ctx.reply(
        f"<b>Preview</b>\n\n{text}\n\n"
        f"{ctx.t('admin.broadcast_confirm', count=count)}",
        kb.build(),
    )


@admin_router.callback_query(Action(Cb.A_BCAST_OK))
async def cb_broadcast_send(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    ctx.require(Perm.BROADCAST)
    session = ctx.svc.forms.get(ctx.uid, ctx.chat_id)
    text = str(session.data.get("text") or "") if session else ""
    if not text:
        raise Abort(ctx.t("common.expired"))
    if ctx.uid in _BROADCASTS and not _BROADCASTS[ctx.uid].done():
        raise Abort("A broadcast is already running.")

    audience = cb.arg(0, "all") or "all"
    ctx.svc.forms.close(ctx.uid, ctx.chat_id)
    await ctx.busy()

    tracker = await ctx.svc.bot.send_message(ctx.chat_id, "📣 Starting broadcast…")
    svc = ctx.svc
    admin_id = ctx.uid

    async def _progress(report: BroadcastReport) -> None:
        with contextlib.suppress(Exception):
            await tracker.edit_text(
                f"📣 Sending… <b>{report.sent}</b>/{report.total}\n"
                f"blocked {report.blocked} · failed {report.failed}"
            )

    async def _run() -> None:
        #  B61: never inside the handler's lifetime.
        try:
            report = await svc.notifier.broadcast(
                text, audience=audience, progress=_progress
            )
            with contextlib.suppress(Exception):
                await tracker.edit_text(report.render())
            await audit_log(
                svc, actor=admin_id, action="broadcast",
                detail=f"{audience}: {report.sent}/{report.total}",
            )
        except asyncio.CancelledError:
            with contextlib.suppress(Exception):
                await tracker.edit_text("🛑 Broadcast cancelled.")
            raise
        except Exception as exc:  # noqa: BLE001
            log.exception("broadcast failed")
            with contextlib.suppress(Exception):
                await tracker.edit_text(f"❌ Broadcast failed: {html_escape(str(exc))}")

    _BROADCASTS[ctx.uid] = asyncio.create_task(_run(), name=f"broadcast:{ctx.uid}")
    await _show_admin(ctx)


# ── system health & jobs ─────────────────────────────────────────────────────

@admin_router.callback_query(Action(Cb.A_SYSTEM))
async def cb_admin_system(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    ctx.require_admin()
    svc = ctx.svc
    probe = await svc.watchdog.host_snapshot()
    db_size = await svc.db.size_bytes()
    lines = [
        "🖥 <b>System</b>",
        "",
        f"CPU: <b>{probe.get('cpu', 0):.0f}%</b> · "
        f"Load: <code>{probe.get('load', '—')}</code>",
        f"RAM: <b>{human_size(probe.get('mem_used', 0))}</b> / "
        f"{human_size(probe.get('mem_total', 0))}",
        f"Disk: <b>{human_size(probe.get('disk_used', 0))}</b> / "
        f"{human_size(probe.get('disk_total', 0))}",
        "",
        f"🗄 Database: <b>{human_size(db_size)}</b>",
        f"▶️ Managed processes: <b>{svc.processes.count}</b>",
        f"🕒 Deploy queue: <b>{svc.queue.depth}</b> waiting",
        f"📡 Live log tails: <b>{FOLLOWS.count}</b>",
        f"📝 Open forms: <b>{svc.forms.active}</b>",
        f"🗂 Cached views: <b>{len(svc.views)}</b>",
        f"🎟 Callback vault: <b>{len(VAULT)}</b>",
        f"⏱ Uptime: <b>{human_seconds(svc.uptime)}</b>",
        f"🐍 Python {platform.python_version()} on {platform.system()}",
    ]
    kb = ctx.kb()
    kb.row(
        kb.cell(
            "🛠 Maintenance: " + ("ON" if svc.maintenance else "OFF"),
            Cb.A_SYSTEM, "maint",
        ),
        kb.cell(ctx.t("common.refresh"), Cb.A_SYSTEM),
    )
    if ctx.cb and ctx.cb.arg(0) == "maint" and ctx.user.is_owner:
        svc.maintenance = not svc.maintenance
        await ctx.audit("system.maintenance", detail=str(svc.maintenance))
    kb.row(kb.cell(ctx.t("common.back"), Cb.A_MENU))
    await ctx.show(Screen("\n".join(lines), kb.build()))


@admin_router.callback_query(Action(Cb.A_JOBS))
async def cb_admin_jobs(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    ctx.require_admin()
    kb = ctx.kb()
    for task in ctx.svc.scheduler.tasks:
        kb.row(
            kb.cell(f"▶️ {task.name}"[:24], Cb.A_JOB_RUN, task.name),
            kb.cell("🟢" if task.enabled else "⚪️", Cb.A_JOB_TOGGLE, task.name),
        )
    kb.row(kb.cell(ctx.t("common.back"), Cb.A_MENU))
    await ctx.show(Screen(ctx.svc.scheduler.render(), kb.build()))


@admin_router.callback_query(Action(Cb.A_JOB_RUN, Cb.A_JOB_TOGGLE))
async def cb_admin_job_action(
    query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any
) -> None:
    ctx.require_owner()
    name = cb.arg(0)
    try:
        if cb.action == Cb.A_JOB_RUN:
            await ctx.busy()
            result = await ctx.svc.scheduler.trigger(name)
        else:
            enabled = ctx.svc.scheduler.toggle(name)
            result = f"{name} is now {'enabled' if enabled else 'disabled'}"
    except KeyError:
        raise Abort("No such job.") from None
    await ctx.audit("scheduler", detail=f"{cb.action} {name}")
    await ctx.toast(result[:180])
    await cb_admin_jobs(query, ctx)


@admin_router.callback_query(Action(Cb.A_AUDIT))
async def cb_admin_audit(query: CallbackQuery, ctx: Ctx, cb: Callback, **_: Any) -> None:
    ctx.require_owner()
    page = cb.int_arg(0, 1)
    total = await ctx.svc.db.fetchone("SELECT COUNT(*) AS n FROM audit_log")
    count = int(total["n"]) if total else 0
    page = clamp_page(page, count, AUDIT_PER_PAGE)
    rows = await ctx.svc.db.fetchall(
        "SELECT * FROM audit_log ORDER BY id DESC LIMIT ? OFFSET ?",
        (AUDIT_PER_PAGE, (page - 1) * AUDIT_PER_PAGE),
    )
    lines = [f"📜 <b>Audit log</b> — {count} entries", ""]
    for row in rows:
        lines.append(
            f"<code>{human_delta(row['created_at'])}</code> · "
            f"<b>{html_escape(str(row['action']))}</b> · "
            f"actor <code>{row['actor_id']}</code>"
            + (f" → <code>{html_escape(str(row['target']))}</code>"
               if row["target"] else "")
        )
        if row["detail"]:
            lines.append(f"   <i>{html_escape(str(row['detail'])[:120])}</i>")
    kb = ctx.kb()
    kb.pager(ctx.t, Cb.A_AUDIT, page, max(1, math.ceil(count / AUDIT_PER_PAGE)))
    kb.row(kb.cell(ctx.t("common.back"), Cb.A_MENU))
    await ctx.show(Screen("\n".join(lines)[:4000], kb.build()))


# ── owner-only text commands ─────────────────────────────────────────────────

@admin_router.message(Command("sql"))
async def cmd_sql(message: Message, ctx: Ctx, command: Any, **_: Any) -> None:
    """Read-only query console for the owner."""
    ctx.require_owner()
    query_text = (getattr(command, "args", "") or "").strip()
    if not query_text:
        await ctx.reply("Usage: <code>/sql SELECT … </code> (read-only)")
        return
    if not re.match(r"^\s*(SELECT|PRAGMA|EXPLAIN|WITH)\b", query_text, re.I):
        raise Abort("Only SELECT/PRAGMA/EXPLAIN statements are allowed.")
    rows = await ctx.svc.db.fetchall(query_text)
    if not rows:
        await ctx.reply("<i>No rows.</i>")
        return
    out = [" | ".join(str(k) for k in rows[0].keys())]
    out += [" | ".join(str(v)[:40] for v in dict(r).values()) for r in rows[:30]]
    await ctx.audit("sql", detail=query_text[:200])
    await ctx.reply(f"<pre>{html_escape(chr(10).join(out))[:3800]}</pre>")


@admin_router.message(Command("maintenance"))
async def cmd_maintenance(message: Message, ctx: Ctx, command: Any, **_: Any) -> None:
    ctx.require_owner()
    note = (getattr(command, "args", "") or "").strip()
    ctx.svc.maintenance = not ctx.svc.maintenance
    ctx.svc.maintenance_note = note[:300]
    await ctx.audit("system.maintenance", detail=str(ctx.svc.maintenance))
    await ctx.reply(
        f"🛠 Maintenance mode is now "
        f"<b>{'ON' if ctx.svc.maintenance else 'OFF'}</b>."
    )


@admin_router.message(Command("announce"))
async def cmd_announce(message: Message, ctx: Ctx, command: Any, **_: Any) -> None:
    ctx.require(Perm.BROADCAST)
    text = (getattr(command, "args", "") or "").strip()
    if not text:
        await ctx.reply("Usage: <code>/announce your message</code>")
        return
    report = await ctx.svc.notifier.broadcast(text, audience="all")
    await ctx.audit("broadcast", detail=f"cli: {report.sent}/{report.total}")
    await ctx.reply(report.render())


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 57 — FALLBACK HANDLERS & GLOBAL ERROR HOOK
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B62  any text that was not a command fell through to a handler that echoed
#         it back, so the bot parroted every stray message in a group.
#    B63  errors raised outside a handler (during polling, or inside a filter)
#         had no handler at all and killed the polling loop.
# ═══════════════════════════════════════════════════════════════════════════════

fallback_router = Router(name="fallback")


@fallback_router.message(AnyFlow(), F.text)
async def on_unexpected_flow_input(
    message: Message, ctx: Ctx, session: FormSession, **_: Any
) -> None:
    """A form is open but this message did not match its expected type."""
    prompt = PROMPTS.get(session.flow)
    hint = ctx.t(prompt.text_key) if prompt else ctx.t("common.expired")
    kb = ctx.kb()
    kb.row(kb.cell(ctx.t("common.cancel"), Cb.CANCEL))
    await ctx.reply(hint, kb.build())


@fallback_router.message(F.text.startswith("/"))
async def on_unknown_command(message: Message, ctx: Ctx, **_: Any) -> None:
    kb = ctx.kb()
    kb.row(
        kb.cell(ctx.t("menu.title"), Cb.HOME),
        kb.cell(ctx.t("menu.help"), Cb.HELP),
    )
    await ctx.reply(
        "🤔 I don't know that command. Try /menu or /help.", kb.build()
    )


@fallback_router.message(F.text)
async def on_free_text(message: Message, ctx: Ctx, **_: Any) -> None:
    """B62: offer navigation instead of echoing."""
    text = (message.text or "").strip()
    if len(text) <= 40:
        match = await ctx.svc.projects.resolve(ctx.uid, text)
        if match is not None:
            await _show_project(ctx, match.id)
            return
    await ctx.show(await _menu_screen(ctx))


@fallback_router.callback_query()
async def on_unknown_callback(query: CallbackQuery, ctx: Ctx, **_: Any) -> None:
    await ctx.toast(ctx.t("common.expired"), alert=True)
    with contextlib.suppress(Exception):
        await ctx.show(await _menu_screen(ctx))


async def on_global_error(event: Any, svc: Services) -> bool:
    """Dispatcher-level hook: nothing escapes to the polling loop (B63)."""
    ref = uuid.uuid4().hex[:8]
    exception = getattr(event, "exception", event)
    log.exception("dispatcher error [ref=%s]: %s", ref, exception)
    with contextlib.suppress(Exception):
        await svc.notifier.notify_owner(
            f"Dispatcher error <code>{ref}</code>\n"
            f"<code>{html_escape(type(exception).__name__)}: "
            f"{html_escape(str(exception)[:400])}</code>"
        )
    return True


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 58 — ADDENDA TO EARLIER SECTIONS
# ═══════════════════════════════════════════════════════════════════════════════
#  Small helpers referenced from chunks 6–9 that belong logically to their own
#  sections but are collected here so the file stays in one linear read.
# ═══════════════════════════════════════════════════════════════════════════════

_NOISE_PARTS = frozenset(
    {"__pycache__", ".venv", "venv", "node_modules", ".git", ".mypy_cache",
     ".pytest_cache", "site-packages", "dist-info", ".tox"}
)


def _fs_is_noise(rel: str | os.PathLike[str]) -> bool:
    """True for paths that should never appear in a picker (Section 36)."""
    return any(part in _NOISE_PARTS for part in Path(rel).parts)


#  Attach as a static method so the call sites in Section 48 read naturally.
FileService._is_noise = staticmethod(_fs_is_noise)  # type: ignore[attr-defined]


def _fernet() -> Any:
    """Lazily build the symmetric cipher used for per-project secrets."""
    global _CIPHER
    if _CIPHER is not None:
        return _CIPHER
    try:
        from cryptography.fernet import Fernet  # type: ignore
    except ImportError:
        log.warning(
            "cryptography is not installed — project secrets will be stored "
            "obfuscated rather than encrypted. Install it for real protection."
        )
        _CIPHER = _XorCipher(CFG.secret_key)
        return _CIPHER
    digest = hashlib.sha256(CFG.secret_key.encode("utf-8")).digest()
    _CIPHER = Fernet(base64.urlsafe_b64encode(digest))
    return _CIPHER


_CIPHER: Any = None


class _XorCipher:
    """Fallback obfuscation.  Not cryptography; clearly labelled as such."""

    def __init__(self, key: str) -> None:
        self._key = hashlib.sha256(key.encode("utf-8")).digest()

    def encrypt(self, data: bytes) -> bytes:
        out = bytes(b ^ self._key[i % len(self._key)] for i, b in enumerate(data))
        return b"xor:" + base64.urlsafe_b64encode(out)

    def decrypt(self, token: bytes) -> bytes:
        raw = base64.urlsafe_b64decode(token[4:] if token.startswith(b"xor:") else token)
        return bytes(b ^ self._key[i % len(self._key)] for i, b in enumerate(raw))


async def _project_set_secret(
    self: "ProjectRepository", project_id: int, name: str, value: str
) -> None:
    """Store an encrypted per-project secret (Section 14 addendum)."""
    blob = _fernet().encrypt(str(value).encode("utf-8"))
    await self._db.execute(
        """
        INSERT INTO project_secrets (project_id, name, blob, updated_at)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(project_id, name) DO UPDATE SET
            blob = excluded.blob, updated_at = excluded.updated_at
        """,
        (int(project_id), str(name)[:64], blob, utcnow().isoformat()),
    )


async def _project_get_secret(
    self: "ProjectRepository", project_id: int, name: str
) -> str | None:
    row = await self._db.fetchone(
        "SELECT blob FROM project_secrets WHERE project_id = ? AND name = ?",
        (int(project_id), str(name)[:64]),
    )
    if not row:
        return None
    try:
        return _fernet().decrypt(row["blob"]).decode("utf-8")
    except Exception:  # noqa: BLE001 - a rotated key must not break the bot
        log.warning("could not decrypt secret %s for project %s", name, project_id)
        return None


async def _project_delete_secret(
    self: "ProjectRepository", project_id: int, name: str
) -> None:
    await self._db.execute(
        "DELETE FROM project_secrets WHERE project_id = ? AND name = ?",
        (int(project_id), str(name)[:64]),
    )


ProjectRepository.set_secret = _project_set_secret        # type: ignore[attr-defined]
ProjectRepository.get_secret = _project_get_secret        # type: ignore[attr-defined]
ProjectRepository.delete_secret = _project_delete_secret  # type: ignore[attr-defined]


def local_time_str(tz: str) -> str:
    """Render 'HH:MM (Zone)' for a preference string, never raising."""
    try:
        zone = ZoneInfo(tz)
        now = datetime.now(zone)
        return f"{now:%H:%M} ({tz})"
    except Exception:  # noqa: BLE001
        match = re.match(r"^UTC([+-])(\d{1,2})(?::(\d{2}))?$", str(tz or ""), re.I)
        if match:
            sign = 1 if match.group(1) == "+" else -1
            offset = timedelta(
                hours=int(match.group(2)), minutes=int(match.group(3) or 0)
            )
            now = utcnow() + sign * offset
            return f"{now:%H:%M} ({tz})"
        return f"{utcnow():%H:%M} (UTC)"


def in_quiet_hours(tz: str | None, start: int = 23, end: int = 7) -> bool:
    """True when the user's local hour falls inside the quiet window."""
    try:
        hour = datetime.now(ZoneInfo(str(tz or "UTC"))).hour
    except Exception:  # noqa: BLE001
        hour = utcnow().hour
    return hour >= start or hour < end if start > end else start <= hour < end


def shell_safe_ref(ref: str) -> str:
    """Reject anything that is not a plausible git ref (Section 38 helper)."""
    cleaned = str(ref or "").strip()
    if not re.match(r"^[A-Za-z0-9._/-]{1,100}$", cleaned):
        raise GitError("Invalid branch or tag name.")
    return cleaned


def human_seconds(seconds: float | int | None) -> str:
    total = int(max(0, seconds or 0))
    if total < 60:
        return f"{total}s"
    if total < 3600:
        return f"{total // 60}m {total % 60}s"
    if total < 86400:
        return f"{total // 3600}h {(total % 3600) // 60}m"
    return f"{total // 86400}d {(total % 86400) // 3600}h"


def human_delta_ts(stamp: float | int | None) -> str:
    if not stamp:
        return "never"
    delta = time.time() - float(stamp)
    if delta < 0:
        return "just now"
    return f"{human_seconds(delta)} ago"


def sanitize_filename(name: str) -> str:
    """Strip directories and dangerous characters from a user-supplied name."""
    base = os.path.basename(str(name or "").replace("\\", "/")).strip()
    base = re.sub(r"[\x00-\x1f<>:\"|?*]", "", base)
    base = base.strip(". ")
    if base in {"", ".", ".."} or base.lower() in {"con", "prn", "aux", "nul"}:
        return ""
    return base[:120]


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 59 — CONFIGURATION REFERENCE
# ═══════════════════════════════════════════════════════════════════════════════
#  Consolidated list of every setting the ten chunks reference, so Section 2's
#  Config dataclass can be verified in one place.  Values are read from the
#  environment with these defaults; paths are created at startup.
# ═══════════════════════════════════════════════════════════════════════════════

CONFIG_SCHEMA: dict[str, tuple[Any, str]] = {
    # identity & auth
    "bot_token": ("", "Telegram bot token (required)"),
    "owner_id": (0, "Telegram id of the instance owner (required)"),
    "secret_key": ("", "Key used to encrypt project secrets"),
    # paths
    "data_dir": ("./data", "Root for all persistent state"),
    "projects_dir": ("./data/projects", "One directory per project"),
    "backups_dir": ("./data/backups", "Snapshot archives, keyed by project id"),
    "logs_dir": ("./data/logs", "Captured process output"),
    "tmp_dir": ("./data/tmp", "Scratch space for uploads and exports"),
    "db_path": ("./data/maint.db", "SQLite database file"),
    # limits — uploads & files
    "max_upload_bytes": (50 * 1024 * 1024, "Largest single upload"),
    "max_extract_bytes": (500 * 1024 * 1024, "Uncompressed archive ceiling"),
    "max_send_bytes": (50 * 1024 * 1024, "Largest document we will send"),
    "max_editable_bytes": (256 * 1024, "Largest file the editor opens"),
    "max_editable_chars": (16000, "Characters accepted when saving via chat"),
    "max_grep_bytes": (2 * 1024 * 1024, "Per-file cap for the search tool"),
    "backup_max_member_bytes": (200 * 1024 * 1024, "Skip larger snapshot members"),
    # limits — quotas
    "default_max_projects": (3, "Project cap for a standard user"),
    "premium_max_projects": (15, "Project cap for premium users"),
    "default_storage_bytes": (256 * 1024 * 1024, "Storage per standard user"),
    "premium_storage_bytes": (2 * 1024 * 1024 * 1024, "Storage per premium user"),
    "default_daily_deploys": (20, "Deploys per day, standard"),
    "premium_daily_deploys": (200, "Deploys per day, premium"),
    # runtime
    "python_runtimes": (("python3", "python3.11", "python3.12"), "Selectable runtimes"),
    "deploy_workers": (2, "Concurrent deployments"),
    "deploy_timeout": (900, "Hard limit for one deployment"),
    "pip_timeout": (600, "Dependency install timeout"),
    "process_start_grace": (5.0, "Seconds before a launch is declared healthy"),
    "process_stop_grace": (10.0, "SIGTERM grace before SIGKILL"),
    "port_range": ((8100, 8999), "Ports handed out to web projects"),
    # watchdog
    "watchdog_interval": (30, "Seconds between liveness sweeps"),
    "max_auto_restarts": (5, "Auto-heal attempts before giving up"),
    "restart_backoff_base": (5.0, "Exponential backoff seed, seconds"),
    "cpu_alert_percent": (90.0, "Sustained CPU that triggers a warning"),
    "mem_alert_bytes": (512 * 1024 * 1024, "RSS that triggers a warning"),
    # logs
    "log_ring_lines": (500, "In-memory tail per project"),
    "log_rotate_bytes": (5 * 1024 * 1024, "Rotate a log file above this size"),
    "log_retention_days": (14, "Delete rotated logs older than this"),
    "log_level": ("INFO", "Root logger level"),
    # backups
    "backup_keep_per_project": (5, "Snapshots retained by the pruner"),
    "auto_backup_interval_hours": (24, "Spacing for scheduled snapshots"),
    # git
    "git_binary": ("git", "Path to the git executable"),
    "git_host_allowlist": (True, "Restrict clones to known forges"),
    "git_clone_timeout": (300, "Clone timeout, seconds"),
    "git_pull_timeout": (180, "Pull timeout, seconds"),
    # notifications
    "notify_concurrency": (8, "Parallel outbound sends"),
    "notify_delay": (0.05, "Pause between admin notifications"),
    "broadcast_delay": (0.06, "Pause between broadcast messages"),
    # misc
    "common_timezones": (
        ("UTC", "Asia/Kolkata", "Europe/London", "Europe/Moscow",
         "America/New_York", "America/Sao_Paulo", "Asia/Dubai", "Asia/Tokyo"),
        "Quick-pick zones in settings",
    ),
    "drop_pending_updates": (True, "Discard updates queued while offline"),
}


def validate_config(cfg: Any) -> list[str]:
    """Return a list of fatal configuration problems (empty means OK)."""
    problems: list[str] = []
    if not getattr(cfg, "bot_token", ""):
        problems.append("BOT_TOKEN is not set.")
    elif ":" not in str(cfg.bot_token):
        problems.append("BOT_TOKEN does not look like a Telegram token.")
    if not safe_int(getattr(cfg, "owner_id", 0), 0):
        problems.append("OWNER_ID is not set.")
    if not getattr(cfg, "secret_key", ""):
        problems.append(
            "SECRET_KEY is not set — project secrets could not be encrypted."
        )
    for name in ("data_dir", "projects_dir", "backups_dir", "logs_dir", "tmp_dir"):
        path = Path(getattr(cfg, name, "") or "")
        try:
            path.mkdir(parents=True, exist_ok=True)
            probe = path / ".write-test"
            probe.write_text("ok", "utf-8")
            probe.unlink()
        except OSError as exc:
            problems.append(f"{name} ({path}) is not writable: {exc}")
    low, high = getattr(cfg, "port_range", (0, 0))
    if not (0 < int(low) < int(high) < 65536):
        problems.append("PORT_RANGE is invalid.")
    return problems


def describe_config(cfg: Any) -> str:
    """Human-readable startup banner; secrets are never printed."""
    redacted = {"bot_token", "secret_key"}
    lines = ["Configuration:"]
    for key in sorted(CONFIG_SCHEMA):
        value = getattr(cfg, key, None)
        if key in redacted:
            value = "***set***" if value else "***MISSING***"
        lines.append(f"  {key:<28} = {value}")
    return "\n".join(lines)


# ═══════════════════════════════════════════════════════════════════════════════
#  SECTION 60 — BOOTSTRAP, WIRING & ENTRYPOINT
# ═══════════════════════════════════════════════════════════════════════════════
#  Legacy bugs fixed here:
#    B64  the old file called asyncio.run(main()) but created the Bot object at
#         import time, so the aiohttp session was bound to a dead event loop on
#         any restart-in-process.  Everything is constructed inside build().
#    B65  SIGTERM killed the parent instantly, orphaning every managed child
#         process and leaving projects marked "running" in the database.
#         shutdown() stops children first, then flushes state.
#    B66  projects that were running before a restart were never resumed, yet
#         still showed as running.  resume_projects() reconciles reality.
#    B67  two instances could run against the same data directory and fight
#         over processes and ports.  A pidfile lock prevents that.
# ═══════════════════════════════════════════════════════════════════════════════

_SERVICES: Services | None = None


def services() -> Services:
    """Accessor handed to the middleware so wiring order stays flexible."""
    if _SERVICES is None:  # pragma: no cover - defensive
        raise RuntimeError("services are not initialised yet")
    return _SERVICES


class InstanceLock:
    """Cooperative single-instance guard via a pidfile (fixes B67)."""

    def __init__(self, path: Path) -> None:
        self._path = path
        self._acquired = False

    def acquire(self) -> None:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        if self._path.exists():
            with contextlib.suppress(ValueError, OSError):
                other = int(self._path.read_text("utf-8").strip() or 0)
                if other and other != os.getpid() and pid_alive(other):
                    raise SystemExit(
                        f"Another instance is already running (pid {other}). "
                        f"Stop it first, or remove {self._path} if it is stale."
                    )
            with contextlib.suppress(OSError):
                self._path.unlink()
        self._path.write_text(str(os.getpid()), "utf-8")
        self._acquired = True

    def release(self) -> None:
        if self._acquired:
            with contextlib.suppress(OSError):
                self._path.unlink()
            self._acquired = False


def setup_logging() -> None:
    level = getattr(logging, str(CFG.log_level).upper(), logging.INFO)
    fmt = "%(asctime)s %(levelname)-7s %(name)-18s %(message)s"
    handlers: list[logging.Handler] = [logging.StreamHandler(sys.stdout)]
    logfile = Path(CFG.logs_dir) / "maint.log"
    logfile.parent.mkdir(parents=True, exist_ok=True)
    rotating = RotatingFileHandler(
        logfile, maxBytes=CFG.log_rotate_bytes, backupCount=5, encoding="utf-8"
    )
    handlers.append(rotating)
    logging.basicConfig(level=level, format=fmt, handlers=handlers, force=True)
    #  These libraries are chatty at INFO and drown out our own output.
    for noisy in ("aiogram.event", "aiohttp.access", "asyncio"):
        logging.getLogger(noisy).setLevel(logging.WARNING)


async def build() -> tuple[Any, Dispatcher, Services]:
    """Construct every collaborator inside the running loop (fixes B64)."""
    problems = validate_config(CFG)
    if problems:
        for problem in problems:
            log.error("config: %s", problem)
        raise SystemExit("Refusing to start with an invalid configuration.")

    log.info("starting maint bot")
    log.debug(describe_config(CFG))

    bot = Bot(
        token=CFG.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    db = DB(Path(CFG.db_path))
    await db.connect()
    await db.migrate()

    users = UserRepository(db)
    await users.ensure_owner(CFG.owner_id)
    prefs = PreferenceStore(db)
    quotas = QuotaManager(db, users)
    projects = ProjectRepository(db, quotas)
    logs = LogStore(db, Path(CFG.logs_dir))
    processes = ProcessManager(db, projects, logs)
    files = FileService(projects, quotas)
    backups = BackupManager(db, projects, quotas, processes)
    git = GitService(projects)
    uploads = UploadService(bot, files, projects, quotas)
    notifier = Notifier(bot, users, prefs, db)
    deployer = DeploymentPipeline(db, projects, processes, logs, files)
    queue = DeployQueue(deployer, workers=CFG.deploy_workers)
    watchdog = Watchdog(projects, processes, notifier, logs)
    scheduler = Scheduler()
    presenter = ScreenPresenter(bot)

    svc = Services(
        bot=bot, db=db, users=users, prefs=prefs, quotas=quotas,
        projects=projects, processes=processes, deployer=deployer, queue=queue,
        watchdog=watchdog, logs=logs, files=files, uploads=uploads,
        backups=backups, git=git, notifier=notifier, scheduler=scheduler,
        presenter=presenter,
    )

    global _SERVICES
    _SERVICES = svc

    #  Cross-wire the pieces that need to talk back to the container.
    processes.attach_notifier(notifier)
    watchdog.attach_notifier(notifier)
    install_default_jobs(
        scheduler, users=users, projects=projects, quotas=quotas,
        backups=backups, logs=logs, watchdog=watchdog, db=db,
    )
    scheduler.register("form_sweep", 300, _sweep_ephemeral, initial_delay=120)
    scheduler.register("digest_flush", 900, notifier.flush_digests, initial_delay=240)

    dp = Dispatcher()

    #  Middleware order is load-bearing; see Section 46.
    for observer in (dp.message, dp.callback_query):
        observer.middleware(ThrottleMiddleware())
        observer.middleware(IdentityMiddleware(services))
        observer.middleware(MaintenanceMiddleware(services))
        observer.middleware(ContextMiddleware(services))
        observer.middleware(ErrorMiddleware())

    #  Routers are consulted in order; fallback must be last.
    dp.include_routers(
        core_router,
        project_router,
        files_router,
        deploy_router,
        logs_router,
        env_router,
        backup_router,
        git_router,
        settings_router,
        admin_router,
        fallback_router,
    )

    @dp.error()
    async def _error_hook(event: ErrorEvent) -> bool:
        return await on_global_error(event, svc)

    return bot, dp, svc


async def _sweep_ephemeral() -> None:
    """Trim the in-memory caches that would otherwise grow without bound."""
    forms = FORMS.sweep()
    limits = LIMITER.sweep()
    if forms or limits:
        log.debug("swept %s stale forms, %s rate buckets", forms, limits)


async def resume_projects(svc: Services) -> None:
    """Reconcile the database with reality after a restart (fixes B66)."""
    stale = await svc.projects.list_running()
    resumed = failed = cleared = 0
    for project in stale:
        alive = project.pid and pid_alive(int(project.pid))
        if alive and await svc.processes.adopt(project.id):
            resumed += 1
            continue
        cleared += 1
        await svc.projects.set_status(project.id, ProjectStatus.STOPPED)
        if not project.config.get("auto_restart", True):
            continue
        try:
            await svc.processes.start(project.id)
            resumed += 1
        except Exception as exc:  # noqa: BLE001
            failed += 1
            log.warning("could not resume project %s: %s", project.id, exc)
            await svc.projects.set_status(project.id, ProjectStatus.FAILED)
            await svc.projects.update_fields(project.id, last_error=str(exc)[:500])
    if stale:
        log.info(
            "resume: %s adopted/restarted, %s cleared, %s failed",
            resumed, cleared, failed,
        )
        with contextlib.suppress(Exception):
            await svc.notifier.notify_owner(
                f"♻️ Restart complete — {resumed} project(s) live, "
                f"{failed} failed to resume."
            )


async def shutdown(svc: Services, *, reason: str = "signal") -> None:
    """Ordered teardown; children die before the parent does (fixes B65)."""
    log.info("shutting down (%s)", reason)

    with contextlib.suppress(Exception):
        await svc.scheduler.stop()
    FOLLOWS.stop_all()
    for task in list(_BROADCASTS.values()):
        task.cancel()

    with contextlib.suppress(Exception):
        await svc.queue.drain(timeout=15)

    #  Stop managed children while the loop is still healthy.
    stopped = 0
    for project in await svc.projects.list_running():
        with contextlib.suppress(Exception):
            await svc.processes.stop(
                project.id, reason="host shutdown", force=True
            )
            stopped += 1
    if stopped:
        log.info("stopped %s managed process(es)", stopped)

    with contextlib.suppress(Exception):
        await svc.logs.flush_all()
    with contextlib.suppress(Exception):
        await svc.db.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    with contextlib.suppress(Exception):
        await svc.db.close()
    with contextlib.suppress(Exception):
        await svc.bot.session.close()
    log.info("shutdown complete")


def _install_signal_handlers(loop: asyncio.AbstractEventLoop, stop: asyncio.Event) -> None:
    def _request_stop(signame: str) -> None:
        log.info("received %s", signame)
        stop.set()

    for signame in ("SIGINT", "SIGTERM"):
        sig = getattr(signal, signame, None)
        if sig is None:
            continue
        with contextlib.suppress(NotImplementedError):
            loop.add_signal_handler(sig, _request_stop, signame)


async def run() -> None:
    lock = InstanceLock(Path(CFG.data_dir) / "maint.pid")
    lock.acquire()
    bot, dp, svc = await build()
    stop = asyncio.Event()
    _install_signal_handlers(asyncio.get_running_loop(), stop)

    try:
        me = await bot.get_me()
        log.info("authorised as @%s (id=%s)", me.username, me.id)

        await svc.scheduler.start()
        await svc.queue.start()
        await resume_projects(svc)

        with contextlib.suppress(Exception):
            await svc.notifier.notify_owner(
                f"✅ <b>Online</b> as @{me.username}\n"
                f"🐍 Python {platform.python_version()} · "
                f"{platform.system()} {platform.release()}\n"
                f"📦 {(await svc.projects.stats()).get('total', 0)} projects · "
                f"👥 {(await svc.users.stats()).get('total', 0)} users"
            )

        polling = asyncio.create_task(
            dp.start_polling(
                bot,
                allowed_updates=dp.resolve_used_update_types(),
                drop_pending_updates=CFG.drop_pending_updates,
                handle_signals=False,  # we own the signal handling
            ),
            name="polling",
        )
        waiter = asyncio.create_task(stop.wait(), name="stop-waiter")
        done, _ = await asyncio.wait(
            {polling, waiter}, return_when=asyncio.FIRST_COMPLETED
        )

        if polling in done:
            #  Polling exited on its own: surface the reason.
            with contextlib.suppress(asyncio.CancelledError):
                await polling
        else:
            log.info("stop requested, closing polling")
            await dp.stop_polling()
            with contextlib.suppress(asyncio.CancelledError, Exception):
                await asyncio.wait_for(polling, timeout=20)

        for task in (polling, waiter):
            if not task.done():
                task.cancel()
    finally:
        await shutdown(svc, reason="exit")
        lock.release()


def main() -> int:
    setup_logging()
    if sys.version_info < (3, 11):
        print("This bot requires Python 3.11 or newer.", file=sys.stderr)
        return 2
    with contextlib.suppress(ImportError):
        import uvloop  # type: ignore

        uvloop.install()
        log.debug("uvloop enabled")
    try:
        asyncio.run(run())
    except (KeyboardInterrupt, SystemExit) as exc:
        code = getattr(exc, "code", 0)
        if isinstance(code, str):
            print(code, file=sys.stderr)
            return 1
        return int(code or 0)
    except Exception:  # noqa: BLE001
        log.critical("fatal error during startup", exc_info=True)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


# ══ END OF FILE ══
