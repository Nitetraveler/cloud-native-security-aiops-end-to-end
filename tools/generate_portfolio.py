#!/usr/bin/env python3
"""Evidence-driven cloud-native security engineering portfolio."""

import csv
import json
import re
import textwrap
from pathlib import Path
from collections import Counter

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "portfolio"
OUT.mkdir(exist_ok=True)

AUTHOR = "Tariq Hussain"
PROJECT = "Cloud-Native Security | AIOps Engineering"

NAVY = "#10243A"
BLUE = "#2563EB"
TEAL = "#0D9488"
GREEN = "#15803D"
RED = "#B91C1C"
AMBER = "#B45309"
LIGHT = "#E2E8F0"
GRAY = "#64748B"
BG = "#F8FAFC"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "text.color": NAVY,
    "axes.labelcolor": NAVY,
    "xtick.color": GRAY,
    "ytick.color": NAVY,
})

catalog = []


def load_json(path):
    return json.loads((ROOT / path).read_text())


def load_csv(path):
    with (ROOT / path).open(newline="") as fh:
        return list(csv.DictReader(fh))


def wrap(text, width=35):
    return "\n".join(textwrap.wrap(str(text), width))


def canvas(title, subtitle, source):
    fig = plt.figure(figsize=(12, 6.75), facecolor=BG)

    fig.text(
        .055, .955, PROJECT.upper(),
        fontsize=10, color=TEAL, weight="bold"
    )

    fig.text(
        .055, .875, title,
        fontsize=25, weight="bold", color=NAVY
    )

    fig.text(
        .055, .820, subtitle,
        fontsize=11, color=GRAY
    )

    fig.text(
        .055, .065,
        f"Evidence: {source}",
        fontsize=8, color=GRAY
    )

    fig.text(
        .055, .030,
        f"Author: {AUTHOR} | December 2026",
        fontsize=9, color=NAVY, weight="bold"
    )

    fig.text(
        .945, .030,
        "ENGINEERING PORTFOLIO",
        fontsize=8, color=TEAL,
        ha="right", weight="bold"
    )

    ax = fig.add_axes([.07, .17, .86, .59])
    ax.set_facecolor(BG)

    return fig, ax


def save(fig, name, title):
    file = OUT / f"{name}.png"

    fig.savefig(
        file, dpi=160,
        facecolor=BG,
        bbox_inches=None
    )

    plt.close(fig)

    catalog.append((file.name, title))

    print(f"PASS: {file.name}")


def bars(name, title, subtitle, labels, values,
         source, color=BLUE, fmt="{:.0f}"):

    fig, ax = canvas(title, subtitle, source)

    y = np.arange(len(labels))

    colors = [
        color if v >= 0 else RED
        for v in values
    ]

    ax.barh(y, values, color=colors, height=.58)

    ax.set_yticks(y)
    ax.set_yticklabels([wrap(x, 32) for x in labels])
    ax.invert_yaxis()

    lo = min(0, min(values))
    hi = max(0, max(values))
    span = max(hi - lo, .01)

    ax.set_xlim(
        lo - span * .12,
        hi + span * .23
    )

    for i, val in enumerate(values):
        offset = span * .025

        ax.text(
            val + offset if val >= 0 else val - offset,
            i,
            fmt.format(val),
            va="center",
            ha="left" if val >= 0 else "right",
            weight="bold",
            color=NAVY
        )

    ax.axvline(0, color=LIGHT, linewidth=1)
    ax.grid(axis="x", alpha=.18)
    ax.set_axisbelow(True)

    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.tick_params(length=0)

    save(fig, name, title)


