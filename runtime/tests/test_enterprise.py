import unittest
from workbench.enterprise import fresh,transition
from workbench.server import TASKS
class EnterpriseTest(unittest.TestCase):
    def setUp(self):
        self.s=fresh();self.task=next(t for t,v in TASKS.items() if not v["prerequisites"]);self.criterion=TASKS[self.task]["criteria"][0]
        self.a={"criterion":self.criterion,"sha256":"a"*64,"classification":"SYNTHETIC"}
    def evidence(self):return transition(self.s,"IMPLEMENTER","alice","attach_evidence",self.a)["evidence_id"]
    def test_real_gate(self):
        with self.assertRaises(PermissionError):transition(self.s,"IMPLEMENTER","alice","attach_evidence",{**self.a,"classification":"REAL_AUTHORIZED"})
    def test_reviewer_cannot_write(self):
        with self.assertRaises(PermissionError):transition(self.s,"REVIEWER","bob","attach_evidence",self.a)
    def test_independent_review(self):
        e=self.evidence()
        transition(self.s,"IMPLEMENTER","alice","submit_task",{"task_id":self.task,"evidence_ids":[e]})
        params={"task_id":self.task,"decision":"ACCEPTED","review_reference":"REVIEW-01"}
        with self.assertRaises(PermissionError):transition(self.s,"REVIEWER","alice","review_task",params)
        self.assertEqual(transition(self.s,"REVIEWER","bob","review_task",params)["status"],"ACCEPTED")
    def test_unrelated_evidence(self):
        e=self.evidence()
        with self.assertRaises(ValueError):transition(self.s,"IMPLEMENTER","charlie","submit_task",{"task_id":self.task,"evidence_ids":[e]})
