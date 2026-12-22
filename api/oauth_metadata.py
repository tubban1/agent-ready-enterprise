import json,os
from http.server import BaseHTTPRequestHandler
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        issuer=os.environ.get("ENTERPRISE_OAUTH_ISSUER","")
        enabled=os.environ.get("ENTERPRISE_OAUTH_ENABLED")=="true" and issuer.startswith("https://")
        raw=json.dumps({"resource":"https://aent.world2.co/enterprise/mcp","authorization_servers":[issuer],"scopes_supported":["openid"],"bearer_methods_supported":["header"]} if enabled else {"error":"Not enabled"}).encode()
        self.send_response(200 if enabled else 503);self.send_header("Content-Type","application/json");self.send_header("Cache-Control","no-store");self.end_headers();self.wfile.write(raw)
