"""Generate/validate local evidence register. No automatic PASS or enterprise score."""
import argparse,json,re
from pathlib import Path
from .runner import ROOT,read_json,write_json

def template(scope):
    if not scope.strip(): raise ValueError("scope required")
    reg=read_json(ROOT/"fixtures/criteria.json")
    return {"scope_id":scope,"schema":"AENT-EVIDENCE-REGISTER-DRAFT-v0.1","status":"UNASSESSED","review":"PENDING","enterprise_claim":"NONE","criteria":[
        {"criterion_id":id,"domain":v["domain"],"name":v["name"],"applicability":"UNKNOWN","applicability_reason":"","planned_cases":[],"evidence_refs":[],"observed_status":"NOT_ATTEMPTED","verdict":"UNKNOWN","risk_gate":"UNKNOWN","reviewer":None,"conflict":"UNKNOWN","review_record":None,"notes":""}
        for id,v in sorted(reg.items())],"engineering_refs":[]}

def validate(record):
    reg=read_json(ROOT/"fixtures/criteria.json")
    issues=[]; candidates=record.get("criteria",[])
    if record.get("schema")!="AENT-EVIDENCE-REGISTER-DRAFT-v0.1" or not str(record.get("scope_id","")).strip(): issues.append("schema/scope missing")
    if sorted(x.get("criterion_id","") for x in candidates)!=sorted(reg): issues.append("criterion registry mismatch")
    for r in candidates:
        id=r.get("criterion_id")
        if id not in reg: continue
        v=r.get("verdict")
        if r.get("domain")!=reg[id]["domain"]: issues.append(id+": domain mismatch")
        if v not in {"UNKNOWN","BLOCKED","FAIL","PASS","NOT_APPLICABLE"}: issues.append(id+": invalid verdict")
        if r.get("applicability") not in {"UNKNOWN","YES","NO"}: issues.append(id+": invalid applicability")
        if v=="NOT_APPLICABLE" and (r.get("applicability")!="NO" or not r.get("applicability_reason")): issues.append(id+": applicability rationale required")
        refs=r.get("evidence_refs",[])
        for e in refs:
            if not all(e.get(k) for k in ("artifact_id","artifact_sha256","classification","source","scope_id")) or e.get("scope_id")!=record.get("scope_id") or not re.fullmatch("[a-f0-9]{64}",str(e.get("artifact_sha256",""))):
                issues.append(id+": invalid evidence binding")
            if e.get("classification") not in {"SYNTHETIC","EXTERNAL_REPORTED","REAL_AUTHORIZED"}: issues.append(id+": invalid evidence classification")
        if v=="PASS":
            real=[e for e in refs if e.get("classification")=="REAL_AUTHORIZED"]
            if r.get("applicability")!="YES" or r.get("observed_status")!="ADJUDICATED" or not real or r.get("risk_gate")!="CLEAR":
                issues.append(id+": PASS requires actual scoped evidence and clear risk gate")
            if r.get("conflict")!="NONE_DECLARED" or not r.get("reviewer") or not r.get("review_record"):
                issues.append(id+": PASS requires independent review declaration and record")
        if v=="FAIL" and (not refs or r.get("observed_status")!="ADJUDICATED"): issues.append(id+": FAIL requires adjudicated evidence")
    if record.get("enterprise_claim")!="NONE" or record.get("status")!="UNASSESSED":
        issues.append("this prototype registers evidence, never issues an enterprise readiness decision")
    for e in record.get("engineering_refs",[]):
        if not all(e.get(k) for k in ("profile_id","profile_version","report_id","target_revision","scope_id","status","artifact_sha256","limitations")):
            issues.append("incomplete ARE evidence reference")
        if e.get("scope_id")!=record.get("scope_id"): issues.append("ARE reference scope mismatch")
    return issues

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest="cmd",required=True)
    g=sub.add_parser("init");g.add_argument("--scope",required=True);g.add_argument("--out",required=True,type=Path)
    v=sub.add_parser("validate");v.add_argument("--file",required=True,type=Path)
    a=p.parse_args()
    if a.cmd=="init":
        if a.out.exists(): p.error("refusing to overwrite evidence register")
        write_json(a.out,template(a.scope));print("Created 20 UNKNOWN candidate entries; no assessed enterprise.")
    else:
        issues=validate(read_json(a.file))
        print(json.dumps({"valid_structure":not issues,"issues":issues,"claim":"structural validation only, not independent evidence authentication"},ensure_ascii=False,indent=2))
        if issues: raise SystemExit(1)
if __name__=="__main__":main()
