"""Detection rules: (rule_id, pattern, severity, description, category)."""

from __future__ import annotations

import re

RULES: list[tuple[str, str, str, str, str]] = [
    ("aws-access-key", r"AKIA[0-9A-Z]{16}", "critical", "AWS Access Key ID", "cloud"),
    ("aws-secret-key", r"(?i)(aws[_-]?secret[_-]?access[_-]?key['\"]?\s*[:=]\s*['\"]?)[0-9A-Za-z/+=]{40}", "critical", "AWS Secret Access Key", "cloud"),
    ("aws-session-token", r"(?i)(aws[_-]?session[_-]?token['\"]?\s*[:=]\s*['\"]?)[A-Za-z0-9/+=]{100,}", "critical", "AWS Session Token", "cloud"),
    ("github-token", r"(ghp|gho|ghu|ghs|ghr)_[0-9A-Za-z]{36,}", "critical", "GitHub personal access token", "scm"),
    ("github-app-token", r"(ghs|ghu)_[0-9A-Za-z]{36,}", "high", "GitHub App installation token", "scm"),
    ("gitlab-token", r"glpat-[0-9A-Za-z\-_]{20,}", "critical", "GitLab personal access token", "scm"),
    ("gitlab-deploy-token", r"glrt-[0-9A-Za-z\-_]{20,}", "high", "GitLab deploy token", "scm"),
    ("bitbucket-token", r"(?i)bitbucket[_-]?(app|access)[_-]?password['\"]?\s*[:=]\s*['\"]?[0-9A-Za-z]{20,}", "high", "Bitbucket app password", "scm"),
    ("slack-token", r"xox[baprs]-[0-9A-Za-z\-]{10,}", "critical", "Slack token", "chat"),
    ("slack-webhook", r"https://hooks\.slack\.com/services/T[A-Z0-9]{8,}/B[A-Z0-9]{8,}/[0-9A-Za-z]{24,}", "critical", "Slack incoming webhook", "chat"),
    ("stripe-key", r"sk_live_[0-9A-Za-z]{24,}", "critical", "Stripe live secret key", "payments"),
    ("stripe-publishable", r"pk_live_[0-9A-Za-z]{24,}", "high", "Stripe live publishable key", "payments"),
    ("private-key", r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "critical", "Private cryptographic key", "crypto"),
    ("ssh-private-key", r"-----BEGIN (OPENSSH|RSA|EC|DSA) PRIVATE KEY-----", "critical", "SSH private key", "crypto"),
    ("generic-password", r"(?i)(password|passwd|pwd|secret|api[_-]?key|apikey|token|credential)['\"]?\s*[:=]\s*['\"]?[^\s'\"]{6,}['\"]?", "high", "Possible password or secret assignment", "generic"),
    ("sendgrid-key", r"SG\.[0-9A-Za-z\-_]+\.[0-9A-Za-z\-_]+", "high", "SendGrid API key", "email"),
    ("mailgun-key", r"key-[0-9a-zA-Z]{32}", "high", "Mailgun API key", "email"),
    ("twilio-key", r"SK[0-9a-fA-F]{32}", "high", "Twilio API key", "sms"),
    ("mailchimp-key", r"[0-9a-fA-F]{32}-us[0-9]{1,2}", "high", "Mailchimp API key", "email"),
    ("generic-high-entropy", r"['\"][0-9A-Za-z\-_]{32,}['\"]", "medium", "High-entropy string literal (possible token)", "generic"),
    ("connection-string", r"(?i)(mongodb|postgres|mysql|redis|sqlserver)://[^\s'\"<>]+", "high", "Database connection string with embedded credentials", "database"),
    ("jwt-secret", r"(?i)(jwt[_-]?secret|jwt[_-]?signing[_-]?key)['\"]?\s*[:=]\s*['\"]?[^\s'\"]{16,}", "critical", "JWT signing secret", "auth"),
    ("oauth-client-secret", r"(?i)(oauth[_-]?client[_-]?secret|client[_-]?secret)['\"]?\s*[:=]\s*['\"]?[^\s'\"]{16,}", "critical", "OAuth client secret", "auth"),
    ("azure-connection-string", r"DefaultEndpointsProtocol=https;AccountName=[^;]+;AccountKey=[^;]+", "critical", "Azure Storage connection string", "cloud"),
    ("gcp-api-key", r"AIza[0-9A-Za-z\-_]{35}", "critical", "GCP API key", "cloud"),
    ("heroku-api-key", r"heroku[_-]?api[_-]?key['\"]?\s*[:=]\s*['\"]?[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", "critical", "Heroku API key", "cloud"),
    ("npm-token", r"npm_[0-9A-Za-z]{36,}", "high", "npm authentication token", "package"),
    ("docker-hub-token", r"dckr_pat_[0-9a-zA-Z_]{16,}", "high", "Docker Hub personal access token", "container"),
    ("slack-bot-token", r"xoxb-[0-9A-Za-z\-]{20,}", "critical", "Slack bot token", "chat"),
    ("facebook-token", r"EAAA[0-9A-Za-z]{60,}", "high", "Facebook access token", "social"),
    ("twitter-bearer", r"AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA[0-9A-Za-z\-_]{30,}", "high", "Twitter bearer token", "social"),
    ("discord-token", r"[MN][A-Za-z\d]{23}\.[A-Za-z\d]{6}\.[A-Za-z\d\-_]{27}", "critical", "Discord bot token", "chat"),
    ("shopify-token", r"shpat_[0-9a-fA-F]{32,}", "high", "Shopify private app token", "ecommerce"),
    ("sqldatabase-url", r"(?i)Server=.*;Database=.*;User Id=.*;Password=.*;", "high", "SQL Server connection string with credentials", "database"),
    ("postgres-url", r"(?i)postgres(?:ql)?://[^:]+:[^@]+@[^/]+/.+", "high", "PostgreSQL connection string with credentials", "database"),
    ("mysql-url", r"(?i)mysql://[^:]+:[^@]+@[^/]+/.+", "high", "MySQL connection string with credentials", "database"),
    ("redis-url", r"(?i)redis://(?:[^:@]+:[^:@]+@)?[^/]+", "medium", "Redis connection URL (possible credentials)", "database"),
    ("base64-blob", r"(?i)(?:base64|encoded|encrypt)['\"]?\s*[:=]\s*['\"]?[A-Za-z0-9+/]{64,}={0,2}['\"]?", "medium", "Base64-encoded blob (possible secret)", "generic"),
    ("config-file-reference", r"(?i)\.env|\.ini|\.yaml|\.yml|\.json|\.toml|\.cfg", "low", "Configuration file reference (possible secret storage)", "generic"),
]

SEVERITY_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3}

SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv", "venv", ".mypy_cache", ".pytest_cache", ".tox", "dist", "build", ".eggs"}
SKIP_FILES = {".gitignore", ".gitattributes", "LICENSE", "LICENSE.txt", "COPYING"}

MAX_FILE_BYTES = 2_000_000

_compiled_rules_list = [
    (rule_id, re.compile(pattern), severity, desc, category)
    for rule_id, pattern, severity, desc, category in RULES
]


def _compiled_rules() -> list[tuple[str, re.Pattern[str], str, str, str]]:
    return list(_compiled_rules_list)


__all__ = ["RULES", "SEVERITY_ORDER", "SKIP_DIRS", "SKIP_FILES", "MAX_FILE_BYTES", "_compiled_rules"]
