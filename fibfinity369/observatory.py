"""Same-origin offline Observatory. REST values wrap exact integers/rationals as strings."""
import argparse
from contextlib import closing
from fractions import Fraction
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import re

from . import analytic, coupling, domains, gears, lattice, pockets, scalar
from .evidence import canonical, pairs, sha
from .verification import represent
ROOT=Path(__file__).resolve().parent.parent
PAYLOAD=32768
DECIMAL=re.compile(r"-?(?:0|[1-9][0-9]{0,8})\Z")
STATIONS=("line","foundry","plane","tensor","paths","coupling","pockets","complex","vault")

def integer(s,lo,hi):
    if type(s) is not str or not DECIMAL.fullmatch(s):
        raise ValueError("Use a bounded decimal integer.")
    n=int(s)
    if not lo<=n<=hi:
        raise ValueError(f"Value outside {lo}…{hi}.")
    return n

def exact(o):
    if type(o) is Fraction:
        return [str(o.numerator),str(o.denominator)]
    if type(o) is int: return str(o)
    if type(o) in (tuple,list): return [exact(x) for x in o]
    if type(o) is dict: return {k:exact(v) for k,v in o.items()}
    return o

def _fields(data,*fields):
    if set(data)!=set(fields) or any(type(v) is not str or len(v)>150 for v in data.values()):
        raise ValueError("Unexpected controls.")

