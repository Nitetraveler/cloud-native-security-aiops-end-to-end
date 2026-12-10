# Engineering Troubleshooting and Remediation

**Author:** Tariq Hussain
**Date:** December 10, 2026
**Project:** End-to-End Cloud-Native Security and AIOps

## Purpose

This document records implementation failures, original
error messages, diagnostic investigations, corrective
actions and successful verification.

Confirmed root causes are distinguished from suspected
causes. Original failure evidence is preserved where
available and safe to publish.

## Incident 01 - Environment: Trivy installation

Error:
The requested Trivy 0.55.2 download returned HTTP 404.

Correction:
Installed Trivy 0.74.0 from its official release.
Verified the downloaded binary checksum.

Result:
Vulnerability and configuration scanning operational.

Evidence: evidence/environment/

## Incident 02 - Environment: Python dependencies

Error:
Checkov environment dependency conflict involving
wheel and packaging.

Correction:
Pinned wheel to 0.45.1 and retained the compatible
security environment dependencies.

Verification:
python -m pip check

Result:
No broken requirements.

## Incident 03 - Task 1: Calico CRD readiness

Error:
Initial kubectl wait failed while CRD status conditions
were not yet populated.

Correction:
Used JSON-based readiness polling to verify the
Established condition before continuing.

Result:
Calico operational and Kubernetes node Ready.

Evidence: evidence/task1/

## Incident 04 - Task 1: K3s image import

Error:
Image import reported success, but the expected image
could not be confirmed in the K3s runtime.

Correction:
Implemented tools/load-k3d-image.sh using the actual
containerd socket and the k8s.io image namespace.

Verified image availability using runtime inspection.

Result:
Required Kubernetes images successfully imported.

Evidence:
tools/load-k3d-image.sh
evidence/task1/

## Incident 05 - Task 2: Cloud IAM security findings

Error:
Initial IAM and S3 configuration produced security
scanner findings.

Correction:
Restricted IAM actions and object prefixes.
Enabled public-access blocking, encryption and
bucket versioning.

Checkov verification returned 17 passed and zero failed.

Remaining prefix-scoped wildcard findings were
documented rather than silently ignored.

Limitation:
LocalStack does not enforce actual AWS IAM decisions.

Evidence:
reports/iam-security-summary.json
evidence/task2/

## Incident 06 - Task 3: Vulnerable container images

Initial results:
Legacy image: 36 HIGH/CRITICAL findings.
Original hardened image: 20 HIGH/CRITICAL findings.

Cause:
Outdated packages and container base images.

Correction:
Replaced Alpine 3.20 with Alpine 3.23.
Upgraded installed packages.
Preserved non-root UID 10001.

Verification:
Trivy HIGH/CRITICAL gate with ignore-unfixed enabled.

Result:
Zero findings under the required scan gate.

Evidence:
reports/image-remediation.json
evidence/task3-remediation.sha256

## Incident 07 - Task 4: Admission test configuration

Error:
A privileged-container test also specified an
incompatible privilege-escalation setting.

Cause:
Kubernetes rejected the invalid configuration before
the intended Gatekeeper test could be evaluated.

Correction:
Corrected the negative-test manifest.

Result:
Gatekeeper independently rejected the privileged
container. Security policies were not weakened.

Evidence: evidence/task4/

## Incident 08 - Task 5: Kyverno helper image

Error:
The original Bitnami kubectl helper image was
unavailable.

Correction:
Built a replacement helper using kubectl 1.30.4
and a supported Alpine base.

Replacement:
shop/kyverno-kubectl:1.30.4

Result:
Kyverno controllers and policy generation operational.

Evidence:
tools/kyverno-kubectl/
evidence/task5/

## Incident 09 - Task 5: DNS verification behavior

Error:
The original test expected curl exit code 6,
but the observed DNS timeout returned exit code 28.

Correction:
Distinguished DNS-resolution failure from connection
timeout using actual curl diagnostics.

Result:
Both name-based and direct-IP denial verified.

Network policies were not weakened.

Evidence: evidence/task5/

## Incident 10 - Task 6.1: Cache inspection permission

Error:
Permission denied while inspecting APT cache storage.

Correction:
Used sudo for cache inspection and apt-get clean.

Result:
Available storage verified.
Provider services preserved.