def cards(name, title, subtitle, items, source):
    fig, ax = canvas(title, subtitle, source)
    ax.axis("off")

    columns = 2
    rows = (len(items) + columns - 1) // columns

    gap_x = .035
    gap_y = .045

    width = (1 - gap_x) / columns
    height = (1 - gap_y * (rows - 1)) / rows

    for i, (heading, detail) in enumerate(items):
        row, col = divmod(i, columns)

        x = col * (width + gap_x)
        y = 1 - (row + 1) * height - row * gap_y

        patch = FancyBboxPatch(
            (x, y), width, height,
            boxstyle="round,pad=0.008,rounding_size=0.018",
            transform=ax.transAxes,
            facecolor="white",
            edgecolor=LIGHT
        )

        ax.add_patch(patch)

        ax.text(
            x + .025, y + height - .06,
            heading,
            transform=ax.transAxes,
            fontsize=14, weight="bold",
            color=TEAL, va="top"
        )

        ax.text(
            x + .025, y + height - .135,
            wrap(detail, 46),
            transform=ax.transAxes,
            fontsize=11, va="top",
            color=NAVY, linespacing=1.35
        )

    save(fig, name, title)


def flow(name, title, subtitle, steps, source):
    fig, ax = canvas(title, subtitle, source)
    ax.axis("off")

    n = len(steps)
    gap = .035
    width = (1 - gap * (n - 1)) / n

    for i, (heading, detail) in enumerate(steps):
        x = i * (width + gap)

        patch = FancyBboxPatch(
            (x, .19), width, .62,
            boxstyle="round,pad=0.007,rounding_size=0.02",
            transform=ax.transAxes,
            facecolor="white",
            edgecolor=LIGHT
        )

        ax.add_patch(patch)

        ax.text(
            x + width / 2, .72,
            f"{i+1:02d}",
            transform=ax.transAxes,
            fontsize=22, color=TEAL,
            weight="bold", ha="center"
        )

        ax.text(
            x + width / 2, .57,
            wrap(heading, 19),
            transform=ax.transAxes,
            fontsize=13, weight="bold",
            ha="center", va="center"
        )

        ax.text(
            x + width / 2, .35,
            wrap(detail, 23),
            transform=ax.transAxes,
            fontsize=10,
            ha="center", va="center",
            linespacing=1.4
        )

        if i < n - 1:
            ax.annotate(
                "",
                xy=(x + width + gap, .5),
                xytext=(x + width, .5),
                xycoords=ax.transAxes,
                arrowprops=dict(
                    arrowstyle="->",
                    color=TEAL,
                    linewidth=2
                )
            )

    save(fig, name, title)


def matrix(name, title, subtitle, columns, rows, source):
    fig, ax = canvas(title, subtitle, source)
    ax.axis("off")

    table = ax.table(
        cellText=rows,
        colLabels=columns,
        cellLoc="left",
        colLoc="left",
        bbox=[0, 0, 1, 1]
    )

    table.auto_set_font_size(False)
    table.set_fontsize(10)

    for (r, c), cell in table.get_celld().items():
        cell.set_edgecolor(LIGHT)

        if r == 0:
            cell.set_facecolor(NAVY)
            cell.set_text_props(
                color="white",
                weight="bold"
            )
        else:
            cell.set_facecolor(
                "white" if r % 2 else "#F1F5F9"
            )

            value = cell.get_text().get_text().upper()

            if value in {
                "PASS", "ALLOW", "ALLOWED",
                "ACCEPTED", "READY", "ENABLED"
            }:
                cell.set_text_props(
                    color=GREEN, weight="bold"
                )

            if value in {
                "DENY", "DENIED", "BLOCKED",
                "FAILED", "REJECTED"
            }:
                cell.set_text_props(
                    color=RED, weight="bold"
                )

    save(fig, name, title)


# Read actual laboratory evidence.

validation = (
    ROOT /
    "evidence/validation/original-validator-first-run.txt"
).read_text()

assert "Result: 22 passed, 0 failed" in validation

task_counts = {}
task = None

for line in validation.splitlines():
    match = re.match(r"== Task (\d+):", line)

    if match:
        task = int(match.group(1))
        task_counts[task] = 0

    elif line.startswith("PASS  ") and task is not None:
        task_counts[task] += 1

assert sum(task_counts.values()) == 22
assert len(task_counts) == 8

vault = load_json("reports/vault-tls-security.json")
falco = load_json("reports/falco-runtime-security.json")
ml = load_json("ml/metrics.json")
contain = load_json("reports/automated-containment.json")
rotation = load_json("reports/dynamic-credentials-security.json")

