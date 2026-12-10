#!/usr/bin/env bash

export LAB="$HOME/aiops-lab"
export PATH="$LAB/bin:$PATH"
export PYTHONUNBUFFERED=1
export OMP_NUM_THREADS=2
export MKL_NUM_THREADS=2
export CHECKPOINT_DISABLE=1
export KUBECONFIG="$HOME/.kube/aiops-sec.yaml"
