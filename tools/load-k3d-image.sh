#!/usr/bin/env bash
set -euo pipefail

IMAGE="${1:?Specify image}"
NODE=k3d-aiops-sec-server-0
SOCKET=/run/k3s/containerd/containerd.sock

CTR=$(docker exec "$NODE" sh -c '
if test -x /var/lib/rancher/k3s/data/current/bin/ctr
then
    echo /var/lib/rancher/k3s/data/current/bin/ctr
else
    command -v ctr
fi
')

CRI=$(docker exec "$NODE" sh -c '
if test -x /var/lib/rancher/k3s/data/current/bin/crictl
then
    echo /var/lib/rancher/k3s/data/current/bin/crictl
else
    command -v crictl
fi
')

cri() {
    docker exec "$NODE" "$CRI" \
        --runtime-endpoint "unix://$SOCKET" \
        --image-endpoint "unix://$SOCKET" "$@"
}

echo "Checking: $IMAGE"

if cri inspecti "$IMAGE" >/dev/null 2>&1
then
    echo "PASS: Image already available: $IMAGE"
    exit 0
fi

if ! docker image inspect "$IMAGE" >/dev/null 2>&1
then
    docker pull --platform linux/amd64 "$IMAGE"
fi

if ! docker image save --platform linux/amd64 "$IMAGE" \
    | docker exec -i "$NODE" "$CTR" \
        --address "$SOCKET" \
        --namespace k8s.io \
        images import --platform linux/amd64 -
then
    echo "Trying direct CRI pull"
    cri pull "$IMAGE"
fi

if ! cri inspecti "$IMAGE" >/dev/null 2>&1
then
    cri pull "$IMAGE"
fi

cri inspecti "$IMAGE" >/dev/null

echo "PASS: Runtime image verified: $IMAGE"
