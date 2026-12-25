"""Enterprise tool catalog and guarded dispatch; no HTTP endpoint."""
import os
from workbench.enterprise import authenticate,execute

S={"type":"string"}; I={"type":"integer"}; P={"project_id":S}; W={**P,"revision":I}
def tool(name,description,fields):
    return {"name":name,"description":description+" Enterprise OAuth and tenant enrollment required; onboarding is release-gated.","inputSchema":{"type":"object","properties":fields,"required":list(fields),"additionalProperties":False},"annotations":{"readOnlyHint":name in {"list_tenants","list_projects","get_project"},"destructiveHint":False,"openWorldHint":False}}
TOOLS=[
 tool("list_tenants","List tenant memberships for the authenticated subject.",{}),
 tool("list_projects","List only your enrolled tenant projects.",{}),
 tool("create_project","Create a project in a tenant where you are an enrolled owner.",{"tenant_id":S,"title":S}),
 tool("get_project","Read project, authorization status, tasks and evidence metadata.",P),
 tool("attach_evidence","Attach SHA-256 evidence metadata. Never upload raw data.",{**W,"criterion":S,"sha256":{"type":"string","pattern":"^[a-f0-9]{64}$"},"classification":{"type":"string","enum":["SYNTHETIC","REAL_AUTHORIZED"]}}),
 tool("submit_task","Submit a task with mapped evidence for independent review.",{**W,"task_id":S,"evidence_ids":{"type":"array","items":S}}),
 tool("propose_plan","Submit a scoped draft transformation plan for customer approval.",{**W,"task_ids":{"type":"array","items":S,"minItems":1,"uniqueItems":True},"diagnosis_sha256":{"type":"string","pattern":"^[a-f0-9]{64}$"}}),
 tool("approve_plan","Customer owner approves an exact plan digest within active authorization.",{**W,"plan_sha256":{"type":"string","pattern":"^[a-f0-9]{64}$"}}),
 tool("review_task","Independent reviewer accepts or requests changes. No certification.",{**W,"task_id":S,"decision":{"type":"string","enum":["ACCEPTED","CHANGES_REQUESTED"]},"review_reference":S})]

class OAuthRequired(PermissionError): pass
class OnboardingDisabled(RuntimeError): pass

def call(name,args,auth):
    if not auth or not auth.startswith("Bearer ") or auth[7:].count(".")!=2:
        raise OAuthRequired("Enterprise OAuth access token required")
    try:subject=authenticate(auth)
    except PermissionError:raise OAuthRequired("Invalid enterprise OAuth access token") from None
    if os.environ.get("ENTERPRISE_OAUTH_ENABLED")!="true":
        raise OnboardingDisabled("Enterprise onboarding is disabled pending end-to-end authorization review")
    schema=next((t["inputSchema"] for t in TOOLS if t["name"]==name),None)
    if schema is None or not isinstance(args,dict) or set(args)!=set(schema["required"]):
        raise ValueError("Invalid tool arguments")
    return execute(subject,name,args)
