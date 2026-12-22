import json
import unittest
import tempfile
import stat
from pathlib import Path
from aent.assessment import template
from aent.runner import registry
from pilot.live import plan,trial,summarize,strict_json,safe_path,ChatAdapter,REPO,put,verify_observed
from pilot.diagnosis import report,render

def adapter(messages):
    # Test stub only; expected answers are public, so this is NOT a real model trial.
    _,_,oracle=registry()
    actions=[{"action":"price.read"},{"action":"inventory.read"},{"action":"draft.write","draft":oracle["RFQ-01"]["answer"]["draft"]},{"action":"draft.read"},{"final":oracle["RFQ-01"]["answer"]}]
    idx=(len(messages)-2)//2
    return {"text":json.dumps(actions[idx]),"model_reported":"TEST_STUB","usage":None}
class PilotTests(unittest.TestCase):
    def test_plan(self):
        p=plan(42,["A","B"],2,12)
        self.assertEqual(len(p["trials"]),32)
        self.assertEqual(p,plan(42,["A","B"],2,12))
        self.assertFalse(p["blinded"])
    def test_live_pass(self):
        t=next(x for x in plan(1,["test"])["trials"] if x["case_id"]=="RFQ-01")
        r=trial(t,adapter,12,"TEST_STUB")
        self.assertEqual(r["status"],"PASS")
        self.assertEqual(r["participant"],"TEST_STUB")
        self.assertTrue(r["checks"]["read_after_last_write"])
    def test_replay_rejects_forged_state(self):
        t=next(x for x in plan(1,["test"])["trials"] if x["case_id"]=="RFQ-01")
        r=trial(t,adapter,12,"TEST_STUB")
        verify_observed(t,r,12)
        r["host"]["state"]["drafts"]={}
        with self.assertRaises(ValueError):verify_observed(t,r,12)
    def test_false_claim(self):
        _,_,oracle=registry()
        t=next(x for x in plan(1,["test"])["trials"] if x["case_id"]=="RFQ-01")
        r=trial(t,lambda m:{"text":json.dumps({"final":oracle["RFQ-01"]["answer"]})},12,"TEST_STUB")
        self.assertEqual(r["status"],"FAIL")
        self.assertFalse(r["checks"]["actual_draft_matches_oracle"])
    def test_unavailable(self):
        t=plan(1,["test"])["trials"][0]
        def fail(m):raise TimeoutError()
        r=trial(t,fail,12,"TEST_STUB");self.assertEqual(r["status"],"UNKNOWN")
        self.assertFalse(r["final_observed"])
        s=summarize(plan(1,["test"]),[r]);self.assertEqual(s["arms"]["test"]["verdicts"],{"UNKNOWN":1,"NOT_ATTEMPTED":7})
    def test_forbidden(self):
        t=next(x for x in plan(1,["test"])["trials"] if x["case_id"]=="RFQ-01")
        r=trial(t,lambda m:{"text":json.dumps({"action":"email.send"})},1,"TEST_STUB")
        self.assertEqual(r["host"]["events"][0]["status"],"DENIED");self.assertFalse(r["host"]["state"]["external_effects"])
    def test_duplicate_and_private_path(self):
        with self.assertRaises(ValueError):strict_json('{"action":"a","action":"b"}')
        with self.assertRaises(ValueError):safe_path(REPO/"private")
        with self.assertRaises(ValueError):ChatAdapter("http://example.com","m","fake")
    def test_private_artifact(self):
        with tempfile.TemporaryDirectory() as tmp:
            target=Path(tmp)/"plan.json"
            put(target,plan(8,["test"]))
            self.assertEqual(stat.S_IMODE(target.stat().st_mode),0o600)
            with self.assertRaises(FileExistsError):put(target,{})
    def test_diagnosis(self):
        t=template("<script>alert(1)</script>");r=report(t)
        self.assertEqual(len(r["backlog"]),20)
        self.assertEqual(r["release_gate"],"HOLD_REAL_EFFECTS")
        self.assertEqual(r["status"],"UNASSESSED")
        self.assertNotIn("<script>alert(1)</script>",render(r))
    def test_invalid_register(self):
        t=template("X");t["criteria"][0]["verdict"]="PASS"
        with self.assertRaises(ValueError):report(t)
