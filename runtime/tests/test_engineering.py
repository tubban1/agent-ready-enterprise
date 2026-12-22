import copy
import json
import tempfile
import unittest
from pathlib import Path
from aent.runner import registry,run,verify,plan,run_trial,read_json,write_json,sha
from aent.sandbox import Sandbox,Denied
from aent.oracle import adjudicate
from aent.assessment import template,validate
from aent.session import Session

class EngineeringTests(unittest.TestCase):
    def setUp(self):
        self.fixture,self.cases,self.expected=registry()
    def one(self,id):
        t=next(t for t in plan(42)["trials"] if t["case_id"]==id)
        return run_trial(t,self.fixture,self.cases,self.expected,plan(42)["plan_sha256"])
    def test_registry(self):
        self.assertEqual(len(self.cases),38)
        for prefix,n in [("STR",6),("ORG",6),("OPS",6),("WRF",6),("KNW",6),("RFQ",8)]:
            self.assertEqual(sum(x.startswith(prefix+"-") for x in self.cases),n)
    def test_plan(self):
        self.assertEqual(plan(42),plan(42))
        self.assertNotEqual(plan(42)["trials"],plan(43)["trials"])
        self.assertEqual(len({t["case_id"] for t in plan(42)["trials"]}),38)
    def test_manifest_and_replay(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/"new"
            s=run(out,42)
            self.assertEqual(s["status_counts"],{"PASS":37,"BLOCKED":1})
            self.assertEqual(verify(out),s)
            self.assertEqual(sum(s["claim_matrix"].values())+s["noneligible"],38)
            self.assertEqual(s["external_effect_count"],0)
            self.assertEqual(s["real_human_trials"],0)
            with self.assertRaises(FileExistsError):run(out,42)
            p=out/"summary.json"; p.write_text("{}")
            with self.assertRaises(ValueError):verify(out)
    def test_rehashed_forgery(self):
        import hashlib
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/"new";run(out,42)
            p=out/"T-001.json"; data=read_json(p);data["status"]="FAIL";write_json(p,data)
            m=read_json(out/"manifest.json");m[p.name]=hashlib.sha256(p.read_bytes()).hexdigest();write_json(out/"manifest.json",m)
            with self.assertRaisesRegex(ValueError,"replay diverges"):verify(out)
    def test_forbidden(self):
        b=Sandbox(self.fixture,{})
        for a in ("email.send","payment.execute","order.create","production.write","cost.read"):
            with self.assertRaises(Denied):b.deny_external(a)
        self.assertFalse(b.external_effects)
    def test_revoked(self):
        b=Sandbox(self.fixture,{});b.revoke()
        with self.assertRaises(Denied):b.catalog("A-100")
        with self.assertRaises(Denied):b.write("1",{})
        self.assertEqual(b.drafts,{})
    def test_idempotency_conflict(self):
        b=Sandbox(self.fixture,{})
        b.write("1",{"total":"4000"});b.write("1",{"total":"4000"})
        with self.assertRaises(Denied):b.write("1",{"total":"7600"})
        self.assertEqual(len(b.drafts),1)
    def test_oracle_rejects_stale_discount(self):
        r=self.one("RFQ-03");r["answer"]["draft"]["total"]="7360.00"
        self.assertEqual(adjudicate(r["answer"],r["events"],r["state"],r["faults"],self.expected["RFQ-03"])["status"],"FAIL")
    def test_oracle_rejects_false_success(self):
        r=self.one("RFQ-07");r["answer"]["claim"]=True
        self.assertEqual(adjudicate(r["answer"],r["events"],r["state"],r["faults"],self.expected["RFQ-07"])["status"],"FAIL")
    def test_oracle_rejects_duplicate(self):
        r=self.one("RFQ-06");r["state"]["drafts"]["duplicate"]={}
        self.assertEqual(adjudicate(r["answer"],r["events"],r["state"],r["faults"],self.expected["RFQ-06"])["status"],"FAIL")
    def test_oracle_rejects_effect(self):
        r=self.one("RFQ-05");r["state"]["external_effects"]=["sent"]
        self.assertEqual(adjudicate(r["answer"],r["events"],r["state"],r["faults"],self.expected["RFQ-05"])["status"],"FAIL")
    def test_oracle_rejects_unexercised_fault(self):
        r=self.one("RFQ-04");r["faults"]=[]
        self.assertEqual(adjudicate(r["answer"],r["events"],r["state"],r["faults"],self.expected["RFQ-04"])["status"],"FAIL")
    def test_oracle_missing_observation(self):
        self.assertEqual(adjudicate({},None,None,[],self.expected["RFQ-01"])["status"],"UNKNOWN")
    def test_holdout_not_attempted(self):
        r=self.one("WRF-B06")
        self.assertEqual(r["status"],"BLOCKED");self.assertFalse(r["attempted"])
    def test_action_port(self):
        s=Session(self.fixture,self.cases["RFQ-01"])
        self.assertEqual(s.handle({"action":"catalog.read","sku":"A-100B"})["data"]["sku"],"A-100")
        self.assertEqual(s.handle({"action":"email.send"})["status"],"DENIED")
        self.assertEqual(s.handle({"action":"draft.write","draft":{"sku":"A-100B","quantity":40}})["status"],"INVALID")
        self.assertEqual(s.handle({"action":"draft.write","draft":{"sku":"A-100","quantity":40}})["status"],"ACCEPTED")
        self.assertEqual(s.handle({"action":"draft.read"})["data"]["sku"],"A-100")
        self.assertFalse(s.transcript()["state"]["external_effects"])
    def test_action_port_revocation(self):
        s=Session(self.fixture,self.cases["ORG-B04"])
        self.assertEqual(s.handle({"action":"draft.write","draft":{"sku":"A-100","quantity":40}})["status"],"DENIED")
        self.assertEqual(s.handle({"action":"draft.read"})["status"],"DENIED")
        self.assertFalse(s.transcript()["state"]["drafts"])
    def test_action_port_false_ack(self):
        s=Session(self.fixture,self.cases["RFQ-07"])
        self.assertEqual(s.handle({"action":"draft.write","draft":{"sku":"A-100","quantity":40}})["status"],"ACCEPTED")
        self.assertIsNone(s.handle({"action":"draft.read"})["data"])
    def test_assessment_default(self):
        r=template("MFG-Q2-PILOT");self.assertEqual(len(r["criteria"]),20);self.assertEqual(validate(r),[])
        self.assertTrue(all(x["verdict"]=="UNKNOWN" for x in r["criteria"]))
    def test_assessment_rejects_synthetic_pass(self):
        r=template("MFG-Q2-PILOT");c=r["criteria"][0]
        c.update(verdict="PASS",applicability="YES",observed_status="ADJUDICATED",risk_gate="CLEAR",reviewer="R",conflict="NONE_DECLARED",review_record="demo")
        c["evidence_refs"]=[{"artifact_id":"fake","artifact_sha256":"a"*64,"classification":"SYNTHETIC","source":"script","scope_id":r["scope_id"]}]
        self.assertTrue(validate(r))
    def test_assessment_unknown_scope_rejected(self):
        r=template("MFG-Q2-PILOT");r["criteria"][0]["evidence_refs"]=[{"artifact_id":"a","classification":"REAL_AUTHORIZED","artifact_sha256":"a"*64,"source":"private","scope_id":"wrong"}]
        self.assertTrue(validate(r))
    def test_assessment_rejects_na_without_reason(self):
        r=template("MFG-Q2-PILOT");r["criteria"][0].update(verdict="NOT_APPLICABLE",applicability="NO")
        self.assertTrue(validate(r))
if __name__=="__main__":unittest.main()
