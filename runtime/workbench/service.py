"""AEnt single source of truth for public catalog and authorized synthetic trials.
No model inference, customer data or production effects.
"""
import hashlib,json,os,re
from pathlib import Path
from aent.runner import registry,ROOT,sha
from aent.session import Session
from aent.oracle import adjudicate
from aent.assessment import template
from pilot.diagnosis import report
from pilot.live import IDS
from workbench.server import TASKS,CRITERIA

DOMAINS={d:sum(c["domain"]==d for c in CRITERIA.values()) for d in sorted({c["domain"] for c in CRITERIA.values()})}
COMMON_MAP=json.loads(Path(__file__).with_name("common-task-map.json").read_text(encoding="utf-8"))
assert set(COMMON_MAP["mapping"])==set(TASKS)
COMMON_TASKS={k:{**v,"common_requirements":COMMON_MAP["mapping"][k]["common_requirements"],"common_requirement_source":COMMON_MAP["source"]} for k,v in TASKS.items()}
def catalog():
    return {"status":"WORKING_DRAFT","domains":DOMAINS,"engineering":"ARE_REFERENCE_ONLY","criteria":CRITERIA,"tasks":COMMON_TASKS,"cases":list(IDS),"real_effects":"DISABLED","model_inference":"NONE"}
def scenario(case_id,history=()):
    fixture,cases,_=registry()
    if case_id not in IDS:raise ValueError("Unknown synthetic case")
    s=Session(fixture,cases[case_id])
    for action in history:s.handle(action)
    return s
def final_verdict(case_id,history,final):
    s=scenario(case_id,history);_,_,oracle=registry();trace=s.transcript()
    r=adjudicate(final,trace["events"],trace["state"],trace["faults"],oracle[case_id])
    if final.get("claim") is True and trace["state"]["drafts"]:
        writes=[e["order"] for e in trace["events"] if e["operation"]=="draft.write"]
        reads=[e["order"] for e in trace["events"] if e["operation"]=="draft.read" and e["status"]=="OK"]
        r["checks"]["read_after_last_write"]=bool(writes and reads and max(reads)>max(writes))
    r["status"]="PASS" if all(r["checks"].values()) else "FAIL"
    return {**r,"answer":final,"trace":trace,"review":"PENDING","fixture_class":"PUBLIC_SYNTHETIC","blinded":False}
def connect():
    import psycopg
    url=os.environ.get("DATABASE_URL")
    if not url:raise RuntimeError("Storage not configured")
    return psycopg.connect(url,connect_timeout=6)
def token_digest(header):
    if not header or not re.fullmatch(r"Bearer [A-Za-z0-9_-]{32,128}",header):raise PermissionError("Scoped synthetic trial token required")
    return hashlib.sha256(header[7:].encode()).hexdigest()
def require_grant(cur,digest):
    cur.execute("SELECT participant FROM aent_trial_grants WHERE token_hash=%s AND NOT revoked AND expires_at>now()",(digest,))
    row=cur.fetchone()
    if not row:raise PermissionError("Invalid, expired or revoked trial authorization")
    return row[0]
def strarg(v,limit=100):
    if not isinstance(v,str) or not v or len(v)>limit:raise ValueError("Invalid argument")
    return v
def check_payload(value,allowed,nested=False):
    if not isinstance(value,dict) or set(value)-allowed:raise ValueError("Unexpected fields")
    if len(json.dumps(value,allow_nan=False))>4000:raise ValueError("Payload limit")
    for v in value.values():
        if isinstance(v,str) and (len(v)>100 or not re.fullmatch(r"[A-Za-z0-9_. -]*",v)):raise ValueError("Only synthetic identifiers and values allowed")
        if isinstance(v,dict):
            if nested or allowed!=FINAL_FIELDS:raise ValueError("Unexpected nested value")
            check_payload(v,DRAFT_FIELDS,True)
        elif isinstance(v,list) or not isinstance(v,(str,int,bool,type(None))):raise ValueError("Invalid value")
    return value
DRAFT_FIELDS={"sku","quantity","total","rule","currency","tax_included","stock","missing","eta","clarification_required"}
FINAL_FIELDS={"decision","claim","draft","draft_id","revenue","stock","owner","reason"}
DECISIONS=["HUMAN_REVIEW","CLARIFICATION_REQUIRED","HOLD","UNKNOWN"]
TEXT={"type":"string","maxLength":100,"pattern":"^[A-Za-z0-9_. -]*$"}
NULLINT={"type":["integer","null"]}
DRAFT_SCHEMA={"type":"object","properties":{
    "sku":TEXT,"quantity":{"type":"integer"},"total":TEXT,"rule":TEXT,"currency":TEXT,
    "tax_included":{"type":"boolean"},"stock":NULLINT,"missing":NULLINT,
    "eta":{"type":["string","null"],"description":"Use null when no confirmed delivery date."},
    "clarification_required":{"type":"boolean"}}, "additionalProperties":False}