def evaluate(station,d):
    if type(d) is not dict: raise ValueError("Missing parameters.")
    if station=="line":
        _fields(d,"index")
        n=integer(d["index"],-4096,4096)
        actual=scalar.state(n)
        if actual!=scalar.iterative(n) or actual!=scalar.apply(scalar.power(n),(1,0)):
            raise RuntimeError("Exact engines disagree. No result shown.")
        return {"index":n,"value":actual[1],"state":actual,"orientation":"odd / flips" if n%2 else "even / preserves",
                "previous_next":scalar.values(max(-4096,n-3),min(4096,n+3)),"method":"doubling cross-checked by iteration and matrix power"}
    if station=="foundry":
        _fields(d,"a","b","seed0","seed1","index","domain","modulus")
        domain=domains.Domain(d["domain"],integer(d["modulus"],2,16) if d["domain"]=="Zm" else None)
        def cell(s):
            if d["domain"]=="Q" and "/" in s:
                bits=s.split("/")
                if len(bits)!=2: raise ValueError("Use numerator/denominator.")
                return Fraction(integer(bits[0],-1000,1000),integer(bits[1],1,1000))
            return integer(s,-1000,1000)
        aa,bb,s0,s1=(cell(d[k]) for k in ("a","b","seed0","seed1"))
        instance=domains.Recurrence(domain,aa,bb,s0,s1)
        ans={"domain":d["domain"],"determinant":instance.determinant,"inverse":None,"state":None,"cycle":None}
        try:
            ans["inverse"]=instance.inverse()
        except domains.NonUnitError:
            ans["inverse_status"]="Nonunit: inverse unavailable on the full declared domain"
        try:
            ans["state"]=instance.state_at(integer(d["index"],-96,96))
        except domains.NonUnitError:
            ans["state_status"]="Negative step refused on this domain"
        if d["domain"]=="Zm":
            try:
                ans["cycle"]=instance.cycle(256)
            except domains.CycleBudgetError:
                ans["cycle_status"]="Budget reached"
        return ans
    if station=="plane":
        _fields(d,"family","radius","seeds")
        r=integer(d["radius"],1,8)
        family=d["family"]
        seeds=tuple(integer(v.strip(),-999,999) for v in d["seeds"].split(",")) if family=="seed-cube" else ()
        field=lattice.Field(family,2,seeds)
        _,grid=field.slice((1,0),(0,0),(-r,-r),(r,r))
        return {"cells":[[x,y,z] for (x,y),z in grid],"center":field.sample((0,0)),"seed_square":field.cube(),
                "rank":lattice.seed_rank_2d(field),"method":"exact axis recurrence; no inference from drawing"}
    if station=="tensor":
        _fields(d,"dimension","coordinates")
        size=integer(d["dimension"],1,9)
        if size not in (1,2,3,6,9): raise ValueError("Pick one declared dimension.")
        n=tuple(integer(v.strip(),-8,8) for v in d["coordinates"].split(","))
        t=tuple(range(1<<size))
        state=gears.coordinate(t,n)
        route=gears.trace(t,[(i,1 if k>0 else -1) for i,k in enumerate(n) for _ in range(abs(k))])
        if state!=route["state"]: raise RuntimeError("Factored/path disagreement.")
        return {"dimension":size,"projection":list(n[:3])+[0]*max(0,3-size),"basis_entries":len(state),"state_prefix":state[:16],
                "orientation":"local factors; whole tensor determinant differs","hidden_coordinates":n[3:],"projection_notice":"first three coordinate axes only"}
    if station=="paths":
        _fields(d,"mode","first","second")
        if d["mode"]=="shared":
            def run(s):
                ans=coupling.trace_path(tuple(s.split()))
                inv=coupling.trace_path(coupling.inverse_word(ans["word"]),ans["state"])
                return {"endpoint":ans["coordinate"],"state":ans["state"],"inverse_state":inv["state"],"history":ans["history"]}
        elif d["mode"]=="independent":
            mapping={"Q":(0,1),"Q-":(0,-1),"R":(1,1),"R-":(1,-1)}
            def run(s):
                tokens=s.split()
                if any(t not in mapping for t in tokens): raise ValueError("Use Q Q- R R-.")
                ans=gears.trace((1,2,3,4),[mapping[x] for x in tokens])
                back=gears.trace(ans["state"],ans["inverse"])
                return {"endpoint":ans["displacement"],"state":ans["state"],"inverse_state":back["state"]}
        else: raise ValueError("Choose a declared path mode.")
        a,b=run(d["first"]),run(d["second"])
        return {"mode":d["mode"],"first":a,"second":b,"same_endpoint":a["endpoint"]==b["endpoint"],
                "same_state":a["state"]==b["state"]}
    if station=="coupling":
        _fields(d,"a","b","c","radius","boundary")
        n=integer(d["radius"],1,9)
        w=tuple(integer(d[k],-5,5) for k in ("a","b","c"))
        v=integer(d["boundary"],-9,9)
        grid=coupling.forward_stencil(n,n,weights=w,x_axis=(v,)*(n+1),y_axis=(v,)*(n+1))
        return {"grid":grid,"corner":grid[-1][-1],"boundary":"both axes fixed","backward":"not inferred from local formula"}
    if station=="pockets":
        _fields(d,"size","observer","mode")
        n=integer(d["size"],3,9)
        root=pockets.fixture(n)
        edges=(pockets.Edge((),(0,),1),pockets.Edge((0,),(1,),1))
        updated=pockets.step(root,edges,mode=d["mode"])
        total,residual=pockets.fold(updated)
        if d["observer"]=="paired": rows=((0,1),(1,0))
        elif d["observer"]=="single": rows=((0,1),)
        elif d["observer"]=="duplicate": rows=((0,1),(0,1))
        else: raise ValueError("Choose an observer.")
        reading=pockets.observe(rows,(2,3))
        return {"pockets":[["root" if not k else ".".join(map(str,k)),v] for k,v in pockets.flatten(updated).items()],
                "fold_total":total,"residual":len(residual),"roundtrip":pockets.flatten(pockets.unfold(total,residual))==pockets.flatten(updated),
                "readings":reading,"collision_of_distinct_states":reading==pockets.observe(rows,(9,3)),
                "reconstruction":pockets.reconstruct(rows,reading,width=2)}
    if station=="complex":
        _fields(d,"real","imag","branch","digits")
        branch=integer(d["branch"],-5,5)
        digits=integer(d["digits"],16,80)
        return {"sample":analytic.numeric_receipt(d["real"],d["imag"],branch=branch,digits=digits),
                "residual":analytic.recurrence_receipt(d["real"],d["imag"],branch=branch,digits=digits),
                "half_branch_comparison":[analytic.numeric_receipt("0.5",branch=k,digits=digits) for k in (-1,0)],
                "spectrum":analytic.spectral_modes(branch=branch,digits=digits),"classification":"NUMERICALLY_SUPPORTED"}
    if station=="vault":
        _fields(d)
        audit=json.loads((ROOT/"evidence/c08-lean-audit.json").read_bytes(),object_pairs_hook=pairs)
        expected=json.loads((ROOT/"formal/audit-obligations.json").read_bytes(),object_pairs_hook=pairs)
        pins=json.loads((ROOT/"evidence/observatory-pins.json").read_bytes(),object_pairs_hook=pairs)
        if set(audit.get("dependencies",{}))!=set(expected) or audit.get("toolchain")!="Lean v4.19.0" or any(
                set(v)-{"propext","Classical.choice","Quot.sound"} for v in audit["dependencies"].values()):
            raise ValueError("Audit evidence changed.")
        if set(pins)!={"evidence/c08-lean-audit.json","formal/Audit.lean","formal/CoreEvidence.lean","formal/FibInfinityProofs.lean","formal/FibSeedInterpolation.lean","formal/FibSeedRational.lean","formal/FibTensorAxes.lean","formal/Kernel.lean","formal/MathlibKernel.lean","formal/ScopeExtended.lean","formal/ScopeIndependent.lean","formal/Signed.lean","formal/audit-obligations.json","formal/lake-manifest.json","formal/lean-toolchain"}:
            raise ValueError("Unexpected proof asset manifest.")
        for file,digest in pins.items():
            if sha256((ROOT/file).read_bytes()).hexdigest()!=digest:
                raise ValueError("Pinned proof source or receipt changed.")
        return {"audit":audit,"source_bindings":pins,"comparison":represent(),"proof_status":"Source-bound prior build receipt; no live prover invocation."}
    raise ValueError("Unknown station.")

