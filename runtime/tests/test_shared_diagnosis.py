import unittest
from workbench.shared_diagnosis import draft_diagnosis,synthetic_diagnosis
from workbench.service import TASKS,COMMON_MAP,validate_args

class SharedDiagnosisTest(unittest.TestCase):
    def test_public_cases(self):
        for case in ("opc","sme","manufacturing"):
            r=synthetic_diagnosis(case,TASKS,COMMON_MAP["mapping"])
            self.assertEqual(r["diagnosis"]["status"],"UNASSESSED")
            self.assertFalse(r["implementation_authorized"])
            self.assertFalse(r["disclosure_verified"])
            self.assertEqual(len(r["opportunities"]["pending_task_review"]),30)
    def test_input_boundary(self):
        for i,o in [({},[{}]*15),({"purpose":"x"*66000},[]),([],[])]:
            with self.assertRaises(ValueError):draft_diagnosis(i,o,None,TASKS,COMMON_MAP["mapping"])
        with self.assertRaises(ValueError):validate_args("get_synthetic_diagnosis",{"intake":{}})
