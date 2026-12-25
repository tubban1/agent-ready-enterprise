"""Plan approval inside existing project state; no external effects."""
import hashlib,json,re
from workbench.server import TASKS

def plan_transition(state,role,subject,operation,args,authorized):
    if operation=="propose_plan":
        if role!="IMPLEMENTER":raise PermissionError("Implementer required")
        ids=args["task_ids"]; digest=args["diagnosis_sha256"]
        if not isinstance(ids,list) or not ids or not all(isinstance(i,str) and i in TASKS for i in ids) or len(set(ids))!=len(ids):raise ValueError("Invalid tasks")
        if not isinstance(digest,str) or not re.fullmatch("[a-f0-9]{64}",digest):raise ValueError("Diagnosis digest required")
        if any(not set(TASKS[i]["prerequisites"])<=set(ids) for i in ids):raise ValueError("Missing prerequisite")
        if any(t["status"]!="TODO" for t in state["tasks"].values()):raise ValueError("Existing work requires separate review")
        plan={"task_ids":sorted(ids),"diagnosis_sha256":digest,"proposer":subject}
        plan["sha256"]=hashlib.sha256(json.dumps(plan,sort_keys=True).encode()).hexdigest()
        plan["status"]="PROPOSED"
        state["plan"]=plan
    elif operation=="approve_plan":
        plan=state.get("plan")
        if role!="OWNER" or not plan or plan["proposer"]==subject:raise PermissionError("Independent customer owner required")
        if plan["status"]!="PROPOSED" or args["plan_sha256"]!=plan["sha256"]:raise ValueError("Plan revision conflict")
        criteria={c for i in plan["task_ids"] for c in TASKS[i]["criteria"]}
        if not criteria<=authorized:raise PermissionError("Active customer scope required")
        plan.update(status="APPROVED",approved_by=subject)
    else:raise ValueError("Unknown plan operation")
    return dict(state["plan"])
