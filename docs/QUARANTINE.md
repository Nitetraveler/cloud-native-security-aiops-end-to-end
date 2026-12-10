# Automated SOC Containment

Author: Tariq Hussain

## Detection

Isolation Forest identifies anomalous five-minute workload
activity windows using live Falco security events.

## Least-privilege response

The soc-responder ServiceAccount has get and patch permissions
on Pods in namespace shop. It cannot delete or exec into Pods,
read Secrets, create deployments, or patch other namespaces.

## Kubernetes NetworkPolicy limitation

Kubernetes NetworkPolicies are additive. An empty ingress and
egress policy cannot override another matching policy that
explicitly permits traffic.

This limitation was demonstrated experimentally: the
client-allowed Pod successfully reached shop-api even after
quarantine-isolate selected the flagged workload.

## Calico remediation

The Calico GlobalNetworkPolicy aiops-quarantine-deny uses
order 10 with explicit ingress and egress Deny actions.

Its selector matches only workloads in the shop namespace
with quarantine=true.

The early explicit deny takes precedence over the later
Kubernetes allow policies.

## Verification

The previously authorized client was blocked through both
the Service address and direct application Pod IP.

The responder was unable to delete or exec into Pods.

## Controlled recovery

The quarantine label was removed by the administrator after
successful containment verification. Normal application
connectivity was restored.

Both quarantine policies remain installed, ready for future
flagged workloads. They match no Pods after recovery.

This controlled release is required to continue the dynamic
database credentials challenge and original lab validator.

## Operational limitation

The responder labels workloads based on anomaly scores.
An anomaly score is not proof of compromise. Production
deployments should include approval, target identity checks,
incident tracking and rollback controls before containment.
