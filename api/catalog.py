import json,sys
from pathlib import Path
from http.server import BaseHTTPRequestHandler
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"runtime"))
from workbench.service import catalog
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body=json.dumps(catalog(),ensure_ascii=False).encode()
        self.send_response(200);self.send_header("Content-Type","application/json; charset=utf-8");self.send_header("Cache-Control","public, max-age=300");self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)