ranked = load_csv("ml/triage_report.csv")
training = load_csv("ml/all_training_windows.csv")
live = load_csv("ml/live_scored.csv")

assert vault["task_acceptance"] == "PASS"
assert falco["task_acceptance"] == "PASS"
assert ml["attack_windows_in_top5"] >= 3
assert ml["live_flagged_windows"] >= 1
assert contain["acceptance"] == "PASS"
assert rotation["challenge_acceptance"] == "PASS"

assert rotation["elapsed_seconds"] >= 360

assert rotation["first_username"] != rotation["second_username"]

V = "evidence/validation/original-validator-first-run.txt"
F = "reports/falco-runtime-security.json"
M = "ml/metrics.json"
C = "reports/automated-containment.json"
R = "reports/dynamic-credentials-security.json"
T = "reports/vault-tls-security.json"


# 01 — Technical acceptance

bars(
    "01_technical_acceptance",
    "Technical Acceptance",
    "Original validator and independently verified challenges",
    ["Original validator checks", "Main tasks",
     "Challenge extensions", "Failed validator checks"],
    [22, 8, 3, 0],
    V,
    GREEN
)

# 02 — Task-level validation

bars(
    "02_task_validation",
    "Validation by Task",
    "All 22 original acceptance checks passed",
    [
        "Task 1 - Cluster and CNI",
        "Task 2 - IAM",
        "Task 3 - Supply chain",
        "Task 4 - RBAC",
        "Task 5 - Network policy",
        "Task 6 - Vault and TLS",
        "Task 7 - Falco",
        "Task 8 - AI triage"
    ],
    [task_counts[i] for i in range(1, 9)],
    V,
    TEAL
)

# 03 — End-to-end architecture

flow(
    "03_end_to_end_architecture",
    "End-to-End Security Architecture",
    "Defense in depth across workload lifecycle",
    [
        ("Cloud IAM", "Terraform and LocalStack"),
        ("Admission", "Trivy, Gatekeeper and Kyverno"),
        ("Workload", "Calico, Vault and TLS"),
        ("Detection", "Falco and Isolation Forest"),
        ("Response", "SOC responder and quarantine")
    ],
    "Task 1-8 and challenge manifests"
)

# 04 — Cluster architecture

cards(
    "04_kubernetes_architecture",
    "Kubernetes Cloud Architecture",
    "Single-node local cloud on the preserved provider instance",
    [
        ("K3d cluster", "aiops-sec; isolated Kubernetes context"),
        ("Kubernetes", "K3s v1.30.4; single control-plane node"),
        ("Networking", "Calico CNI and default-deny segmentation"),
        ("Workloads", "shop-api, Vault, Falco and PostgreSQL")
    ],
    "evidence/task1; evidence/task8-final-acceptance.log"
)

# 05 — CIS baseline

flow(
    "05_cis_security_baseline",
    "CIS Security Assessment",
    "Benchmark first, then implement compensating controls",
    [
        ("Baseline", "Run kube-bench against K3s"),
        ("Assessment", "Review benchmark findings"),
        ("Controls", "RBAC, admission and segmentation"),
        ("Verification", "Retain baseline and acceptance evidence")
    ],
    "kube-bench-baseline.txt; reports/cis-remediation-mapping.md"
)

# 06 — Cloud IAM

matrix(
    "06_cloud_iam_permissions",
    "Least-Privilege Cloud IAM",
    "S3 access restricted to required operations and object prefix",
    ["Operation", "Scope", "Configuration"],
    [
        ["ListBucket", "shopco-orders / orders prefix", "ALLOW"],
        ["GetObject", "orders/*", "ALLOW"],
        ["PutObject", "orders/*", "ALLOW"],
        ["Unrestricted s3:*", "All S3 actions", "Not granted"]
    ],
    "terraform/iam_policy.tf; reports/iam-security-summary.json"
)

# 07 — S3 security

