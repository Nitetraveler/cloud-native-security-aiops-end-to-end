# Security Controls and Laboratory Limitations

Author: Tariq Hussain

## Implemented controls

- Least-privilege IAM policies.
- S3 public-access blocking and encryption.
- Non-root workload execution.
- Read-only application filesystem.
- Container capability removal.
- RuntimeDefault seccomp.
- Restricted Kubernetes RBAC.
- Gatekeeper and Kyverno admission controls.
- Calico default-deny segmentation.
- Vault-scoped Kubernetes authentication.
- In-memory credential delivery.
- Private CA and TLS hostname verification.
- Falco runtime detection.
- AI-assisted alert triage.
- Automated quarantine.
- Short-lived PostgreSQL credentials.

## Limitations

Vault operates in development mode and is not suitable
for production deployment in this configuration.

LocalStack demonstrates infrastructure configuration
but does not enforce actual AWS IAM decisions.

The vulnerability gate uses ignore-unfixed and therefore
does not establish the absence of all vulnerabilities.

The ML dataset is synthetic, and the training-week
precision and recall are not independent test metrics.

The SOC responder requires an explicit apply argument.
Production containment requires approval and additional
identity, rollback and incident management controls.

PostgreSQL uses ephemeral storage and non-TLS transport.
The bootstrap administrator credential resides in a
Kubernetes Secret in namespace data.

The application loads rendered credentials but does not
execute SQL queries. Authentication is independently
verified with PostgreSQL psql.

All attack simulations were performed exclusively
within the authorized laboratory.

## Publication

Do not publish private keys, database passwords, real
authentication tokens, kubeconfig credentials or Terraform
state containing sensitive information.
