"""Capture a read-only snapshot from an explicitly selected Kubernetes context."""

import argparse
import shlex
import subprocess
from datetime import UTC, datetime
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--context", required=True)
    parser.add_argument("--namespace", default="idea-validator")
    parser.add_argument("--deployment", default="m1-gateway")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    prefix = ["kubectl", "--context", args.context, "--namespace", args.namespace, "--request-timeout=10s"]
    deployment = f"deployment/{args.deployment}"
    commands = (
        ["get", "pods", "-o", "wide"],
        ["get", deployment, "-o", "custom-columns=NAME:.metadata.name,READY:.status.readyReplicas,IMAGE:.spec.template.spec.containers[*].image"],
        ["rollout", "history", deployment],
        ["rollout", "status", deployment, "--watch=false"],
        ["get", "networkpolicy"],
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    failed = False
    with args.output.open("x", encoding="utf-8") as report:
        print(f"Kubernetes evidence snapshot (UTC): {datetime.now(UTC).isoformat()}", file=report)
        for command in commands:
            invocation = prefix + command
            print(f"\n$ {shlex.join(invocation)}", file=report)
            try:
                result = subprocess.run(
                    invocation, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                    encoding="utf-8", errors="replace", timeout=20, check=False,
                )
            except (OSError, subprocess.TimeoutExpired) as error:
                print(f"Capture failed: {error}", file=report)
                failed = True
                continue
            print(result.stdout.rstrip(), file=report)
            print(f"Exit code: {result.returncode}", file=report)
            failed |= result.returncode != 0

    print(f"Kubernetes snapshot saved to {args.output}")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
