"""Basic catalogue integrity checks; not full JSON Schema or engineering review."""
import json
import math
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

DOMAINS = ("cameras","components","mechanisms","materials","analysis","manufacturing","experiments")
ID = re.compile(r"^[a-z][a-z0-9_-]*:[a-z0-9][a-z0-9._-]*$")
KINDS = set(["product","assembly","component_family","component_design","occurrence","specimen","mechanism","material","material_model","method","solver","experiment","requirement","example"])
STATES = set(["proposed","draft","measured","verified","qualified","retired"])
RELATIONS = set(["contains","instance_of","implements","uses","investigates","derived_from","supersedes","evidence_for","compatible_with"])
def string(x):
    return isinstance(x,str) and bool(x.strip())
def rev(x):
    return type(x) is int and x >= 1
def numeric(x):
    return type(x) in (int,float) and math.isfinite(x)
def local(root, x):
    if not string(x): return False
    p = Path(x)
    return not p.is_absolute() and ".." not in p.parts and (root/p).resolve().is_relative_to(root.resolve()) and (root/p).is_file()
def source(root, x):
    if not isinstance(x,dict) or not string(x.get("detail")) or not string(x.get("locator")): return False
    u = urlsplit(x["locator"])
    return (u.scheme in ("http","https") and bool(u.netloc)) or local(root,x["locator"])
def validate(root):
    root=Path(root)
    records, errors={}, []
    def err(p,m): errors.append(f"{p}: {m}")
    def evidence(p,x):
        c=x.get("evidence_class"); ss=x.get("sources")
        if not isinstance(c,str) or c not in set("AOMHISV"): err(p,"invalid evidence class")
        if not isinstance(ss,list) or (c!="H" and not ss) or not all(source(root,s) for s in ss):
            err(p,"missing or invalid evidence sources")
    def items(d,k):
        v=d.get(k)
        return [x for x in v if isinstance(x,dict)] if isinstance(v,list) else []
    for domain in DOMAINS:
        for path in sorted((root/domain).rglob("*.record.json")):
            p=path.relative_to(root)
            try:
                d=json.loads(path.read_text(encoding="utf-8"))
            except (ValueError,OSError) as e:
                err(p,str(e)); continue
            if not isinstance(d,dict):
                err(p,"not an object"); continue
            i,r=d.get("id"),d.get("revision")
            if not isinstance(i,str) or not ID.fullmatch(i) or not rev(r):
                err(p,"invalid id/revision"); continue
            key=(i,r)
            if key in records:
                err(p,"duplicate ID/revision"); continue
            records[key]=(p,d)
            if d.get("schema_version")!="0.1" or d.get("kind")!=i.split(":")[0] or i.split(":")[0] not in KINDS or d.get("status") not in STATES:
                err(p,"invalid kind, status or schema version")
            if not all(string(d.get(k)) for k in ("title","summary")): err(p,"missing title or summary")
            rights=d.get("rights")
            if not isinstance(rights,dict) or rights.get("status") not in ("pending","licensed","external","restricted") or not string(rights.get("note")) or "expression" not in rights or (rights.get("status")=="licensed" and not string(rights.get("expression"))):
                err(p,"invalid rights")
            for k in ("claims","links","artifacts"):
                if not isinstance(d.get(k),list) or len(items(d,k))!=len(d[k]): err(p,f"invalid {k} array")
            for c in items(d,"claims"):
                evidence(p,c)
                if not string(c.get("statement")): err(p,"missing statement")
                if "quantity" in c:
                    q=c["quantity"]
                    if not isinstance(q,dict) or not numeric(q.get("value")) or not string(q.get("unit")) or not string(q.get("uncertainty_note")) or "uncertainty" not in q or (q["uncertainty"] is not None and (not numeric(q["uncertainty"]) or q["uncertainty"]<0)):
                        err(p,"invalid quantity or uncertainty")
            for a in items(d,"artifacts"):
                if not local(root,a.get("path")) or not string(a.get("role")) or not string(a.get("description")): err(p,"missing or invalid artifact")
    for key,(p,d) in records.items():
        for l in items(d,"links"):
            evidence(p,l)
            relation=l.get("relation"); t=l.get("target")
            if relation not in RELATIONS or not string(l.get("scope")) or not string(l.get("assertion")): err(p,"invalid relationship or scope")
            if not isinstance(t,dict) or not isinstance(t.get("id"),str) or not rev(t.get("revision")):
                err(p,"invalid reference"); continue
            target=(t["id"],t["revision"])
            if target not in records: err(p,"unresolved reference "+str(target))
            if target==key: err(p,"self reference")
            if relation=="supersedes" and (target[0]!=key[0] or target[1]>=key[1]): err(p,"invalid supersedes")
            if relation=="compatible_with" and l.get("evidence_class")!="V": err(p,"compatibility requires validated evidence")
        if d.get("status")=="qualified" and not any(c.get("evidence_class")=="V" for c in items(d,"claims")): err(p,"qualified record lacks validated claim")
    return records,errors

if __name__=="__main__":
    records,errors=validate(Path(__file__).resolve().parents[1])
    print(f"{len(records)} records; {len(errors)} catalogue errors")
    for e in errors: print(e,file=sys.stderr)
    sys.exit(bool(errors))
