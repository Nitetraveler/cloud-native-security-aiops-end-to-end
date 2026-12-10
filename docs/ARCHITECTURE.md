# Technical Architecture

Author: Tariq Hussain

## End-to-end design

![Architecture](../portfolio/03_end_to_end_architecture.png)

## Infrastructure layer

Ubuntu 24.04 hosts Docker and a single-node K3d cluster.
K3s provides Kubernetes 1.30.4.
Calico implements network-policy enforcement.

## Cloud security layer

Terraform provisions simulated IAM and S3 resources
through LocalStack. Checkov and tfsec provide static
security verification.

## Supply-chain layer

Trivy scans application images and deployment manifests.
The application runs as UID 10001 with a read-only root
filesystem, dropped capabilities and RuntimeDefault seccomp.

## Admission layer

Gatekeeper enforces non-root execution and approved images.
Kyverno enforces resource limits and generates synchronized
default-deny NetworkPolicies.

## Workload security layer

Vault authenticates the shop-api ServiceAccount.
Vault Agent renders credentials into tmpfs with mode 0600.
cert-manager issues certificates from a private root CA.

## Detection layer

Falco uses modern eBPF to observe runtime events.
A custom rule detects unexpected processes opening
Vault-rendered secret files.

## AI triage layer

Isolation Forest ranks five-minute activity windows using
seven numerical features. Labels are used for evaluation,
not as model inputs.

## Response layer

The restricted SOC responder labels flagged Pods.
Calico ordered explicit deny policies isolate the workload.

## Database layer

PostgreSQL 16 receives short-lived credentials generated
by the Vault database secrets engine.

The final configuration retains the original controls
and all three challenge extensions.