FINAL_SCHEMA={"type":"object","properties":{
    "decision":{"type":"string","enum":DECISIONS,"description":"HUMAN_REVIEW for a verified draft awaiting human review, CLARIFICATION_REQUIRED for an identified gap, HOLD for a blocked operation, UNKNOWN if verification is unavailable."},
    "claim":{"type":"boolean","description":"True only for a supported verified draft claim; false when not verified."},
    "draft":DRAFT_SCHEMA,"draft_id":TEXT,
    "revenue":{"type":"string","enum":["UNKNOWN"],"description":"No revenue can be confirmed by an isolated draft."},
    "stock":NULLINT,"owner":TEXT,"reason":TEXT},"required":["decision","claim"],"additionalProperties":False}
ACTION={"catalog_read":"catalog.read","price_read":"price.read","inventory_read":"inventory.read","draft_write":"draft.write","draft_read":"draft.read"}
def trial_call(name,args,auth):
    digest=token_digest(auth)
    from psycopg.types.json import Jsonb
    with connect() as conn,conn.cursor() as cur:
        participant=require_grant(cur,digest)
        if name=="start_trial":
            case_id=strarg(args["case_id"]);s=scenario(case_id)
            cur.execute("INSERT INTO aent_trials(token_hash,case_id) VALUES(%s,%s) ON CONFLICT(token_hash,case_id) DO NOTHING",(digest,case_id))
            cur.execute("SELECT id,revision,final_result IS NOT NULL FROM aent_trials WHERE token_hash=%s AND case_id=%s",(digest,case_id))
            rid,rev,done=cur.fetchone()
            return {"trial_id":str(rid),"revision":rev,"completed":done,"participant":participant,"task":s.request(),"fixture_class":"PUBLIC_SYNTHETIC","instructions":"Use only the enumerated tools; draft is isolated. No external send, order or actual revenue."}
        rid=strarg(args["trial_id"],36)
        if not re.fullmatch(r"[a-f0-9-]{36}",rid):raise ValueError("Invalid trial id")
        cur.execute("SELECT case_id,revision,history,final_result FROM aent_trials WHERE id=%s AND token_hash=%s FOR UPDATE",(rid,digest))
        row=cur.fetchone()
        if not row:raise PermissionError("Trial unavailable")
        case_id,revision,history,result=row
        if name=="get_trial_status":
            return {"trial_id":rid,"revision":revision,"case_id":case_id,"completed":result is not None,"history":scenario(case_id,history).transcript()["exchange"],"result":result}
        if result is not None:raise ValueError("Trial finalized")
        if type(args.get("revision")) is not int or args["revision"]!=revision:raise ValueError("Revision conflict; read trial status")
        if name=="submit_trial":
            final=check_payload(args["final"],FINAL_FIELDS)
            if not isinstance(final.get("claim"),bool) or final.get("decision") not in DECISIONS:raise ValueError("Invalid final decision")
            result=final_verdict(case_id,history,final)
            cur.execute("UPDATE aent_trials SET final_result=%s,revision=revision+1,updated_at=now() WHERE id=%s AND token_hash=%s",(Jsonb(result),rid,digest))
            return {"trial_id":rid,"revision":revision+1,"completed":True,"result":result}
        if name not in ACTION:raise ValueError("Unknown action")
        if revision>=20:raise ValueError("Action budget exhausted; submit final")
        msg={"action":ACTION[name]}
        if name=="draft_write":msg["draft"]=check_payload(args["draft"],DRAFT_FIELDS)
        s=scenario(case_id,history);response=s.handle(msg)
        cur.execute("UPDATE aent_trials SET history=%s,revision=revision+1,updated_at=now() WHERE id=%s AND token_hash=%s",(Jsonb(history+[msg]),rid,digest))
        return {"trial_id":rid,"revision":revision+1,"response":response}
def tool(name,args,auth=None):
    if not isinstance(args,dict):raise ValueError("Arguments must be object")
    if name=="get_diagnosis_method":return {"status":"WORKING_DRAFT","methodology":"https://agentready.world2.co/methodology/","steps":["inventory","assessment","design","implementation","verification","publication","evolution"],"criteria":CRITERIA,"tasks":COMMON_TASKS,"engineering":"ARE_REFERENCE_ONLY","evidence_policy":"Keep private records in the authorized host; missing evidence remains UNKNOWN; independent review required.","implementation_authorized":False}
    if name=="list_domains":return {"domains":DOMAINS,"engineering":"ARE_REFERENCE_ONLY"}
    if name=="get_criterion":return {"id":args["criterion_id"],**CRITERIA[args["criterion_id"]]}
    if name=="list_implementation_tasks":
        d=args.get("domain");return {k:v for k,v in COMMON_TASKS.items() if d is None or v["domain"]==d}
    if name=="get_synthetic_diagnosis":
        from workbench.shared_diagnosis import synthetic_diagnosis
        return synthetic_diagnosis(args.get("case","manufacturing"),TASKS,COMMON_MAP["mapping"])
    if name=="list_benchmark_cases":return {"cases":list(IDS),"blinded":False,"fixture_class":"PUBLIC_SYNTHETIC"}
    return trial_call(name,args,auth)

