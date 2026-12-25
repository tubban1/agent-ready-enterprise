import unittest
from workbench.enterprise import fresh,transition
from workbench.server import TASKS
class PlanTests(unittest.TestCase):
    def test_approval(self):
        s=fresh(); a={"task_ids":["STR-T01"],"diagnosis_sha256":"a"*64}
        p=transition(s,"IMPLEMENTER","fde","propose_plan",a)
        with self.assertRaises(PermissionError):transition(s,"IMPLEMENTER","fde","approve_plan",{"plan_sha256":p["sha256"]})
        with self.assertRaises(PermissionError):transition(s,"OWNER","owner","approve_plan",{"plan_sha256":p["sha256"]})
        scope=frozenset(TASKS["STR-T01"]["criteria"])
        with self.assertRaises(ValueError):transition(s,"OWNER","owner","approve_plan",{"plan_sha256":"b"*64},scope)
        self.assertEqual(transition(s,"OWNER","owner","approve_plan",{"plan_sha256":p["sha256"]},scope)["status"],"APPROVED")
    def test_dependency(self):
        with self.assertRaises(ValueError):transition(fresh(),"IMPLEMENTER","fde","propose_plan",{"task_ids":["STR-T02"],"diagnosis_sha256":"a"*64})
if __name__=="__main__":unittest.main()
