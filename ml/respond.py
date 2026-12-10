#!/usr/bin/env python3
"""Least-privilege SOC containment responder."""

import argparse
import csv
import json
import re
import subprocess
from pathlib import Path

IDENTITY = "system:serviceaccount:shop:soc-responder"
CONTEXT = "k3d-aiops-sec"


def kubectl(*args):
    result = subprocess.run(
        [
            "kubectl",
            "--context", CONTEXT,
            "--as", IDENTITY,
            "-n", "shop",
            *args
        ],
        check=True,
        text=True,
        capture_output=True
    )
    return result.stdout


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input",
        default=str(
            Path(__file__).with_name("live_scored.csv")
        )
    )
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()

    targets = set()

    with open(args.input, newline="") as fh:
        for row in csv.DictReader(fh):
            if row["ns"] != "shop":
                continue

            if row["flag"].strip().lower() not in {
                "true", "1"
            }:
                continue

            pod = row["pod"]

            if not re.fullmatch(
                r"[a-z0-9]([-a-z0-9.]*[a-z0-9])?",
                pod
            ):
                raise ValueError("Invalid Pod name")

            targets.add(pod)

    if not targets:
        raise RuntimeError("No flagged shop Pods")

    for pod in sorted(targets):
        current = json.loads(
            kubectl("get", "pod", pod, "-o", "json")
        )

        print(
            f"Flagged workload: shop/{pod}"
        )

        if not args.apply:
            print("PLAN: quarantine=true")
            continue

        kubectl(
            "label", "pod", pod,
            "quarantine=true", "--overwrite"
        )

        current = json.loads(
            kubectl("get", "pod", pod, "-o", "json")
        )

        assert (
            current["metadata"]["labels"]
            .get("quarantine") == "true"
        )

        print(
            f"PASS: shop/{pod} labeled quarantine=true"
        )

    print("Flagged targets:", len(targets))


if __name__ == "__main__":
    main()
