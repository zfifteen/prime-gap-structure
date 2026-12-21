#!/usr/bin/env bash
# Capture the real exit code even if a regression fails.
set -euo pipefail
scripts=$(cd "$(dirname "$0")" && pwd)
scratch=$(mktemp -d "${TMPDIR:-/tmp}/pgs-square.XXXXXXXX")
printf 'Square audit evidence in %s\n' "$scratch"
git -C "$scripts" status --porcelain > "$scratch/git.txt"
status=0
python3 "$scripts/verify_s1_lemma.py" > "$scratch/gate.txt" 2>&1 || status=$?
printf '%s\n' "$status" > "$scratch/gate.exit"
cat "$scratch/gate.txt"
exit "$status"
