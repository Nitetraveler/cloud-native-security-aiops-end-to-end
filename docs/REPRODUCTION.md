# Laboratory Reproduction Guide

Author: Tariq Hussain

## Prerequisites

Ubuntu Linux with Docker, sufficient memory and disk
space, Internet connectivity, and administrative access.

This laboratory was completed using a constrained
single-node provider instance and temporary swap.

## Implementation order

1. Inspect the operating system and available resources.
2. Install the pinned command-line and Python dependencies.
3. Create the isolated K3d cluster and install Calico.
4. Capture kube-bench baseline results.
5. Provision LocalStack IAM and S3 with Terraform.
6. Build and scan the application container.
7. Configure Kubernetes RBAC and Gatekeeper.
8. Install Kyverno and verify network segmentation.
9. Install Vault and cert-manager.
10. Deploy the secured application and verify HTTPS.
11. Install Falco and verify controlled security events.
12. Generate synthetic training data and train Isolation Forest.
13. Score live Falco events.
14. Configure the SOC responder and Calico quarantine.
15. Configure PostgreSQL and Vault dynamic credentials.
16. Verify credential rotation and expiration.
17. Run the original laboratory validator.
18. Generate and verify the engineering portfolio.

## Important reproduction notes

Use the original task instructions together with the
manifests, scripts and recorded remediation evidence.

Review COMPATIBILITY.md and TROUBLESHOOTING.md before
reproducing the original software versions.

The repository does not contain live credentials or
private provider access configuration.

Bootstrap passwords, Vault credentials and Kubernetes
authentication material must be generated locally.

The runtime infrastructure must be operational before
running validate.sh.

This is a reproduction guide, not a complete automated
installation script.

## Portfolio regeneration

    .venv-portfolio/bin/python tools/generate_portfolio.py

## Original validation

    source env.sh
    bash validate.sh

Expected:

    Result: 22 passed, 0 failed
