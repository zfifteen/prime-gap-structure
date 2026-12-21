#!/usr/bin/env python3
"""Read-only regression checks for the square audit, independent of proof status."""
from pathlib import Path
import subprocess
import sys

from s1_counting_invariants import check_local_row
from sync_s1_sublemma import changes

HERE = Path(__file__).resolve().parent


def main():
    pending = changes()
    if pending:
        raise SystemExit("Out-of-date square audit in " + ", ".join(map(str, pending)))
    check_local_row()
    # The historical audit uses asserts. Ignore PYTHONOPTIMIZE for that child.
    subprocess.run(
        [sys.executable, "-I", str(HERE / "pgs_adversarial_audit_2026_12_18.py")],
        check=True, timeout=120,
    )
    sweep = subprocess.run(
        [sys.executable, str(HERE / "audit_square_branches.py"), "300"],
        check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120,
    )
    print(sweep.stdout, end="")
    if "Auditing square branches" not in sweep.stdout or "Gap: (" not in sweep.stdout:
        raise SystemExit("Missing square sweep results")
    if "BOUND VIOLATION" in sweep.stdout:
        raise SystemExit("Square bound failure in the finite sweep")
    print("PASS: synchronized excerpts, exact controls and finite square sweep.")


if __name__ == "__main__":
    main()
