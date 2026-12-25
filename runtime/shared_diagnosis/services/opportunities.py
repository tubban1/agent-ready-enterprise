"""Draft opportunity selection; never approves a transformation."""
from diagnosis_report import build_report
from intake import require, text

def opportunities(intake, observations, tasks, crosswalk, task_scope=None):
    report=build_report(intake,observations)
    require(isinstance(tasks,dict) and isinstance(crosswalk,dict) and set(tasks)==set(crosswalk),"catalog mismatch")
    gaps={r["requirement"]:r["declared_verdict"] for r in report["findings"] if r["declared_verdict"]!="PASS" or not r["verified"]}
    records=task_scope if task_scope is not None else {k:{"status":"UNKNOWN","reason":"Not assessed","evidence_ref":None,**{f:report[f] for f in ("scope_id","capability_id","revision")}} for k in tasks}
    require(isinstance(records,dict) and set(records)==set(tasks),"task applicability partition required")
    for row in records.values():
        require(isinstance(row,dict) and set(row)=={"status","reason","evidence_ref","scope_id","capability_id","revision"},"task applicability fields")
        require(row["status"] in ("APPLICABLE","EXCLUDED","UNKNOWN") and text(row["reason"]),"task applicability reason")
        require(all(row[f]==report[f] for f in ("scope_id","capability_id","revision")),"task applicability scope or revision mismatch")
        require(row["evidence_ref"] is None or text(row["evidence_ref"]),"task applicability evidence")
        require(row["status"]=="UNKNOWN" or text(row["evidence_ref"]),"task applicability evidence required")
    scope={k:v["status"] for k,v in records.items()}
    critical={"CR-06","CR-09","CR-13"}
    selected={}
    visiting=set()
    def add(key):
        require(key in tasks,"unknown prerequisite")
        require(key not in visiting,"dependency cycle")
        if key in selected:return
        require(scope[key]=="APPLICABLE","dependency applicability unresolved or excluded")
        visiting.add(key)
        t=tasks[key]; m=crosswalk[key]
        require(all(text(t.get(k)) for k in ("operation","owner_role","artifact","acceptance")),"incomplete task")
        require(isinstance(t.get("prerequisites"),list),"missing dependencies")
        for dep in t["prerequisites"]:add(dep)
        matches=sorted(set(m["common_requirements"]) & set(gaps))
        selected[key]={"task_id":key,"operation":t["operation"],"owner_role":t["owner_role"],"artifact":t["artifact"],"acceptance":t["acceptance"],"prerequisites":t["prerequisites"],"matched_requirements":matches,
                       "priority":"P0" if critical.intersection(matches) else "P1" if matches else "DEPENDENCY",
                       "required_actions":{c:{"PASS":"VERIFY_DECLARATION","FAIL":"CONFIRM_FAILURE_BEFORE_REMEDIATION","UNKNOWN":"COLLECT_EVIDENCE","BLOCKED":"RESOLVE_BLOCKER"}[gaps[c]] for c in matches},"status":"CANDIDATE_REVIEW_REQUIRED","implementation_authorized":False}
        visiting.remove(key)
    for key in sorted(tasks):
        if scope[key]=="APPLICABLE" and set(crosswalk[key]["common_requirements"]) & set(gaps):add(key)
    return {"scope_id":report["scope_id"],"capability_id":report["capability_id"],"diagnosis_sha256":report["input_sha256"],
            "status":"DRAFT","implementation_authorized":False,"tasks":list(selected.values()),"task_applicability":records,"applicability_verified":False,"pending_task_review":sorted(k for k in tasks if scope[k]=="UNKNOWN"),
            "unmapped_requirements":sorted(set(gaps)-{c for t in selected.values() for c in t["matched_requirements"]}),
            "limitations":"Candidate crosswalk only. Unknowns require evidence, not automatic remediation; review task relevance and dependencies before approval."}