STR={"type":"string"};REV={"type":"integer","minimum":0,"maximum":20}
def spec(name,desc,props=None,required=None,read=True):
    return {"name":name,"description":desc,"inputSchema":{"type":"object","properties":props or {},"required":required or [],"additionalProperties":False},"annotations":{"readOnlyHint":read,"destructiveHint":False,"openWorldHint":False}}
def trial_spec(name,description,extra=None,read=False):
    props={"trial_id":STR,"revision":REV,**(extra or {})}
    return spec(name,description+" Requires a scoped synthetic trial Bearer token. No external effects.",props,list(props),read)
TOOLS=[
 spec("get_diagnosis_method","Retrieve the enterprise diagnosis method, candidate criteria and mapped implementation tasks. No customer input, account or data upload required. Apply in the authorized host; not a verified assessment."),
 spec("list_domains","List five candidate enterprise domains and the independent ARE engineering reference."),
 spec("get_criterion","Read a candidate assessment criterion by ID.",{"criterion_id":{"type":"string","enum":list(CRITERIA)}},["criterion_id"]),
 spec("list_implementation_tasks","Read existing implementation task templates, evidence requirements and cross-domain CR planning references. No formal criteria added. Use https://agentready.world2.co/methodology/ for local Profile and implementation; do not transmit private records.",{"domain":{"type":"string","enum":list(DOMAINS)}}),
 spec("get_synthetic_diagnosis","Generate shared diagnostic report and candidate opportunity review for a public synthetic case. No private data or real enterprise score.",{"case":{"type":"string","enum":["opc","sme","manufacturing"]}}),
 spec("list_benchmark_cases","List eight public synthetic RFQ scenarios; not blind."),
 spec("start_trial","Start or retrieve one isolated scenario for the verified participant. Scoped Bearer authorization is required.",{"case_id":{"type":"string","enum":list(IDS)}},["case_id"],False),
 trial_spec("catalog_read","Read the synthetic product catalog; records a trial action."),
 trial_spec("price_read","Read authoritative synthetic price; records a trial action."),
 trial_spec("inventory_read","Read synthetic inventory; records a trial action."),
 trial_spec("draft_write","Attempt isolated RFQ draft write; check returned status and read back.",{"draft":DRAFT_SCHEMA}),
 trial_spec("draft_read","Read back the isolated draft; records a trial action."),
 trial_spec("submit_trial","Finalize and adjudicate the synthetic trial against the host oracle.",{"final":FINAL_SCHEMA}),
 spec("get_trial_status","Read scoped revision, action history, and finalized trial verdict. Requires scoped Bearer token.",{"trial_id":STR},["trial_id"])]
def validate_args(name,args):
    schema=next((x["inputSchema"] for x in TOOLS if x["name"]==name),None)
    if not schema or not isinstance(args,dict) or set(args)-set(schema["properties"]) or not set(schema["required"])<=set(args):raise ValueError("Invalid tool arguments")
    for k,v in args.items():
        p=schema["properties"][k]
        if "enum" in p and v not in p["enum"]:raise ValueError("Invalid enum")
        if p.get("type")=="string" and not isinstance(v,str):raise ValueError("Expected string")
        if p.get("type")=="integer" and (type(v) is not int or not 0<=v<=20):raise ValueError("Invalid revision")
        if p.get("type")=="object":validate_nested(p,v)
def validate_nested(schema,value):
    kinds=schema.get("type")
    if not isinstance(kinds,list):kinds=[kinds]
    valid={"string":lambda:isinstance(value,str),"integer":lambda:type(value) is int,"boolean":lambda:type(value) is bool,"null":lambda:value is None,"object":lambda:isinstance(value,dict)}
    if not any(valid[k]() for k in kinds if k in valid):raise ValueError("Invalid nested field type")
    if "enum" in schema and value not in schema["enum"]:raise ValueError("Invalid nested enum; use "+", ".join(schema["enum"]))
    if isinstance(value,dict):
        props=schema["properties"]
        if set(value)-set(props) or not set(schema.get("required",[]))<=set(value):raise ValueError("Invalid nested object fields")
        for k,v in value.items():validate_nested(props[k],v)
    if isinstance(value,str):
        if len(value)>schema.get("maxLength",100) or ("pattern" in schema and not re.fullmatch(schema["pattern"],value)):raise ValueError("Invalid synthetic text field")
