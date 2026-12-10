# End-to-End Cloud-Native Security and AIOps

### Author: Tariq Hussain

![Main Tasks](https://img.shields.io/badge/Main_Tasks-8%2F8-success)
![Challenges](https://img.shields.io/badge/Challenges-3%2F3-success)
![Validation](https://img.shields.io/badge/Validation-22%2F22-success)
![Portfolio](https://img.shields.io/badge/Portfolio-30_Graphics-blue)
![Technical Acceptance](https://img.shields.io/badge/Technical_Acceptance-PASS-success)

## Project overview

An end-to-end cloud-native security implementation
integrating infrastructure security, least-privilege
authorization, policy-as-code, secret management,
runtime threat detection, machine learning and
automated incident containment.

Implemented on Ubuntu 24.04 LTS using a local K3d
Kubernetes cloud.

## Technical acceptance

| Component | Result |
|---|---|
| Main laboratory tasks | 8/8 PASS |
| Challenge extensions | 3/3 PASS |
| Original validator | 22/22 PASS |
| Failed validation checks | 0 |
| Engineering graphics | 30/30 |
| Technical acceptance | PASS |

![Technical Acceptance](portfolio/01_technical_acceptance.png)

## Architecture

![End-to-End Architecture](portfolio/03_end_to_end_architecture.png)

## Technology stack

- Kubernetes, K3s and K3d
- Calico and Kubernetes NetworkPolicies
- Terraform and LocalStack
- Checkov, tfsec, Trivy and kube-bench
- Gatekeeper and Kyverno
- HashiCorp Vault and cert-manager
- Falco with modern eBPF
- Python, Pandas and Scikit-learn
- Isolation Forest
- PostgreSQL 16

## Security achievements

- Least-privilege cloud IAM and Kubernetes RBAC.
- Non-root hardened container deployment.
- Admission enforcement through Gatekeeper and Kyverno.
- Default-deny network segmentation.
- Vault-based in-memory secret injection.
- Private certificate authority and HTTPS validation.
- Live runtime threat detection with Falco.
- AI-assisted anomaly ranking and alert triage.
- Automated SOC response and Calico containment.
- Dynamic database credential rotation and revocation.

## Runtime detection

![Falco Runtime Detection](portfolio/20_falco_runtime_detections.png)

Six genuine controlled-incident alerts were recorded:
three unexpected secret-access alerts and three
interactive-shell alerts.

No custom alerts occurred during five verified
legitimate application requests.

## AI-assisted security triage

![Isolation Forest](portfolio/25_isolation_forest_ranking.png)

The original Isolation Forest configuration ranked
synthetic intrusion windows and successfully flagged
a live Falco activity window.

Training labels were excluded from model inputs.
Evaluation metrics describe the training week,
not independent test-set performance.

## Automated containment

![Calico Containment](portfolio/29_calico_quarantine_effectiveness.png)

The SOC responder applies quarantine labels using a
restricted ServiceAccount. Calico explicit deny policies
provide effective containment.

## Dynamic credentials

![Dynamic Credentials](portfolio/30_dynamic_credentials_lifecycle.png)

Vault-generated PostgreSQL credentials were rotated
automatically with a five-minute TTL.

The new credential authenticated successfully while
the expired credential was rejected.

## Engineering troubleshooting

This project documents failures as well as successes.

The troubleshooting record includes original errors,
investigations, corrective actions, compatibility
adjustments and verified outcomes.

See [Engineering Troubleshooting](docs/TROUBLESHOOTING.md).

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Troubleshooting and remediation](docs/TROUBLESHOOTING.md)
- [Software compatibility](docs/COMPATIBILITY.md)
- [Security and limitations](docs/SECURITY.md)
- [Validation](docs/VALIDATION.md)
- [Reproduction](docs/REPRODUCTION.md)
- [Automated quarantine](docs/QUARANTINE.md)
- [Dynamic credentials](docs/DYNAMIC-CREDENTIALS.md)

## Engineering portfolio

[View all 30 engineering graphics](portfolio/README.md).

## Validation evidence

The original laboratory validator returned:

    Result: 22 passed, 0 failed

See evidence/validation/ and the artifact checksum
manifests under evidence/.

## Laboratory limitations

This is an educational security engineering environment,
not a production-certified deployment.

Vault runs in development mode. LocalStack does not
enforce real AWS IAM decisions. PostgreSQL uses ephemeral
storage and unencrypted database transport.

## Author

**Tariq Hussain**

Completed: December 10, 2026
