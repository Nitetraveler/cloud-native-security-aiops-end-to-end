#!/usr/bin/env python3
"""Pre-publication security screening."""

import base64
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(args):
    return subprocess.check_output(
        args, cwd=ROOT, stderr=subprocess.DEVNULL
    )


paths = sorted(set(
    x.decode()
    for x in run([
        "git", "ls-files", "-z",
        "--cached", "--others", "--exclude-standard"
    ]).split(b"\0")
    if x
))

patterns = {
    "Private key material":
        rb"-----BEGIN [A-Z ]*PRIVATE KEY-----",

    "GitHub authentication token":
        rb"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b",

    "AWS access key":
        rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",

    "JWT authentication token":
        rb"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}",

    "Vault service token":
        rb"\b(?:hvs|hvb|hvr)\.[A-Za-z0-9_-]{15,}",

    "Kubernetes embedded private key":
        rb"(?im)^\s*client-key-data:\s*[A-Za-z0-9+/=]{40,}",

    "TLS session secret":
        rb"(?im)^\s*(?:Master-Key|Resumption PSK):\s*[A-Fa-f0-9]{16,}",

    "Possible literal database password":
        rb"(?im)^\s*(?:DB_PASS|POSTGRES_PASSWORD|PGPASSWORD)\s*=\s*[A-Za-z0-9!@#%^&*_-]{12,}\s*$",

    "Credential in URL":
        rb"https?://[^/\s:@]+:[^/\s@]{8,}@",
}

patterns = {
    name: re.compile(pattern)
    for name, pattern in patterns.items()
}

# Obtain currently active lab credentials in memory only.
# Neither the values nor their hashes are printed or saved.

known_secrets = []

secret = json.loads(run([
    "kubectl", "-n", "data", "get",
    "secret", "postgres-bootstrap", "-o", "json"
]))

known_secrets.append(
    base64.b64decode(secret["data"]["password"])
)

current = run([
    "kubectl", "-n", "shop", "exec",
    "deployment/shop-api", "-c", "api", "--",
    "cat", "/vault/secrets/db.env"
])

for line in current.splitlines():
    if line.startswith(b"DB_PASS="):
        known_secrets.append(line.split(b"=", 1)[1])

for path in ("secret/shop/db", "secret/admin/root"):
    payload = json.loads(run([
        "kubectl", "-n", "vault", "exec", "vault-0",
        "--", "env", "VAULT_TOKEN=root",
        "VAULT_ADDR=http://127.0.0.1:8200",
        "vault", "kv", "get", "-format=json", path
    ]))

    value = payload["data"]["data"]["password"]
    known_secrets.append(value.encode())

assert len(known_secrets) == 4
assert all(len(s) >= 8 for s in known_secrets)

variants = set(known_secrets)

variants.update(
    base64.b64encode(s) for s in known_secrets
)

print("PASS: Four known lab passwords loaded for private comparison")

findings = []
binary_files = []
total_bytes = 0
scanned = 0

for name in paths:
    path = ROOT / name

    if not path.exists():
        findings.append((name, "Missing tracked file"))
        continue

    if path.is_symlink():
        findings.append((name, "Symbolic link requires review"))
        continue

    if not path.is_file():
        continue

    size = path.stat().st_size
    total_bytes += size

    if size > 25 * 1024 * 1024:
        findings.append((name, "File exceeds 25 MiB review threshold"))
        continue

    data = path.read_bytes()
    scanned += 1

    if any(s in data for s in variants):
        findings.append((name, "Known live credential detected"))

    if b"\0" in data[:8192]:
        binary_files.append(name)

    for category, pattern in patterns.items():
        if pattern.search(data):
            findings.append((name, category))

print()
print("========== PUBLICATION AUDIT RESULTS ==========")
print("Files scanned:", scanned)
print("Candidate size (MiB):", round(total_bytes / 1048576, 2))
print("Binary files requiring provenance review:", len(binary_files))

for name in binary_files:
    print("BINARY:", name)

print()
print("Potential findings:", len(findings))

for name, category in findings:
    print("REVIEW:", name, "|", category)

print()

if findings:
    print("PUBLICATION AUDIT: REVIEW REQUIRED")
    print("No credential values displayed")
    sys.exit(2)

print("PUBLICATION AUDIT: INITIAL SCREENING PASSED")
print("No known active passwords or matching token patterns detected")
print("Manual evidence and binary provenance review still required")
