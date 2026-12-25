import unittest
from workbench.enterprise import fresh,transition
from workbench.server import TASKS
class EnterpriseTest(unittest.TestCase):
    def setUp(self):
        self.s=fresh();self.task=next(t for t,v in TASKS.items() if not v["prerequisites"]);self.criterion=TASKS[self.task]["criteria"][0]
        self.a={"criterion":self.criterion,"sha256":"a"*64,"classification":"SYNTHETIC"}
    def approve(self):
        self.scope=frozenset(TASKS[self.task]["criteria"])
        p=transition(self.s,"IMPLEMENTER","alice","propose_plan",{"task_ids":[self.task],"diagnosis_sha256":"a"*64})
        transition(self.s,"OWNER","owner","approve_plan",{"plan_sha256":p["sha256"]},self.scope)
    def evidence(self):return transition(self.s,"IMPLEMENTER","alice","attach_evidence",self.a)["evidence_id"]
    def test_real_gate(self):
        with self.assertRaises(PermissionError):transition(self.s,"IMPLEMENTER","alice","attach_evidence",{**self.a,"classification":"REAL_AUTHORIZED"})
    def test_reviewer_cannot_write(self):
        with self.assertRaises(PermissionError):transition(self.s,"REVIEWER","bob","attach_evidence",self.a)
    def test_independent_review(self):
        self.approve();e=self.evidence()
        transition(self.s,"IMPLEMENTER","alice","submit_task",{"task_id":self.task,"evidence_ids":[e]},self.scope)
        params={"task_id":self.task,"decision":"ACCEPTED","review_reference":"REVIEW-01"}
        with self.assertRaises(PermissionError):transition(self.s,"REVIEWER","alice","review_task",params,self.scope)
        self.assertEqual(transition(self.s,"REVIEWER","bob","review_task",params,self.scope)["status"],"ACCEPTED")
    def test_unrelated_evidence(self):
        self.approve();e=self.evidence()
        with self.assertRaises(ValueError):transition(self.s,"IMPLEMENTER","charlie","submit_task",{"task_id":self.task,"evidence_ids":[e]},self.scope)

class AccessTokenTest(unittest.TestCase):
    def test_signature_audience_issuer_expiry(self):
        import os,time,jwt
        from unittest.mock import patch
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
        from types import SimpleNamespace
        from workbench.enterprise import authenticate,RESOURCE
        key=Ed25519PrivateKey.generate()
        issuer="https://issuer.example.invalid/auth"
        base={"iss":issuer,"aud":RESOURCE,"sub":"synthetic-subject","scope":"openid","exp":int(time.time())+60}
        with patch.dict(os.environ,{"ENTERPRISE_OAUTH_ISSUER":issuer,"ENTERPRISE_OAUTH_JWKS":issuer+"/jwks"}),patch("jwt.PyJWKClient") as jwks:
            jwks.return_value.get_signing_key_from_jwt.return_value=SimpleNamespace(key=key.public_key())
            def header(claims,k=key):return "Bearer "+jwt.encode(claims,k,algorithm="EdDSA")
            self.assertEqual(authenticate(header(base)),"synthetic-subject")
            for changed in [{"iss":"https://other.invalid"},{"aud":"https://aent.world2.co/enterprise/mcp"},{"exp":0},{"scope":"profile"}]:
                with self.assertRaises(PermissionError):authenticate(header({**base,**changed}))
            with self.assertRaises(PermissionError):authenticate(header(base,Ed25519PrivateKey.generate()))
            with self.assertRaises(PermissionError):authenticate(None)
