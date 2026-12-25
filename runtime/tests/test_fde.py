import unittest
from datetime import datetime,timezone,timedelta
from workbench.fde import may_implement
class FDETests(unittest.TestCase):
    def test_dual_gate(self):
        now=datetime.now(timezone.utc); scope={"ENT-STR-01"}
        q=dict(subject="fde",domain="enterprise",status="ACTIVE",expires_at=now+timedelta(days=1),criteria=list(scope))
        def check(record=q,customer=scope,subject="fde",domain="enterprise"):
            return may_implement(record,subject,domain,scope,customer,now)
        self.assertTrue(check())
        self.assertFalse(check(customer=set()))
        self.assertFalse(check(record=None))
        self.assertFalse(check(subject="other"))
        self.assertFalse(check(domain="education"))
        for change in (dict(status="REVOKED"),dict(status="SUSPENDED"),dict(expires_at=now),dict(criteria=[])):
            self.assertFalse(check(record={**q,**change}))
if __name__=="__main__":unittest.main()

class AssignmentTests(unittest.TestCase):
    def test_intersection(self):
        from unittest.mock import Mock
        from workbench.fde import assigned_scope
        c=Mock();c.fetchone.return_value=(["a","b"],["b","c"])
        self.assertEqual(assigned_scope(c,"project","fde",{"b","c"}),{"b"})
        self.assertEqual(c.execute.call_args.args[1],("project","fde"))
        c.fetchone.return_value=None
        with self.assertRaises(PermissionError):assigned_scope(c,"project","fde",{"b"})
