"""Draft diagnostic report from validated intake and scoped evidence declarations."""
import hashlib
import json
from intake import assess_intake, require, text

def build_report(intake, observations):
    base=assess_intake(intake)
    profile=base["profile"]["record"]
    require(isinstance(observations,list),"observations")
    rows={}
    for row in observations:
        require(isinstance(row,dict) and set(row)=={"requirement","scope_id","capability_id","revision","verdict","evidence_ref","finding"},"observation fields")
        key=row["requirement"]
        require(key in profile["applicable"] and key not in rows,"invalid or duplicate requirement")
        require(all(row[k]==base[k] for k in ("scope_id","capability_id","revision")),"scope or revision mismatch")
        require(row["verdict"] in {"PASS","FAIL","BLOCKED","UNKNOWN"} and text(row["finding"]),"invalid observation")
        require(row["evidence_ref"] is None or text(row["evidence_ref"]),"evidence reference")
        require(row["verdict"] not in {"PASS","FAIL"} or text(row["evidence_ref"]),"evidence required")
        rows[key]=row
    findings=[]
    for key,reason in sorted(profile["applicable"].items()):
        row=rows.get(key)
        findings.append({"requirement":key,"applicability_reason":reason,"declared_verdict":row["verdict"] if row else "UNKNOWN",
                         "finding":row["finding"] if row else "Evidence not supplied",
                         "evidence_ref":row["evidence_ref"] if row else None,"verified":False})
    digest=hashlib.sha256(json.dumps({"intake":intake,"observations":observations},sort_keys=True,ensure_ascii=False).encode()).hexdigest()
    return {"schema":"SERVICE-DIAGNOSIS-DRAFT-v0.1","scope_id":base["scope_id"],"organization_ref":base["organization_ref"],
            "capability_id":base["capability_id"],"revision":base["revision"],"purpose":intake["purpose"],"baseline":intake["baseline"],
            "status":"UNASSESSED","decision":"HOLD","input_sha256":digest,"findings":findings,
            "excluded":profile["excluded"],"undetermined":base["profile"]["undetermined"],"unknowns":intake["unknowns"],
            "intake_reasons":base["reasons"],"authorization_verified":False,"implementation_authorized":False,
            "review":"INDEPENDENT_REVIEW_REQUIRED","limitations":"Declarations only; evidence references do not authenticate evidence. No readiness score or certification."}
