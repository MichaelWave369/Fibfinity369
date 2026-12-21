"""Check actual compiler output against the expected obligations and axiom policy."""
import argparse
import json
from pathlib import Path
import re
from hashlib import sha256

ALLOWED={"propext","Classical.choice","Quot.sound"}
RE=re.compile(r"'([A-Za-z0-9_.]+)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])")
def verify(raw,expected):
    found={}
    for m in RE.finditer(raw):
        name=m.group(1)
        if name in found:
            raise ValueError(f"duplicate axiom line: {name}")
        deps={a.strip() for a in (m.group(3) or "").split(",") if a.strip()}
        if not deps<=ALLOWED:
            raise ValueError(f"nonfoundational axioms for {name}: {sorted(deps-ALLOWED)}")
        found[name]=sorted(deps)
    if set(found)!=set(expected) or re.search(r"\b(error|sorryAx)\b",raw):
        raise ValueError("missing/unexpected theorem or compiler error")
    return found

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("log",type=Path)
    p.add_argument("expected",type=Path)
    a=p.parse_args()
    raw=a.log.read_bytes()
    expected=json.loads(a.expected.read_text(encoding="utf-8"))
    try:
        verdict=verify(raw.decode("utf-8"),expected)
    except ValueError as e:
        p.error(str(e))
    print(json.dumps({"toolchain":"Lean v4.19.0","log_sha256":sha256(raw).hexdigest(),"dependencies":verdict,"authority":"none"},sort_keys=True))
if __name__=="__main__": main()
