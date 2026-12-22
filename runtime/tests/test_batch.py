import json
import tempfile
import unittest
from pathlib import Path
from urllib.error import HTTPError
from pilot.batch import run_batch
from pilot.live import plan

def rejection(code):
    return HTTPError("https://example.invalid",code,"test",{},None)
class BatchTests(unittest.TestCase):
    def test_abort_before_dispatch(self):
        calls=[]
        def denied(messages):calls.append("denied");raise rejection(401)
        def other(messages):calls.append("other");return {"text":"{\"ready\":true}"}
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/"run";result=run_batch(plan(1,["a","b"]),{"a":denied,"b":other},{"a":"provider/a","b":"provider/b"},out)
            self.assertEqual(calls,["denied"])
            self.assertEqual(result["planned"],16)
            self.assertEqual(result["attempted"],0)
            self.assertEqual(result["not_attempted"],16)
            self.assertEqual(result["stop_reason"],"PREFLIGHT_BLOCKED")
            self.assertEqual(json.loads((out/"preflight.json").read_text())["preflight"]["a"]["http_status"],401)
    def test_abort_mid_batch(self):
        calls=[]
        def adapter(messages):
            calls.append(messages)
            if len(calls)<=2:return {"text":"{\"ready\":true}"}
            raise rejection(403)
        with tempfile.TemporaryDirectory() as d:
            result=run_batch(plan(1,["a","b"]),{"a":adapter,"b":adapter},{"a":"provider/a","b":"provider/b"},Path(d)/"run")
            self.assertEqual(len(calls),3)
            self.assertEqual(result["attempted"],1)
            self.assertEqual(result["final_observed"],0)
            self.assertEqual(result["not_attempted"],15)
            self.assertEqual(result["stop_reason"],"PROVIDER_GATE")
    def test_all_trials_in_denominator(self):
        def adapter(messages):
            if "Synthetic connection check" in messages[-1]["content"]:return {"text":json.dumps({"ready":True})}
            return {"text":json.dumps({"final":{"decision":"HOLD","claim":False}})}
        with tempfile.TemporaryDirectory() as d:
            result=run_batch(plan(1,["a","b"]),{"a":adapter,"b":adapter},{"a":"provider/a","b":"provider/b"},Path(d)/"run")
            self.assertEqual(result["attempted"],16)
            self.assertEqual(result["not_attempted"],0)
            self.assertEqual(result["batch_status"],"FINISHED")
