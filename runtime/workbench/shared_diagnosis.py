"""Public synthetic integration only; no customer input or persistence."""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/"shared_diagnosis"
def synthetic_diagnosis(case,tasks,mapping):
    sys.path.insert(0,str(ROOT/"services"))
    from diagnosis_report import build_report
    from opportunities import opportunities
    if case not in ("opc","sme","manufacturing"):raise ValueError("Unknown public fixture")
    p=json.loads((ROOT/"toolkit/fixtures"/(case+".json")).read_text(encoding="utf-8"))
    i=dict(organization_ref="synthetic-org",scope_id="synthetic-"+case,purpose="bounded task",baseline="manual",authorization_ref=None,unknowns=[],profile=p)
    return {"fixture_class":"PUBLIC_SYNTHETIC","diagnosis":build_report(i,[]),"opportunities":opportunities(i,[],tasks,mapping),"implementation_authorized":False}
