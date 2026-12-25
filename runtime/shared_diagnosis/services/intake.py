"""Shared service intake validation; pure function, no access or readiness grant."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"toolkit"))
from profile import compose, require, text, unique

def assess_intake(record):
    require(isinstance(record,dict) and set(record)=={"organization_ref","scope_id","purpose","baseline","authorization_ref","unknowns","profile"},"intake fields")
    for k in ("organization_ref","scope_id","purpose","baseline"):
        require(text(record[k]),"missing "+k)
    require(record["authorization_ref"] is None or text(record["authorization_ref"]),"authorization reference")
    require(unique(record["unknowns"]),"unknowns")
    result=compose(record["profile"])
    reasons=list(result["reasons"])
    if not record["authorization_ref"]: reasons.append("authorization not supplied")
    if record["unknowns"]: reasons.append("unresolved intake information")
    return {"scope_id":record["scope_id"],"organization_ref":record["organization_ref"],
            "capability_id":result["record"]["id"],"revision":result["record"]["revision"],
            "status":"UNASSESSED","decision":"HOLD" if reasons else "REVIEW_REQUIRED",
            "reasons":reasons,"profile":result,"authorization_verified":False,
            "implementation_authorized":False,"evidence_status":"NOT_RUN"}