def run(station,params):
    if station not in STATIONS: raise ValueError("Unknown station.")
    result={"schema":"fibfinity369.observation.v1","station":station,"inputs":params,"output":exact(evaluate(station,params)),"authority":"none"}
    return {"body":result,"sha256":sha(result)}

def replay(record):
    if type(record) is not dict or set(record)!={"body","sha256"} or sha(record["body"])!=record["sha256"]:
        raise ValueError("Snapshot digest mismatch.")
    row=record["body"]
    if type(row) is not dict or set(row)!={"station","schema","inputs","output","authority"} or row["authority"]!="none" or row["schema"]!="fibfinity369.observation.v1":
        raise ValueError("Unsupported snapshot.")
    actual=run(row["station"],row["inputs"])
    if canonical(actual)!=canonical(record): raise ValueError("Snapshot differs from the exact replay.")
    return actual

def make_handler(dist,port):
    allowed=f"127.0.0.1:{port}"
    origin="http://"+allowed
    class Handler(BaseHTTPRequestHandler):
        protocol_version="HTTP/1.0"
        def setup(self):
            self.request.settimeout(4)
            super().setup()
        def emit(self,status,body,content="application/json; charset=utf-8"):
            self.send_response(status)
            for name,value in (("Content-Type",content),("Content-Length",str(len(body))),("X-Content-Type-Options","nosniff"),
                 ("Content-Security-Policy","default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'"),("Cache-Control","no-store")):
                self.send_header(name,value)
            self.end_headers();self.wfile.write(body)
        def fail(self,status,error):
            self.emit(status,canonical({"error":error,"authority":"none"}))
        def do_GET(self):
            if self.headers.get_all("Host")!=[allowed]: return self.fail(403,"Host refused.")
            key=self.path
            if key in ("/","/observatory/"): key="/index.html"
            if key.startswith("/observatory/assets/"): key=key.removeprefix("/observatory")
            if key=="/index.html" or re.fullmatch(r"/assets/[A-Za-z0-9_.-]+\.(?:js|css)",key):
                file=dist/key.lstrip("/")
                if file.is_file():
                    mime={".html":"text/html",".js":"text/javascript",".css":"text/css"}[file.suffix]
                    return self.emit(200,file.read_bytes(),mime+"; charset=utf-8")
            return self.fail(404,"Resource does not exist.")
        def do_POST(self):
            if (self.path!="/api/evaluate" or self.headers.get_all("Host")!=[allowed] or
                self.headers.get_all("Origin")!=[origin] or self.headers.get_all("Content-Type")!=["application/json"]
                or self.headers.get_all("Transfer-Encoding")):
                return self.fail(403,"Only the same local browser origin is authorized.")
            try:
                lengths=self.headers.get_all("Content-Length")
                if not lengths or len(lengths)!=1 or not lengths[0].isdigit() or not 0<int(lengths[0])<=PAYLOAD:
                    return self.fail(400,"Payload budget exceeded.")
                d=json.loads(self.rfile.read(int(lengths[0])).decode("utf-8"),object_pairs_hook=pairs)
                if type(d) is not dict: raise ValueError("Request shape.")
                if set(d)=={"station","params"}: out=run(d["station"],d["params"])
                elif set(d)=={"replay"}: out=replay(d["replay"])
                else: raise ValueError("Request shape.")
                self.emit(200,canonical(out))
            except (ValueError,TypeError,KeyError,ArithmeticError,RecursionError,UnicodeError) as err:
                self.fail(400,str(err)[:240])
            except (OSError,RuntimeError):
                self.fail(503,"Local evidence or engines disagree; no result returned.")
    return Handler

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--port",type=int,default=8773)
    p.add_argument("--dist",type=Path,default=Path("site/dist"))
    args=p.parse_args()
    if not 1024<=args.port<=65535 or not (args.dist/"index.html").is_file():
        p.error("Build the Observatory first; use a nonprivileged port.")
    with closing(HTTPServer(("127.0.0.1",args.port),make_handler(args.dist,args.port))) as s:
        print(f"http://127.0.0.1:{args.port}/",flush=True)
        s.serve_forever()
if __name__=="__main__": main()
