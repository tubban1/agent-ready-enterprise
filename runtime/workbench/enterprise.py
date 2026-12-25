"""Tenant-scoped implementation workspace. No raw evidence or external business effects."""
from datetime import datetime, timezone
import os, re, uuid, json
from workbench.server import CRITERIA,TASKS
from workbench.service import connect
RESOURCE="https://aent.world2.co/mcp"

def authenticate(header):
    import jwt
    issuer=os.environ.get("ENTERPRISE_OAUTH_ISSUER")
    jwks=os.environ.get("ENTERPRISE_OAUTH_JWKS")
    if not issuer or not jwks or not issuer.startswith("https://") or not jwks.startswith("https://"):
        raise RuntimeError("OAuth not configured")
    if not header or not header.startswith("Bearer "):raise PermissionError("OAuth bearer required")
    try:
        token=header[7:]
        if len(token)>16000 or token.count(".")!=2:raise ValueError()
        key=jwt.PyJWKClient(jwks,timeout=5).get_signing_key_from_jwt(token)
        claims=jwt.decode(token,key.key,algorithms=["EdDSA"],audience=RESOURCE,issuer=issuer,
                          options={"require":["exp","iss","aud","sub","scope"],"strict_aud":True})
        if not isinstance(claims["sub"],str) or not claims["sub"] or not isinstance(claims["scope"],str) or "openid" not in claims["scope"].split():raise ValueError()
        return claims["sub"]
    except Exception:raise PermissionError("Invalid enterprise OAuth access token") from None

def identifier(value):
    if not isinstance(value,str):raise ValueError("Invalid ID")
    return str(uuid.UUID(value))
def label(value,limit=100):
    if not isinstance(value,str) or not 1<=len(value)<=limit or any(ord(c)<32 for c in value):raise ValueError("Invalid label")
    return value
def fresh():
    return {"evidence":{},"tasks":{t:{"status":"TODO"} for t in TASKS}}
def transition(state,role,subject,operation,args,authorized=frozenset()):
    if operation in {"propose_plan","approve_plan"}:
        from workbench.plan import plan_transition
        return plan_transition(state,role,subject,operation,args,authorized)
    if operation=="attach_evidence":
        if role!="IMPLEMENTER":raise PermissionError("Implementer role required")
        criterion=args["criterion"]
        if criterion not in CRITERIA:raise ValueError("Unknown criterion")
        digest=args["sha256"]
        if not isinstance(digest,str) or not re.fullmatch("[a-f0-9]{64}",digest):raise ValueError("SHA-256 required")
        classification=args["classification"]
        if classification not in {"SYNTHETIC","REAL_AUTHORIZED"}:raise ValueError("Invalid classification")
        if classification=="REAL_AUTHORIZED" and criterion not in authorized:raise PermissionError("Documented enterprise approval required")
        if len(state["evidence"])>=500:raise ValueError("Evidence limit reached")
        eid=str(uuid.uuid4());state["evidence"][eid]={"criterion":criterion,"sha256":digest,"classification":classification,"submitted_by":subject}
        return {"evidence_id":eid}
    tid=args["task_id"]
    if tid not in TASKS:raise ValueError("Unknown task")
    plan=state.get("plan")
    if not plan or plan["status"]!="APPROVED" or tid not in plan["task_ids"]:raise PermissionError("Approved task plan required")
    if not set(TASKS[tid]["criteria"])<=authorized:raise PermissionError("Active task authorization required")
    task=state["tasks"][tid]
    if operation=="submit_task":
        if role!="IMPLEMENTER":raise PermissionError("Implementer role required")
        if task["status"] not in {"TODO","CHANGES_REQUESTED"}:raise ValueError("Invalid task transition")
        ids=args["evidence_ids"]
        if not isinstance(ids,list) or not ids or len(ids)>20 or len(set(ids))!=len(ids):raise ValueError("Evidence IDs required")
        refs=[state["evidence"].get(e) for e in ids]
        if any(not x or x["criterion"] not in TASKS[tid]["criteria"] or x["submitted_by"]!=subject for x in refs):raise ValueError("Evidence must belong to task and submitter")
        if any(x["classification"]=="REAL_AUTHORIZED" and x["criterion"] not in authorized for x in refs):raise PermissionError("Authorization expired or revoked")
        if any(state["tasks"][p]["status"]!="ACCEPTED" for p in TASKS[tid]["prerequisites"]):raise ValueError("Prerequisites not accepted")
        state["tasks"][tid]={"status":"READY_REVIEW","submitter":subject,"evidence_ids":ids}
    elif operation=="review_task":
        if role!="REVIEWER" or task.get("submitter")==subject:raise PermissionError("Independent reviewer required")
        if task["status"]!="READY_REVIEW":raise ValueError("No pending review")
        if args["decision"] not in {"ACCEPTED","CHANGES_REQUESTED"}:raise ValueError("Invalid review decision")
        if args["decision"]=="ACCEPTED" and any(state["evidence"][e]["classification"]=="REAL_AUTHORIZED" and state["evidence"][e]["criterion"] not in authorized for e in task["evidence_ids"]):raise PermissionError("Authorization expired or revoked")
        task.update(status=args["decision"],reviewer=subject,review_reference=label(args["review_reference"]))
    else:raise ValueError("Unknown operation")
    return {"task_id":tid,"status":state["tasks"][tid]["status"]}