cards(
    "07_s3_bucket_security",
    "S3 Bucket Hardening",
    "Verified infrastructure-as-code security controls",
    [
        ("Public access", "All public-access block settings enabled"),
        ("Encryption", "Server-side encryption with AES-256"),
        ("Versioning", "Bucket versioning enabled"),
        ("Lab limitation", "LocalStack does not enforce AWS IAM decisions")
    ],
    "terraform/bucket_hardening.tf; reports/iam-security-summary.json"
)

# 08 — Container remediation

bars(
    "08_container_vulnerability_remediation",
    "Container Vulnerability Remediation",
    "Recorded HIGH and CRITICAL findings under the lab scan gate",
    [
        "Legacy Python image",
        "Original hardened Alpine image",
        "Remediated Alpine image"
    ],
    [36, 20, 0],
    "reports/image-remediation.json; evidence/task3",
    AMBER
)

# 09 — Supply-chain security

flow(
    "09_supply_chain_security",
    "Secure Supply-Chain Pipeline",
    "Security gates before workload admission",
    [
        ("Build", "Non-root application image"),
        ("Scan", "Trivy vulnerability gate"),
        ("Validate", "Manifest configuration gate"),
        ("Deploy", "Restricted CI identity")
    ],
    "app/Dockerfile; evidence/task3; evidence/task6"
)

# 10 — Workload hardening

cards(
    "10_workload_hardening",
    "Hardened Container Runtime",
    "Secure application configuration verified in Kubernetes",
    [
        ("Non-root identity", "Application UID 10001"),
        ("Filesystem", "Read-only application root filesystem"),
        ("Capabilities", "Drop ALL; privilege escalation disabled"),
        ("Process isolation", "RuntimeDefault seccomp profile")
    ],
    "evidence/task6/secure-deployment-baseline.yaml"
)

# 11 — CI RBAC

matrix(
    "11_ci_rbac_boundaries",
    "CI Identity Authorization",
    "Least-privilege Kubernetes deployment permissions",
    ["Operation", "CI deployer"],
    [
        ["Create deployment in shop", "ALLOW"],
        ["Patch deployment in shop", "ALLOW"],
        ["Read Kubernetes Secrets", "DENY"],
        ["Execute into Pods", "DENY"],
        ["Create RoleBindings", "DENY"],
        ["Delete deployments", "DENY"]
    ],
    "k8s/shop/rbac.yaml; evidence/task4"
)

# 12 — Gatekeeper

matrix(
    "12_gatekeeper_admission",
    "Gatekeeper Admission Enforcement",
    "Positive and negative workload security tests",
    ["Workload condition", "Admission outcome"],
    [
        ["Approved non-root image", "ALLOW"],
        ["Root execution", "DENY"],
        ["Privileged container", "DENY"],
        ["Privilege escalation", "DENY"],
        ["Unapproved image repository", "DENY"],
        ["Unapproved init-container image", "DENY"]
    ],
    "k8s/gatekeeper; evidence/task4"
)

# 13 — Kyverno

flow(
    "13_kyverno_policy_automation",
    "Kyverno Policy Automation",
    "Generate, synchronize and enforce namespace controls",
    [
        ("Namespace label", "Restricted security tier"),
        ("Generate", "Create default-deny NetworkPolicy"),
        ("Synchronize", "Recreate deleted generated policy"),
        ("Enforce", "Require CPU and memory limits")
    ],
    "k8s/kyverno; reports/kyverno-network-security.json"
)

# 14 — Network segmentation

matrix(
    "14_network_traffic_matrix",
    "Network Segmentation",
    "Verified authorized and unauthorized workload flows",
    ["Connection", "Result"],
    [
        ["Allowed client to shop-api", "ALLOW"],
        ["Denied client to Service", "BLOCKED"],
        ["Denied client to direct Pod IP", "BLOCKED"],
        ["Allowed client after quarantine", "ALLOW"]
    ],
    f"{T}; {C}"
)

# 15 — Vault authentication

