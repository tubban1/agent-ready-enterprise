"""Offline candidate planning composition. Never reads resource files or grants access."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CR = frozenset(re.findall(r"^\| (CR-\d\d)\b", (ROOT/"methodology/COMMON_REQUIREMENTS.md").read_text(encoding="utf-8"), re.M))
PERMITTED = {"public", "owner-authorized", "restricted", "unknown", "denied"}
EFFECTS = {"read", "draft", "write", "dispatch", "physical", "unknown"}
TECH = {"MCP_V55", "NATIVE_PILOT", "ADOPTER", "none"}
RISK = {"low", "moderate", "elevated", "unknown"}
def require(ok, detail):
    if not ok:
        raise ValueError(detail)
def text(x):
    return isinstance(x, str) and bool(x.strip())
def unique(values):
    return isinstance(values, list) and all(text(v) for v in values) and len(set(values)) == len(values)
def compose(record):
    required={"id","revision","owner","reviewer","primary_domain","secondary_domains","context","condition","resources","transitions","applicable","excluded","technical_assessments","domain_references","conflicts","release"}
    require(isinstance(record,dict) and set(record)==required,"missing or unknown input fields")
    for k in ("id","revision","owner","reviewer","primary_domain","release"):
        require(text(record[k]),"missing "+k)
    require(re.fullmatch(r"dom:[a-z][a-z0-9-]*",record["primary_domain"]),"domain syntax")
    secondary=record["secondary_domains"]
    require(unique(secondary) and record["primary_domain"] not in secondary and all(re.fullmatch(r"dom:[a-z][a-z0-9-]*",d) for d in secondary),"invalid secondary domain")
    require(unique(record["domain_references"]),"invalid domain references")
    context=record["context"]
    require(isinstance(context,dict) and set(context)=={"scale","audience","effect","risk","data_classification"} and all(text(v) for v in context.values()),"context fields")
    require(context["audience"] in PERMITTED and context["effect"] in EFFECTS and context["risk"] in RISK,"invalid context")
    condition=record["condition"]
    require(isinstance(condition,dict) and set(condition)==set("CATEPBK") and all(text(v) for v in condition.values()),"record C/A/T/E/P/B/K")
    resources=record["resources"]
    require(isinstance(resources,list) and resources,"missing resource inventory")
    for res in resources:
        require(isinstance(res,dict) and set(res)=={"id","form","owner","revision","access","source_ref"} and all(text(v) for v in res.values()) and res["access"] in PERMITTED,"resource fields")
    ids=[r["id"] for r in resources]
    require(unique(ids),"duplicate resource id")
    transitions=record["transitions"]
    require(isinstance(transitions,list) and transitions,"missing transitions")
    for t in transitions:
        require(isinstance(t,dict) and set(t)=={"id","interaction","resources","effect","owner","acceptance"} and all(text(t[k]) for k in ("id","interaction","owner","acceptance")) and t["effect"] in EFFECTS,"transition fields")
        require(unique(t["resources"]) and bool(t["resources"]) and set(t["resources"])<=set(ids),"unknown transition resource")
    require(unique([t["id"] for t in transitions]),"duplicate transition")
    require(set(ids)=={i for t in transitions for i in t["resources"]},"unbound resource")
    applicable,excluded=record["applicable"],record["excluded"]
    for m in (applicable,excluded):
        require(isinstance(m,dict) and set(m)<=CR and all(text(v) for v in m.values()),"unknown CR or missing rationale")
    require(not set(applicable)&set(excluded),"overlapping CR")
    unknown=sorted(CR-set(applicable)-set(excluded))
    assessments=record["technical_assessments"]
    require(isinstance(assessments,list) and assessments,"state technical assessment or none")
    for a in assessments:
        require(isinstance(a,dict) and set(a)=={"target","profile","revision","reason"} and all(text(v) for v in a.values()) and a["profile"] in TECH,"technical profile reference")
    require(unique(record["conflicts"]),"invalid conflicts")
    reasons=[]
    if record["conflicts"]: reasons.append("unresolved conflicts")
    if context["audience"] in {"unknown","denied"} or any(r["access"] in {"unknown","denied"} for r in resources):reasons.append("authority unknown or denied")
    if context["effect"] in {"write","dispatch","physical","unknown"} or any(t["effect"] in {"write","dispatch","physical","unknown"} for t in transitions):reasons.append("consequential effect needs separate authorization and verification")
    if context["risk"] in {"elevated","unknown"}:reasons.append("elevated or unknown risk")
    # Critical common questions cannot be excluded as a shortcut to enablement.
    if {"CR-06","CR-09","CR-13"}-set(applicable):reasons.append("critical applicability unresolved or excluded")
    if unknown:reasons.append("requirement applicability undecided")
    return {"status":"CANDIDATE_PLANNING_ONLY","decision":"HOLD" if reasons else "NOT_RUN",
            "reasons":reasons,"record":record,"resource_forms":sorted({r["form"] for r in resources}),
            "interactions":sorted({t["interaction"] for t in transitions}),
            "undetermined":unknown,"evidence_status":"NOT_RUN","review_status":"PENDING",
            "method":"Agent-Ready P0.5 candidate composition v0.1",
            "requirement_source":"methodology/COMMON_REQUIREMENTS.md"}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("inventory",type=Path);p.add_argument("--out",type=Path);args=p.parse_args()
    result=compose(json.loads(args.inventory.read_text(encoding="utf-8")))
    encoded=json.dumps(result,ensure_ascii=False,indent=2)+"\n"
    if args.out:
        with args.out.open("x",encoding="utf-8") as f:f.write(encoded)
    else: print(encoded,end="")
if __name__=="__main__":main()
