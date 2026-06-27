#!/bin/bash
set -uo pipefail

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -q
status=$?

if [ "$status" -eq 0 ]; then
  reward=1
  passed=4
  failed=0
else
  reward=0
  passed=0
  failed=4
fi

printf "%s\n" "$reward" > /logs/verifier/reward.txt

python3 - "$passed" "$failed" <<'PY'
import json
import sys

passed = int(sys.argv[1])
failed = int(sys.argv[2])
summary = {
    "results": {
        "tool": {"name": "pytest"},
        "summary": {
            "tests": 4,
            "passed": passed,
            "failed": failed,
            "pending": 0,
            "skipped": 0,
            "other": 0,
            "start": 0,
            "stop": 0,
        },
        "tests": [],
    }
}
with open("/logs/verifier/ctrf.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, sort_keys=True)
    f.write("\n")
PY

exit "$status"