flow(
    "15_vault_authentication",
    "Vault Kubernetes Authentication",
    "Workload identity controls secret access",
    [
        ("Identity", "shop/shop-api ServiceAccount"),
        ("Authenticate", "Kubernetes JWT validation"),
        ("Authorize", "Scoped Vault policy"),
        ("Deliver", "Agent renders authorized credentials")
    ],
    "k8s/vault/shop-api.hcl; evidence/task6"
)

# 16 — PKI and TLS

flow(
    "16_private_pki_tls",
    "Private PKI and TLS",
    "Certificate trust chain and hostname validation",
    [
        ("Bootstrap", "Self-signed ClusterIssuer"),
        ("Root CA", "aiops-lab-root-ca"),
        ("Leaf certificate", "shop-api.shop.svc"),
        ("Verification", "CA and hostname checks passed")
    ],
    "k8s/pki/ca.yaml; evidence/task6/tls-handshake.txt"
)

# 17 — Secret isolation

cards(
    "17_vault_secret_delivery",
    "Secure Secret Delivery",
    "Verified runtime credential isolation",
    [
        ("Storage", f"Rendered through {vault['vault_secret_delivery']}"),
        ("File permissions", vault["secret_file_permissions"]),
        ("Runtime identity", f"UID {vault['runtime_uid']}"),
        ("Kubernetes Secrets", "No database credential in shop Secrets")
    ],
    T
)

# 18 — HTTPS troubleshooting

flow(
    "18_https_troubleshooting",
    "HTTPS Troubleshooting",
    "Confirmed response framing and image-cache recovery",
    [
        ("Failure", "curl exit code 56"),
        ("Diagnosis", "HTTP 200 and missing Content-Length"),
        ("Correction", "Response header and unique image tag"),
        ("Verification", "Runtime checksum and HTTPS success")
    ],
    "evidence/task6/https-remediation.txt"
)

# 19 — Falco compatibility

flow(
    "19_falco_compatibility_recovery",
    "Falco Compatibility Recovery",
    "Original error preserved; provider kernel unchanged",
    [
        ("Original release", falco["original_falco_version"]),
        ("Failure", "scap_init initialization error"),
        ("Replacement", falco["falco_version"]),
        ("Verification", "Modern eBPF and live detection passed")
    ],
    "evidence/task7/compatibility-remediation.txt"
)

# 20 — Runtime detections

bars(
    "20_falco_runtime_detections",
    "Live Runtime Threat Detection",
    "Measured controlled-incident alerts",
    [
        "Unexpected secret-file reads",
        "Interactive shell events",
        "Allowlisted process alerts"
    ],
    [
        falco["custom_secret_access_alerts"],
        falco["terminal_shell_alerts"],
        falco["allowlisted_process_alerts"]
    ],
    F,
    TEAL
)

# 21 — Alert severity distribution

priority = falco["priority_counts"]

bars(
    "21_falco_alert_severity",
    "Runtime Alert Severity",
    "Actual Falco security event distribution",
    list(priority.keys()),
    list(priority.values()),
    F,
    AMBER
)

# 22 — Legitimate traffic verification

bars(
    "22_legitimate_traffic_verification",
    "Legitimate Traffic Verification",
    "Observed application traffic without custom-rule alerts",
    [
        "Successful legitimate requests",
        "Custom alerts during legitimate traffic"
    ],
    [
        falco["legitimate_https_requests"],
        falco["legitimate_traffic_alerts"]
    ],
    F,
    GREEN
)

# 23 — Feature engineering

cards(
    "23_ml_feature_engineering",
    "AI Feature Engineering",
    "Seven model inputs aggregated per five-minute workload window",
    [
        ("Volume", "n_events"),
        ("Behavior diversity", "n_rules and n_procs"),
        ("Security context", "max_prio, n_shell and n_secret"),
        ("Time context", "night; attack label excluded from inputs")
    ],
    "ml/triage.py; ml/training_features.csv"
)

# 24 — Training dataset distribution

bars(
    "24_training_dataset_distribution",
    "Training Dataset Composition",
    "Synthetic seven-day baseline with four intrusion windows",
    ["Benign windows", "Synthetic attack windows"],
    [
        ml["training_windows"] - ml["attack_windows"],
        ml["attack_windows"]
    ],
    M,
    BLUE
)

