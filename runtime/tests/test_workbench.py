import unittest, tempfile, threading, json
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer
from workbench.server import new,check,save,handler,TASKS,CRITERIA

class WorkbenchTests(unittest.TestCase):
    def test_task_registry(self):
        self.assertEqual(len(TASKS),30)
        self.assertEqual(set(TASKS[i]['domain'] for i in TASKS),{v['domain'] for v in CRITERIA.values()})
        for val in TASKS.values():
            self.assertTrue(set(val['criteria'])<=set(CRITERIA))
            self.assertTrue(set(val['prerequisites'])<=set(TASKS))
    def test_review_guard(self):
        s=new('SYNTHETIC');self.assertEqual(check(s),[])
        s['tasks']['STR-T01']['state']='REVIEWED'
        self.assertTrue(check(s))
    def test_pass_guard(self):
        s=new('SYNTHETIC');s['register']['criteria'][0]['verdict']='PASS'
        self.assertTrue(check(s))
    def test_http_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'state.json';save(p,new('SYNTHETIC'))
            with ThreadingHTTPServer(('127.0.0.1',0),handler(p,'test-token')) as server:
                th=threading.Thread(target=server.serve_forever,daemon=True);th.start()
                url=f'http://127.0.0.1:{server.server_port}'
                try:
                    with urlopen(url+'/api/state') as response:v=json.load(response)
                    self.assertEqual(len(v['tasks']),30)
                    with urlopen(url+'/') as response:self.assertIn('企业诊断'.encode(),response.read())
                    with urlopen(url+'/api/report') as response:self.assertIn(b'UNASSESSED',response.read())
                    def post(s,token='test-token'):
                        req=Request(url+'/api/state',data=json.dumps(s).encode(),headers={'Origin':url,'X-Session':token,'Content-Type':'application/json'},method='POST')
                        return urlopen(req)
                    with self.assertRaises(HTTPError) as e:post(v['state'],'wrong')
                    self.assertEqual(e.exception.code,403)
                    s=v['state'];s['tasks']['STR-T01']['state']='DOING'
                    with post(s) as response:self.assertTrue(json.load(response)['saved'])
                    self.assertEqual(json.loads(p.read_text())['tasks']['STR-T01']['state'],'DOING')
                    s['register']['criteria'][0]['verdict']='PASS'
                    with self.assertRaises(HTTPError) as e:post(s)
                    self.assertEqual(e.exception.code,400)
                    s['register']['criteria'][0]['verdict']='UNKNOWN'
                    row=s['register']['criteria'][0]; row['evidence_refs']=[{'artifact_id':'test','artifact_sha256':'0'*64,'classification':'REAL_AUTHORIZED','source':'test','scope_id':'SYNTHETIC'}]
                    with self.assertRaises(HTTPError) as e:post(s)
                    self.assertEqual(e.exception.code,400)
                finally:server.shutdown();th.join()
if __name__=='__main__':unittest.main()
