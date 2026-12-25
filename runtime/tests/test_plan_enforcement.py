import unittest
from workbench.enterprise import fresh,transition
from workbench.server import TASKS
class EnforcementTests(unittest.TestCase):
    def test_gates(self):
        s=fresh(); tid="STR-T01"; scope=frozenset(TASKS[tid]["criteria"])
        e=transition(s,"IMPLEMENTER","fde","attach_evidence",{"criterion":next(iter(scope)),"sha256":"a"*64,"classification":"SYNTHETIC"})["evidence_id"]
        a={"task_id":tid,"evidence_ids":[e]}
        def submit(auth=scope):return transition(s,"IMPLEMENTER","fde","submit_task",a,auth)
        with self.assertRaises(PermissionError):submit()
        p=transition(s,"IMPLEMENTER","fde","propose_plan",{"task_ids":[tid],"diagnosis_sha256":"a"*64})
        with self.assertRaises(PermissionError):submit()
        transition(s,"OWNER","owner","approve_plan",{"plan_sha256":p["sha256"]},scope)
        p=transition(s,"IMPLEMENTER","fde","propose_plan",{"task_ids":[tid],"diagnosis_sha256":"b"*64})
        with self.assertRaises(PermissionError):submit()
        transition(s,"OWNER","owner","approve_plan",{"plan_sha256":p["sha256"]},scope)
        with self.assertRaises(PermissionError):submit(frozenset())
        with self.assertRaises(PermissionError):transition(s,"IMPLEMENTER","fde","submit_task",{"task_id":"STR-T02","evidence_ids":[e]},scope)
        self.assertEqual(submit()["status"],"READY_REVIEW")
        r={"task_id":tid,"decision":"ACCEPTED","review_reference":"review"}
        with self.assertRaises(PermissionError):transition(s,"REVIEWER","reviewer","review_task",r)
        self.assertEqual(transition(s,"REVIEWER","reviewer","review_task",r,scope)["status"],"ACCEPTED")
if __name__=="__main__":unittest.main()
