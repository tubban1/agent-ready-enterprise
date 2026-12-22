import json,os
from http.server import BaseHTTPRequestHandler
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        issuer=os.environ.get("ENTERPRISE_OAUTH_ISSUER")
        client=os.environ.get("ENTERPRISE_WEB_CLIENT_ID")
        enabled=os.environ.get("ENTERPRISE_OAUTH_ENABLED")=="true" and bool(issuer and client)
        raw=json.dumps({"issuer":issuer,"client_id":client} if enabled else {"error":"Onboarding disabled"}).encode()
        self.send_response(200 if enabled else 503);self.send_header("Cache-Control","no-store");self.send_header("Content-Type","application/json");self.end_headers();self.wfile.write(raw)