# 25 — Anomaly ranking

top = ranked[:5]

labels = [
    f"Rank {i+1} | "
    + ("Attack" if int(r["is_attack"]) else "Benign")
    for i, r in enumerate(top)
]

bars(
    "25_isolation_forest_ranking",
    "Isolation Forest Anomaly Ranking",
    f"{ml['attack_windows_in_top5']} attack windows in the top five",
    labels,
    [float(r["score"]) for r in top],
    "ml/triage_report.csv",
    TEAL,
    "{:.4f}"
)

# 26 — Training metrics

bars(
    "26_model_precision_recall",
    "Isolation Forest Evaluation",
    "Training-week evaluation; not an independent test set",
    ["Recall (%)", "Precision (%)"],
    [
        ml["recall"] * 100,
        ml["precision"] * 100
    ],
    M,
    BLUE,
    "{:.2f}%"
)

# 27 — Live anomaly features

features = ml["features"]

flagged = [
    r for r in live
    if r["flag"].lower() in {"true", "1"}
]

assert flagged

chosen = max(
    flagged,
    key=lambda r: float(r["score"])
)

base = np.array([
    [float(r[f]) for f in features]
    for r in training
])

observed = np.array([
    float(chosen[f]) for f in features
])

z = (
    (observed - base.mean(axis=0))
    / (base.std(axis=0, ddof=1) + 1e-9)
)

bars(
    "27_live_anomaly_feature_deviation",
    "Live Anomaly Feature Deviations",
    "Standardized deviations, not causal feature attribution",
    features,
    z.tolist(),
    "ml/live_scored.csv; ml/all_training_windows.csv",
    TEAL,
    "{:.2f}"
)

# 28 — SOC least privilege

matrix(
    "28_soc_responder_permissions",
    "Automated SOC Response",
    "Restricted responder permissions and verified containment label",
    ["Operation", "Authorization"],
    [
        ["Get Pods in shop", "ALLOW"],
        ["Patch Pods in shop", "ALLOW"],
        ["Delete Pods", "DENY"],
        ["Execute into Pods", "DENY"],
        ["Read Secrets", "DENY"],
        ["Patch Pods in other namespaces", "DENY"]
    ],
    "evidence/challenge1/rbac-verification.txt"
)

# 29 — Quarantine effectiveness

matrix(
    "29_calico_quarantine_effectiveness",
    "Calico Quarantine Effectiveness",
    "Demonstrated limitation of additive Kubernetes NetworkPolicies",
    ["Containment phase", "Previously allowed client"],
    [
        ["Normal operation", "ALLOWED"],
        ["Kubernetes empty quarantine policy", "ALLOWED"],
        ["Calico ordered explicit deny", "BLOCKED"],
        ["Direct Pod IP during quarantine", "BLOCKED"],
        ["Administrator removes quarantine label", "ALLOWED"]
    ],
    C
)

# 30 — Dynamic credential lifecycle

flow(
    "30_dynamic_credentials_lifecycle",
    "Dynamic Database Credential Lifecycle",
    f"Observed interval: {rotation['elapsed_seconds']} seconds",
    [
        ("Initial credential", "PostgreSQL login accepted"),
        ("Lease lifecycle", f"{rotation['default_ttl_seconds']} second TTL"),
        ("Automatic rotation", "New username observed"),
        ("Final verification", "New login accepted; old login rejected")
    ],
    R
)

assert len(catalog) == 30

gallery = [
    "# Cloud-Native Security Engineering Portfolio",
    "",
    f"**Author:** {AUTHOR}",
    "",
    "Thirty evidence-driven engineering graphics.",
    "",
]

for file, title in catalog:
    gallery.extend([
        f"## {title}",
        "",
        f"![{title}]({file})",
        ""
    ])

(OUT / "README.md").write_text(
    "\n".join(gallery) + "\n"
)

print("=" * 60)
print("PASS: Exactly 30 graphics generated")
print("PASS: Portfolio gallery generated")
print("=" * 60)
