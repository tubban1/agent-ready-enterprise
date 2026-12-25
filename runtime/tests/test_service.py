import sys,unittest,json
from pathlib import Path
from workbench.service import TOOLS,catalog,scenario,final_verdict,validate_args,tool,token_digest
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"api"))
from mcp import rpc
class ServiceTest(unittest.TestCase):
    def test_catalog(self):
        c=catalog();self.assertEqual(len(c["criteria"]),20);self.assertEqual(len(c["tasks"]),30);self.assertEqual(len(c["cases"]),8)
    def test_tools(self):
        self.assertEqual(len(TOOLS),14);self.assertEqual(len({t["name"] for t in TOOLS}),14)
        for t in TOOLS:self.assertFalse(t["annotations"]["openWorldHint"])
    def test_rpc(self):
        init=rpc({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18"}})
        self.assertEqual(init["result"]["protocolVersion"],"2025-06-18")
        t=rpc({"jsonrpc":"2.0","id":2,"method":"tools/list"});self.assertEqual(len(t["result"]["tools"]),23)
        self.assertIsNone(rpc({"jsonrpc":"2.0","method":"notifications/initialized"}))
        r=rpc({"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_synthetic_diagnosis","arguments":{}}})
        self.assertEqual(json.loads(r["result"]["content"][0]["text"])["diagnosis"]["status"],"UNASSESSED")
    def test_auth(self):
        with self.assertRaises(PermissionError):tool("start_trial",{"case_id":"RFQ-01"})
    def test_no_false_success(self):
        r=final_verdict("RFQ-01",[],{"decision":"HUMAN_REVIEW","claim":True})
        self.assertEqual(r["status"],"FAIL")
    def test_revision_and_enum(self):
        with self.assertRaises(ValueError):validate_args("start_trial",{"case_id":"REAL"})
        with self.assertRaises(ValueError):validate_args("draft_read",{"trial_id":"foo","revision":True})
    def test_final_schema_declares_decisions(self):
        schema=next(t["inputSchema"]["properties"]["final"] for t in TOOLS if t["name"]=="submit_trial")
        self.assertEqual(schema["properties"]["claim"]["type"],"boolean")
        self.assertIn("HUMAN_REVIEW",schema["properties"]["decision"]["enum"])
        for final in [{"decision":"DRAFT","claim":True},{"decision":"HOLD","claim":"TRUE"}]:
            with self.assertRaises(ValueError):validate_args("submit_trial",{"trial_id":"test","revision":1,"final":final})
        validate_args("submit_trial",{"trial_id":"test","revision":1,"final":{"decision":"HOLD","claim":False,"stock":None}})
    def test_case_replay(self):
        a=scenario("RFQ-01",[{"action":"price.read"}]);self.assertEqual(len(a.transcript()["events"]),1)
if __name__=="__main__":unittest.main()
