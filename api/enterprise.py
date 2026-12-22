import json,sys,os
from pathlib import Path
from http.server import BaseHTTPRequestHandler
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"runtime"))
from workbench.enterprise import authenticate,execute,RESOURCE
META="https://aent.world2.co/.well-known/oauth-protected-resource/enterprise/mcp"
S={"type":"string"}; I={"type":"integer"}; P={"project_id":S}; W={**P,"revision":I}
def tool(name,description,fields):
    return {"name":name,"description":description,"inputSchema":{"type":"object","properties":fields,"required":list(fields),"additionalProperties":False}}
TOOLS=[
 tool("list_tenants","List tenant memberships for the authenticated subject.",{}),
 tool("list_projects","List only your enrolled tenant projects.",{}),
 tool("create_project","Create a project in a tenant where you are an enrolled owner.",{"tenant_id":S,"title":S}),
 tool("get_project","Read project, authorization status, tasks and evidence metadata.",P),
 tool("attach_evidence","Attach SHA-256 evidence metadata. Never upload raw data.",{**W,"criterion":S,"sha256":{"type":"string","pattern":"^[a-f0-9]{64}$"},"classification":{"type":"string","enum":["SYNTHETIC","REAL_AUTHORIZED"]}}),
 tool("submit_task","Submit a task with mapped evidence for independent review.",{**W,"task_id":S,"evidence_ids":{"type":"array","items":S}}),
 tool("review_task","Independent reviewer accepts or requests changes. No certification.",{**W,"task_id":S,"decision":{"type":"string","enum":["ACCEPTED","CHANGES_REQUESTED"]},"review_reference":S})]
def rpc(subject,msg):
    if not isinstance(msg,dict) or msg.get("jsonrpc")!="2.0":return {"jsonrpc":"2.0","id":None,"error":{"code":-32600,"message":"Invalid request"}}
    if "id" not in msg:return None
    base={"jsonrpc":"2.0","id":msg["id"]}
    method=msg.get("method");p=msg.get("params",{})
    try:
        if method=="initialize":result={"protocolVersion":p.get("protocolVersion") if p.get("protocolVersion") in {"2025-03-26","2025-06-18","2025-11-25"} else "2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"aent-enterprise","version":"0.1.0"}}
        elif method=="ping":result={}
        elif method=="tools/list":result={"tools":TOOLS}
        elif method=="tools/call":
            name=p["name"];args=p.get("arguments",{})
            schema=next((t["inputSchema"] for t in TOOLS if t["name"]==name),None)
            if schema is None or not isinstance(args,dict) or set(args)!=set(schema["required"]):raise ValueError("Invalid tool arguments")
            result={"content":[{"type":"text","text":json.dumps(execute(subject,name,args),ensure_ascii=False)}],"isError":False}
        else:return {**base,"error":{"code":-32601,"message":"Unknown method"}}
    except (PermissionError,ValueError,KeyError,TypeError) as e:result={"content":[{"type":"text","text":str(e)}],"isError":True}
    except Exception:result={"content":[{"type":"text","text":"Service unavailable; effect not confirmed."}],"isError":True}
    return {**base,"result":result}
class handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def reply(self,status,obj=None):
        raw=json.dumps(obj,ensure_ascii=False).encode() if obj is not None else b""
        self.send_response(status);self.send_header("Cache-Control","no-store");self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(raw)))
        if status==401:self.send_header("WWW-Authenticate",f'Bearer resource_metadata="{META}"')
        self.end_headers()
        if raw:self.wfile.write(raw)
    def do_GET(self):self.reply(405,{"error":"POST only"})
    def do_POST(self):
        if self.headers.get("Origin") not in {None,"https://aent.world2.co"}:return self.reply(403,{"error":"Origin denied"})
        if os.environ.get("ENTERPRISE_OAUTH_ENABLED")!="true":return self.reply(503,{"error":"Private enterprise onboarding unavailable"})
        try:subject=authenticate(self.headers.get("Authorization"))
        except PermissionError:return self.reply(401,{"error":"OAuth authorization required"})
        except Exception:return self.reply(503,{"error":"Authorization unavailable"})
        try:
            size=int(self.headers.get("Content-Length","0"))
            if not 0<size<=32768:raise ValueError()
            msg=json.loads(self.rfile.read(size))
        except (ValueError,UnicodeError):return self.reply(400,{"error":"Invalid JSON request"})
        result=rpc(subject,msg);self.reply(202 if result is None else 200,result)
