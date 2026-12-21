#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../formal"
test "$(lean --version | grep -c '4.19.0.*6caaee842e94')" = 1
python - <<'PY'
import json,subprocess
from pathlib import Path
lock=json.loads(Path("lake-manifest.json").read_bytes())
for dep in lock["packages"]:
    p=Path(".lake/packages",dep["name"])
    got=subprocess.check_output(["git","-C",str(p),"rev-parse","HEAD"],text=True).strip()
    if got!=dep["rev"]:
        raise SystemExit("Dependency revision mismatch: "+dep["name"])
    dirty=subprocess.check_output(["git","-C",str(p),"status","--porcelain","--untracked-files=no"],text=True)
    if dirty:
        raise SystemExit("Tracked dependency source is dirty: "+dep["name"])
PY
lake build FibInfinityProofs
work=$(mktemp -d)
trap 'rm -f "$work/audit.txt" "$work/negative.txt"; rmdir "$work"' EXIT
lake env lean -E warning Audit.lean | tee "$work/audit.txt"
python ../scripts/check_lean_audit.py "$work/audit.txt" audit-obligations.json
for path in ScopeCoreNegative.lean.txt ScopeExtendedNegative.lean.txt; do
    if lake env lean --stdin <"$path" >"$work/negative.txt" 2>&1; then
        echo "Incorrect claims unexpectedly accepted: $path" >&2
        exit 1
    fi
    cat "$work/negative.txt"
    test "$(grep -c 'error:' "$work/negative.txt")" = 3
done
