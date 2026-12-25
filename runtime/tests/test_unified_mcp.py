import json,os,sys,threading,unittest
from pathlib import Path
from http.server import ThreadingHTTPServer
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"api"))
from mcp import handler,rpc,TOOLS,META
from workbench.enterprise_tools import OAuthRequired,OnboardingDisabled
from workbench.service import token_digest
class UnifiedTest(unittest.TestCase):
    def call(self,name,args=None,auth=None):
        return rpc({"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":name,"arguments":args or {}}},auth)
    def test_catalog_and_opaque_grant(self):
        self.assertEqual(len(TOOLS),23)
        self.assertEqual(len({t["name"] for t in TOOLS}),23)
        self.assertFalse(self.call("list_domains")["result"]["isError"])
        with patch("workbench.enterprise_tools.execute") as execute:
            for auth in [None,"Bearer "+("s"*64),"Basic something"]:
                with self.assertRaises(OAuthRequired):self.call("list_projects",auth=auth)
            execute.assert_not_called()
        with self.assertRaises(PermissionError):token_digest("Bearer aaa.bbb.ccc")
    def test_signed_dispatch_and_gate(self):
        with patch("workbench.enterprise_tools.authenticate",return_value="verified-subject"),patch("workbench.enterprise_tools.execute",return_value=[]) as execute:
            with patch.dict(os.environ,{"ENTERPRISE_OAUTH_ENABLED":"false"}):
                with self.assertRaises(OnboardingDisabled):self.call("list_projects",auth="Bearer aaa.bbb.ccc")
                execute.assert_not_called()
            with patch.dict(os.environ,{"ENTERPRISE_OAUTH_ENABLED":"true"}):
                self.assertFalse(self.call("list_projects",auth="Bearer aaa.bbb.ccc")["result"]["isError"])
                execute.assert_called_once_with("verified-subject","list_projects",{})
                self.assertTrue(self.call("list_projects",{"subject":"spoofed"},auth="Bearer aaa.bbb.ccc")["result"]["isError"])
    def test_http_challenge_and_origin(self):
        server=ThreadingHTTPServer(("127.0.0.1",0),handler)
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        try:
            url="http://127.0.0.1:"+str(server.server_port)
            body=json.dumps({"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"list_projects","arguments":{}}}).encode()
            for headers,code in [({"Content-Type":"application/json"},401),({"Content-Type":"application/json","Origin":"https://unknown.invalid"},403)]:
                with self.assertRaises(HTTPError) as err:urlopen(Request(url,data=body,headers=headers),timeout=2)
                self.assertEqual(err.exception.code,code)
                if code==401:self.assertIn(META,err.exception.headers["WWW-Authenticate"])
        finally:server.shutdown();server.server_close();thread.join()
    def test_no_legacy_route(self):
        root=Path(__file__).resolve().parents[2]
        routes=json.loads((root/"vercel.json").read_text())["routes"]
        self.assertEqual(routes[1]["src"],"^/api/(mcp|oauth_metadata)/?$")
        self.assertEqual(routes[1]["status"],404)
        self.assertIn("POST",routes[1]["methods"])
        self.assertEqual(routes[2],{"src":"^/mcp$","dest":"/api/mcp"})
        self.assertEqual(routes[3]["dest"],"/api/oauth_metadata")
        self.assertFalse(any("enterprise/mcp" in r.get("src","") for r in routes))
        self.assertFalse((root/"api/enterprise.py").exists())

class TenantBoundaryTest(unittest.TestCase):
    def test_cross_tenant_denial_before_state_or_write(self):
        from types import ModuleType
        from unittest.mock import MagicMock
        from workbench.enterprise import execute
        psycopg=ModuleType("psycopg");types=ModuleType("psycopg.types");js=ModuleType("psycopg.types.json");js.Jsonb=lambda val:val
        conn=MagicMock();cur=conn.__enter__.return_value.cursor.return_value.__enter__.return_value
        cur.fetchone.return_value=None
        pid="11111111-1111-4111-8111-111111111111"
        with patch.dict(sys.modules,{"psycopg":psycopg,"psycopg.types":types,"psycopg.types.json":js}),patch("workbench.enterprise.connect",return_value=conn):
            for op in ("get_project","attach_evidence","submit_task","review_task","propose_plan","approve_plan"):
                cur.reset_mock();cur.fetchone.return_value=None
                with self.assertRaises(PermissionError):execute("nonmember",op,{"project_id":pid,"revision":0})
                self.assertEqual(cur.execute.call_count,1)
                query,params=cur.execute.call_args.args
                self.assertIn("m.subject=%s",query)
                self.assertEqual(params,(pid,"nonmember"))
            cur.reset_mock();cur.fetchone.return_value=None
            with self.assertRaises(PermissionError):execute("nonmember","create_project",{"tenant_id":pid,"title":"test"})
            self.assertEqual(cur.execute.call_count,1)

class PlanDispatchTest(unittest.TestCase):
    def test_plan_dispatch(self):
        t=UnifiedTest()
        for name,args in [("propose_plan",{"project_id":"p","revision":0,"task_ids":["STR-T01"],"diagnosis_sha256":"a"*64}),("approve_plan",{"project_id":"p","revision":1,"plan_sha256":"b"*64})]:
            with patch("workbench.enterprise_tools.authenticate",return_value="verified"),patch("workbench.enterprise_tools.execute",return_value={}) as execute:
                with self.assertRaises(OAuthRequired):t.call(name,args)
                with patch.dict(os.environ,{"ENTERPRISE_OAUTH_ENABLED":"false"}):
                    with self.assertRaises(OnboardingDisabled):t.call(name,args,"Bearer a.b.c")
                execute.assert_not_called()
                with patch.dict(os.environ,{"ENTERPRISE_OAUTH_ENABLED":"true"}):
                    self.assertFalse(t.call(name,args,"Bearer a.b.c")["result"]["isError"])
                    execute.assert_called_once_with("verified",name,args)
                    self.assertTrue(t.call(name,{**args,"subject":"spoof"},"Bearer a.b.c")["result"]["isError"])

class PublicDiagnosisTest(unittest.TestCase):
    def test_method(self):
        t=UnifiedTest()
        r=t.call("get_diagnosis_method")["result"]
        self.assertFalse(r["isError"])
        v=json.loads(r["content"][0]["text"])
        self.assertEqual(len(v["tasks"]),30)
        self.assertEqual(len(v["criteria"]),20)
        self.assertFalse(v["implementation_authorized"])
        self.assertTrue(t.call("get_diagnosis_method",{"customer_data":"private"})["result"]["isError"])
