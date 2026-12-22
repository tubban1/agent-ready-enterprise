import json,sys
from pathlib import Path
from http.server import BaseHTTPRequestHandler
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"runtime"))
from workbench.service import TOOLS,tool,validate_args
VERSIONS={"2025-03-26","2025-06-18","2025-11-25"}
def rpc(message,auth=None):
    if not isinstance(message,dict) or message.get("jsonrpc")!="2.0" or not isinstance(message.get("method"),str):
        return {"jsonrpc":"2.0","id":None,"error":{"code":-32600,"message":"Invalid Request"}}
    method=message["method"];ident=message.get("id")
    if "id" not in message:return None
    base={"jsonrpc":"2.0","id":ident}
    params=message.get("params",{})
    try:
        if method=="initialize":
            version=params.get("protocolVersion")
            result={"protocolVersion":version if version in VERSIONS else "2025-11-25","capabilities":{"tools":{"listChanged":False}},"serverInfo":{"name":"agent-ready-enterprise","version":"0.1.0"},"instructions":"Public candidate methods and authorized synthetic trials only. No customer data or model API."}
        elif method=="ping":result={}
        elif method=="tools/list":result={"tools":TOOLS}
        elif method=="tools/call":
            name=params["name"];args=params.get("arguments",{});validate_args(name,args)
            result={"content":[{"type":"text","text":json.dumps(tool(name,args,auth),ensure_ascii=False,allow_nan=False)}],"isError":False}
        else:return {**base,"error":{"code":-32601,"message":"Method not found"}}
    except (ValueError,KeyError,TypeError,PermissionError) as e:
        result={"content":[{"type":"text","text":str(e)}],"isError":True} if method=="tools/call" else None
        if result is None:return {**base,"error":{"code":-32602,"message":"Invalid params"}}
    except Exception:
        result={"content":[{"type":"text","text":"Service unavailable; no successful effect confirmed."}],"isError":True}
    return {**base,"result":result}
class handler(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def reply(self,status,obj=None):
        raw=b"" if obj is None else json.dumps(obj,ensure_ascii=False).encode()
        self.send_response(status);self.send_header("Content-Type","application/json");self.send_header("Cache-Control","no-store");self.send_header("Content-Length",str(len(raw)));self.end_headers()
        if raw:self.wfile.write(raw)
    def do_GET(self):self.reply(405,{"error":"Use MCP Streamable HTTP POST; SSE not offered"})
    def do_DELETE(self):self.reply(405,{"error":"Stateless transport"})
    def do_POST(self):
        if self.headers.get("Origin") not in {None,"https://aent.world2.co"}:return self.reply(403,{"error":"Origin denied"})
        if self.headers.get("MCP-Protocol-Version") not in {None,*VERSIONS}:return self.reply(400,{"error":"Unsupported protocol version"})
        if self.headers.get("Content-Type","").split(";")[0]!="application/json":return self.reply(415,{"error":"JSON required"})
        try:
            n=int(self.headers.get("Content-Length","0"))
            if not 0<n<=32768:raise ValueError()
            msg=json.loads(self.rfile.read(n))
        except (ValueError,UnicodeError):return self.reply(400,{"jsonrpc":"2.0","id":None,"error":{"code":-32700,"message":"Parse error"}})
        result=rpc(msg,self.headers.get("Authorization"))
        self.reply(202 if result is None else 200,result)