def execute(subject,operation,args):
    from psycopg.types.json import Jsonb
    with connect() as conn,conn.cursor() as cur:
        if operation=="list_tenants":
            cur.execute("SELECT tenant,role FROM aent_enterprise_members WHERE subject=%s ORDER BY tenant LIMIT 100",(subject,))
            return [{"tenant_id":str(t),"role":r} for t,r in cur]
        if operation=="list_projects":
            cur.execute("SELECT p.id,p.title,p.revision,m.role FROM aent_enterprise_projects p JOIN aent_enterprise_members m ON p.tenant=m.tenant WHERE m.subject=%s ORDER BY p.created_at DESC LIMIT 100",(subject,))
            return [{"project_id":str(i),"title":t,"revision":r,"role":role} for i,t,r,role in cur]
        if operation=="create_project":
            tenant=identifier(args["tenant_id"])
            cur.execute("SELECT role FROM aent_enterprise_members WHERE tenant=%s AND subject=%s",(tenant,subject))
            if cur.fetchone()!=("OWNER",):raise PermissionError("Tenant owner required")
            cur.execute("INSERT INTO aent_enterprise_projects(tenant,title,state) VALUES(%s,%s,%s) RETURNING id",(tenant,label(args["title"]),Jsonb(fresh())))
            pid=cur.fetchone()[0]
            cur.execute("INSERT INTO aent_enterprise_events(project_id,revision,subject,operation) VALUES(%s,0,%s,%s)",(pid,subject,operation))
            return {"project_id":str(pid),"revision":0}
        pid=identifier(args["project_id"])
        cur.execute("SELECT p.state,p.revision,m.role FROM aent_enterprise_projects p JOIN aent_enterprise_members m ON p.tenant=m.tenant WHERE p.id=%s AND m.subject=%s FOR UPDATE OF p",(pid,subject))
        row=cur.fetchone()
        if not row:raise PermissionError("Project unavailable")
        state,revision,role=row
        cur.execute("SELECT a.scope FROM aent_enterprise_authorizations a JOIN aent_enterprise_projects p ON p.id=a.project_id JOIN aent_enterprise_members o ON o.tenant=p.tenant AND o.subject=a.owner_subject AND o.role='OWNER' JOIN aent_enterprise_members r ON r.tenant=p.tenant AND r.subject=a.reviewer_subject AND r.role='REVIEWER' WHERE a.project_id=%s AND NOT a.revoked AND a.expires_at>now()",(pid,))
        approval=cur.fetchone();authorized=frozenset(approval[0]) if approval else frozenset()
        if role=="IMPLEMENTER":
            from workbench.fde import assigned_scope
            authorized=assigned_scope(cur,pid,subject,authorized)
            if not authorized:raise PermissionError("No active FDE scope")
            if operation=="propose_plan" and any(not set(TASKS[i]["criteria"])<=authorized for i in args["task_ids"] if i in TASKS):raise PermissionError("Plan outside FDE scope")
        if operation=="get_project":
            # When enterprise approval is inactive, withhold all prior real-evidence metadata.
            if any(e["classification"]=="REAL_AUTHORIZED" and e["criterion"] not in authorized for e in state["evidence"].values()):raise PermissionError("Enterprise authorization inactive")
            return {"project_id":pid,"revision":revision,"role":role,"authorized_criteria":sorted(authorized),"state":state,"tasks":TASKS,"status":"CANDIDATE_NOT_CERTIFIABLE"}
        if type(args["revision"]) is not int or args["revision"]!=revision:raise ValueError("Revision conflict; read project")
        result=transition(state,role,subject,operation,args,authorized)
        cur.execute("UPDATE aent_enterprise_projects SET state=%s,revision=revision+1 WHERE id=%s",(Jsonb(state),pid))
        cur.execute("INSERT INTO aent_enterprise_events(project_id,revision,subject,operation) VALUES(%s,%s,%s,%s)",(pid,revision+1,subject,operation))
        return {**result,"revision":revision+1}
