import unittest
from datetime import datetime,timezone,timedelta
from workbench.disclosure import require_disclosure

class DisclosureTests(unittest.TestCase):
    def test_policy(self):
        now=datetime.now(timezone.utc)
        g=dict(subject="s",project_id="p",mode="SELF_SERVICE",purpose="DIAGNOSIS",revoked=False,expires_at=now+timedelta(hours=1),scope=["CR-01"])
        self.assertEqual(require_disclosure("s","p","SELF_SERVICE",g,{"CR-01"},now),{"CR-01"})
        for change in [dict(subject="other"),dict(project_id="other"),dict(revoked=True),dict(expires_at=now),dict(purpose="IMPLEMENTATION"),dict(scope=[])]:
            with self.assertRaises(PermissionError):require_disclosure("s","p","SELF_SERVICE",{**g,**change},{"CR-01"},now)
        with self.assertRaises(PermissionError):require_disclosure("s","p","SELF_SERVICE",None,{"CR-01"},now)
        f={**g,"mode":"FDE"}
        with self.assertRaises(PermissionError):require_disclosure("s","p","FDE",f,{"CR-01"},now)
        self.assertEqual(require_disclosure("s","p","FDE",{**f,"fde_scope_verified":True},{"CR-01"},now),{"CR-01"})
