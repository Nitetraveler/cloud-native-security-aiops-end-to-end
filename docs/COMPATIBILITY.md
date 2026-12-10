# Software Compatibility and Version Management

Author: Tariq Hussain

| Component | Original or requested | Effective |
|---|---|---|
| Ubuntu | 22.04 laboratory reference | 24.04 provider instance |
| Linux kernel | Provider-managed | 7.0.0-1014-aws |
| Kubernetes | 1.30.4 | 1.30.4 |
| K3d | 5.7.4 | 5.7.4 |
| Calico | 3.28.1 | 3.28.1 |
| Helm | 3.15.4 | 3.15.4 |
| Terraform | 1.7.5 | 1.7.5 |
| Trivy | 0.55.2 | 0.74.0 |
| Application base | Alpine 3.20 | Alpine 3.23 |
| Falco | 0.38.2 | 0.45.2 |
| Falco chart | 4.8.1 | 9.2.2 |
| Vault chart | 0.28.1 | 0.28.1 |
| cert-manager | 1.15.3 | 1.15.3 |
| PostgreSQL | 16 | 16 |

## Compatibility principles

Preserve the provider operating system and kernel.

Use compatible replacement components only when the
original implementation fails or fails a security gate.

Preserve original failure evidence.

Repeat functional and security verification following
each replacement.

Refer to TROUBLESHOOTING.md for the specific incidents,
corrective actions and verified outcomes.
