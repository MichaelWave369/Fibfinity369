"""Read-only versioned ecosystem evidence. No actual writes or dispatch exist."""
import argparse
import json
from pathlib import Path
import re
from .evidence import canonical,pairs,sha
from .observatory import run,replay
from . import domains
MAX=32768
SOURCE_PINS={
 "Altermath":"9506ff78dec6e14b5006039b87cc34aba33d0bc9",
 "PhiEquivalence":"616e7675bf27bad38de5dfffe596c50f3b11d003",
 "PhiLemma":"548a55cd24540b4b7741bd5e245c0e9b9923367d",
 "PhiInfinitum":"86b8844136c84a321ddad206a66f8fbc944fc5eb",
 "PhiGenesis":"0ea4c24a3b0961fccf7d38cf2d8445e24df391bc",
 "PhiField":"c1d8d453c7cb3ae65fbcc2bed1236cc83dc69e90",
 "SuperPhiVessel":"74368e67fe59faecf42d1b9b6d752e9623981e10",
 "PhiMadaPrime":"c1fac41bdc6a3813e4da1bd86f7a0b3b1b92aef8",
 "PhiStream":"3dbffe98092bb17843c6ed3d4ff6b129c71a7436"}
IDS={"recurrence-spec","signed-path","observation","equivalence","proof-receipt","experiment","capability"}
FIXED_CLEAN={"network":False,"dispatch":False,"wallet":False,"external_writes":False}
SAFE_ID=re.compile(r"[A-Za-z0-9_.-]{1,64}\Z")

def bridge(source,kind,station,params):
    if source not in SOURCE_PINS or kind not in IDS: raise ValueError("UNSUPPORTED")
    witness=run(station,params)
    data={"schema":f"fibfinity369.{kind}.v1","source_system":source,"source_pin":SOURCE_PINS[source],
          "authority":"none","classification":"LOCAL_FIXTURE","permissions":dict(FIXED_CLEAN),
          "projection":{"method":"bounded Python reference","record":witness}}
    return {"body":data,"sha256":sha(data)}

def require(bundle):
    if type(bundle) is not dict or set(bundle)!={"body","sha256"} or sha(bundle["body"])!=bundle["sha256"]:
        raise ValueError("DIGEST")
    b=bundle["body"]
    if type(b) is not dict or set(b)!={"schema","source_system","source_pin","authority","classification","permissions","projection"}:
        raise ValueError("SHAPE")
    k=b["schema"]
    if type(k) is not str or k not in {f"fibfinity369.{s}.v1" for s in IDS} or type(b["source_system"]) is not str or b["source_system"] not in SOURCE_PINS:
        raise ValueError("VERSION_OR_SOURCE")
    if b["source_pin"]!=SOURCE_PINS[b["source_system"]] or b["authority"]!="none" or b["classification"]!="LOCAL_FIXTURE" or canonical(b["permissions"])!=canonical(FIXED_CLEAN):
        raise ValueError("SOURCE_OR_PERMISSION")
    p=b["projection"]
    if type(p) is not dict or set(p)!={"method","record"} or p["method"]!="bounded Python reference":
        raise ValueError("PROJECTION")
    record=replay(p["record"])
    return {"status":"LOCAL_FIXTURE_RECOMPUTED","native_protocol":"UNAVAILABLE","authority":"none","observation_digest":record["sha256"]}

def relationships():
    left=run("plane",{"family":"product","radius":"2","seeds":"0,1,1,2"})
    right=run("plane",{"family":"index-sum","radius":"2","seeds":"0,1,1,2"})
    def at(packet, x,y):
        return next(z for a,b,z in packet["body"]["output"]["cells"] if (a,b)==(x,y))
    return {"schema":"fibfinity369.equivalence-obligation.v1","authority":"none","kind":"observational",
            "source":left["sha256"],"target":right["sha256"],"assumptions":["bounded lattice samples","point evaluation"],
            "preserved_at_1_1":at(left,"1","1")==at(right,"1","1"),"lost_at_2_2":[at(left,"2","2"),at(right,"2","2")],
            "map":None,"inverse":None,"proof_reference":None,"status":"REFUTED_AS_UNRESTRICTED_VALUE_IDENTITY"}

def challenge():
    training=(0,1,2,3,4,5)
    holdout=(-7,-6,-3,6,8,11)
    candidates=[(a,b) for a in range(-2,3) for b in (-1,1)]
    cases=[]
    for name in ("fibonacci","pell","jacobsthal"):
        original=domains.Recurrence.named(name,domains.Q)
        target={i:original.value(i) for i in training+holdout}
        for a,b in candidates:
            guess=domains.Recurrence(domains.Q,a,b,target[0],target[1])
            cases.append({"target":name,"candidate":[str(a),str(b)],
                          "training_matches":str(sum(guess.value(i)==target[i] for i in training)),
                          "holdout_matches":str(sum(guess.value(i)==target[i] for i in holdout))})
    return {"schema":"fibfinity369.genesis-task.v1","authority":"none","kind":"bounded-enumeration",
            "training":training,"holdout":holdout,"cases":cases,
            "control":"Jacobsthal b=2 deliberately outside candidate search; do not claim transfer"}

def example():
    return bridge("Altermath","recurrence-spec","line",{"index":"-6"})

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("example","inspect","relationship","genesis"))
    p.add_argument("file",nargs="?",type=Path)
    a=p.parse_args()
    try:
        if a.action=="inspect":
            if a.file is None: raise ValueError("FILE_REQUIRED")
            with a.file.open("rb") as f: raw=f.read(MAX+1)
            if len(raw)>MAX: raise ValueError("SIZE_LIMIT")
            out=require(json.loads(raw.decode("utf-8"),object_pairs_hook=pairs))
        else:
            if a.file is not None: raise ValueError("UNEXPECTED_FILE")
            out={"example":example,"relationship":relationships,"genesis":challenge}[a.action]()
    except (OSError,ValueError,TypeError,RecursionError) as e:
        p.error(str(e))
    print(canonical(out).decode("ascii"))
if __name__=="__main__": main()
