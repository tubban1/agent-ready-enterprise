"""Public synthetic integration only; no customer input or persistence."""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/"shared_diagnosis"
def draft_diagnosis(intake,observations,task_scope,tasks,mapping):
    """Internal pure adapter; caller must establish disclosure authority before invocation."""
    if len(json.dumps([intake,observations,task_scope],allow_nan=False))>65536:raise ValueError("Diagnosis payload limit")
    if not isinstance(intake,dict) or not isinstance(observations,list) or len(observations)>14:raise ValueError("Diagnosis input shape")
    sys.path.insert(0,str(ROOT/"services"))
    from diagnosis_report import build_report
    from opportunities import opportunities
    return {"diagnosis":build_report(intake,observations),"opportunities":opportunities(intake,observations,tasks,mapping,task_scope),"implementation_authorized":False,"disclosure_verified":False}
def synthetic_diagnosis(case,tasks,mapping):
    sys.path.insert(0,str(ROOT/"services"))
    from diagnosis_report import build_report
    from opportunities import opportunities
    if case not in ("opc","sme","manufacturing"):raise ValueError("Unknown public fixture")
    p=json.loads((ROOT/"toolkit/fixtures"/(case+".json")).read_text(encoding="utf-8"))
    i=dict(organization_ref="synthetic-org",scope_id="synthetic-"+case,purpose="bounded task",baseline="manual",authorization_ref=None,unknowns=[],profile=p)
    return {"fixture_class":"PUBLIC_SYNTHETIC",**draft_diagnosis(i,[],None,tasks,mapping)}