## Incident 11 - Task 6.4: Bash syntax error

Error:
An extra double quote in an echo statement caused
the Bash continuation prompt.

Correction:
Cancelled the incomplete command with Ctrl+C.
Removed the extra quotation mark.
Executed corrected network-policy and deployment blocks.

Result:
Four required NetworkPolicies installed.
Secure application deployment successful.

## Incident 12 - Task 6.6: HTTPS response failure

Original error:
curl: (56) OpenSSL SSL_read: SSL_ERROR_SYSCALL, errno 0

Investigation:
DNS resolution succeeded.
TLS 1.3 handshake succeeded.
HTTP 200 and the expected JSON body were received.
The response lacked Content-Length.

Correction:
Added the Content-Length response header.
Preserved original application source.
Built a patched non-root image.
Repeated the Trivy image security gate.

Result:
Correctly framed HTTPS responses completed successfully.

Evidence:
app/runtime-fix/app.py
evidence/task6/https-source-remediation.diff
evidence/task6/https-remediation.txt

## Incident 13 - Task 6.6: Cached Kubernetes image

Original output:
PASS: Image already available: shop/api:1.0.0

Investigation:
The runtime source checksum did not match the
patched application source.

Confirmed cause:
The import helper skipped an existing cached tag.

Correction:
Imported the patched image under a distinct tag:
shop/api:1.0.0-httpfix

Updated the Deployment using the restricted CI identity.
Retained shop/api:1.0.0 for the original validator.

Result:
Running application source checksum matched.
HTTPS requests succeeded.
Original validator compatibility preserved.

Evidence:
evidence/task6/runtime-source-verification.txt
evidence/task6-https-remediation.sha256

## Incident 14 - Task 7.1: Falco initialization failure

Original error:
Error: Initialization issues during scap_init

Original environment:
Falco 0.38.2
Helm chart 4.8.1
Linux kernel 7.0.0-1014-aws

Observed behavior:
Rules loaded successfully.
Modern eBPF initialization failed.
Falco entered CrashLoopBackOff.

Correction:
Upgraded Falco to 0.45.2.
Upgraded Helm chart to 9.2.2.
Configured the K3s CRI socket.
Preserved the original custom rule and modern eBPF.

Result:
Falco Pod 2/2 Running.
Three custom secret-access alerts.
Three interactive-shell alerts.
Zero custom alerts during five legitimate requests.

The exact underlying kernel incompatibility was not
isolated, but the version upgrade resolved the failure.

Evidence:
evidence/task7/original-release/
evidence/task7/compatibility-remediation.txt
reports/falco-runtime-security.json

## Incident 15 - Challenge 2: Additive network policies

Observed limitation:
An empty Kubernetes quarantine policy did not override
existing policies permitting application traffic.

Correction:
Implemented Calico GlobalNetworkPolicy with order 10
and explicit ingress and egress Deny actions.

Result:
Previously allowed Service traffic blocked.
Direct Pod IP traffic blocked.
Application connectivity restored after authorized
removal of the quarantine label.

Evidence:
docs/QUARANTINE.md
evidence/challenge2/

## Incident 16 - Challenge 3.3: Authentication test

Original failure:
Incorrect-password verification stopped with exit code 1.

Initial hypothesis:
PostgreSQL might permit trusted loopback authentication.

Investigation:
PostgreSQL was already enforcing SCRAM-SHA-256
for IPv4 and IPv6 loopback TCP connections.

The suspected trust-authentication cause was not confirmed.

Correction:
Used a directly verified negative authentication test.
Preserved the authentication configuration and diagnostics.

Result:
Invalid password rejected.
Valid dynamic credential accepted.
Automatic rotation verified over six minutes.
Expired credential rejected without manual revocation.

Evidence:
evidence/challenge3/auth-recovery/
evidence/challenge3/auth-investigation-conclusion.txt
reports/dynamic-credentials-security.json

## Final engineering acceptance

Main tasks: 8/8 completed.
Challenge extensions: 3/3 completed.
Original validator: 22 passed, 0 failed.
Engineering graphics: 30/30 generated and verified.

The original validator was not weakened or modified
to manufacture a successful result.

## Publication security

Original error evidence must be reviewed for credentials,
private keys, authentication tokens and sensitive
infrastructure details before publication.

Author: Tariq Hussain
