import hashlib,json,re
LIMIT=65536
FIELDS={"schema","claim_id","statement","evidence_class","limitations","authority"}
def pairs(items):
    row={}
    for k,v in items:
        if k in row:
            raise ValueError("DUPLICATE_KEY")
        row[k]=v
    return row
def canonical(obj):
    return json.dumps(obj,sort_keys=True,ensure_ascii=True,separators=(",",":"),allow_nan=False).encode("ascii")
def sha(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()
def validate(obj):
    if type(obj) is not dict or set(obj)!=FIELDS or obj["schema"]!="fibfinity369.claim.v1":
        raise ValueError("SCHEMA")
    if obj["authority"]!="none" or obj["evidence_class"] not in ("PROPOSED","UNRESOLVED","BLOCKED"):
        raise ValueError("AUTHORITY_OR_CHECKER_REQUIRED")
    if type(obj["claim_id"]) is not str or not re.fullmatch(r"[ABCF][0-9]{2}",obj["claim_id"]):
        raise ValueError("CLAIM_ID")
    if type(obj["statement"]) is not str or not 1<=len(obj["statement"])<=4000:
        raise ValueError("STATEMENT")
    if type(obj["limitations"]) is not list or len(obj["limitations"])>20 or any(type(x) is not str or len(x)>500 for x in obj["limitations"]):
        raise ValueError("LIMITATIONS")
    return {"canonical_sha256":sha(obj),"status":"STRUCTURE_ONLY","authority":"none"}
def read(path):
    with path.open("rb") as f:
        raw=f.read(LIMIT+1)
    if len(raw)>LIMIT: raise ValueError("SIZE_LIMIT")
    try:
        return validate(json.loads(raw.decode("utf-8"),object_pairs_hook=pairs))
    except (RecursionError,UnicodeError) as exc:
        raise ValueError("ENCODING_OR_DEPTH") from exc
