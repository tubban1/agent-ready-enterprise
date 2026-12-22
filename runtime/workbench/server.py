"""Private single-user workbench. Loopback only; no production integrations."""
import argparse, json, os, secrets, tempfile, re
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from aent.assessment import template, validate
from pilot.diagnosis import report, render
from pilot.live import safe_path
from aent.runner import ROOT

HERE=Path(__file__).parent
TASKS=json.loads((HERE/'tasks.json').read_text())
CRITERIA=json.loads((ROOT/'fixtures/criteria.json').read_text())
def new(scope):
    return {'register':template(scope),'tasks':{i:{'state':'TODO','owner':'','reviewer':'','notes':'','evidence_ids':[]} for i in TASKS},
            'authorization':{'reference':'','owner':'','reviewer':'','scope':'','expires':'','status':'PENDING'}}
def check(data):
    errors=validate(data['register'])
    if set(data['tasks'])!=set(TASKS): errors.append('task registry mismatch')
    auth=data['authorization']
    if auth['status'] not in {'PENDING','DECLARED','REVOKED'}: errors.append('invalid authorization state')
    if auth['status']=='DECLARED' and (not all(auth.get(k) for k in ('reference','owner','reviewer','scope','expires')) or auth['owner']==auth['reviewer']):errors.append('authorization requires separate accountable owner/reviewer and documented scope')
    if auth['status']=='DECLARED':
        from datetime import date
        try:
            if date.fromisoformat(auth['expires'])<date.today():errors.append('authorization expired')
        except ValueError: errors.append('invalid expiration')
    refs=[e for c in data['register']['criteria'] for e in c['evidence_refs']]
    for e in refs:
        if not isinstance(e.get('artifact_id'),str) or not e['artifact_id'].strip():errors.append('evidence id required')
    identities={}
    for e in refs:
        key=e['artifact_id']; ident=(e['artifact_sha256'],e['classification'],e['source'])
        if key in identities and identities[key]!=ident:errors.append('conflicting evidence identity: '+key)
        identities[key]=ident
    for i,row in data['tasks'].items():
        if row['state'] not in {'TODO','DOING','BLOCKED','READY_REVIEW','REVIEWED'}:errors.append(i+': invalid state')
        ids={e['artifact_id'] for c in data['register']['criteria'] if c['criterion_id'] in TASKS.get(i,{}).get('criteria',[]) for e in c['evidence_refs']}
        if not set(row['evidence_ids'])<=ids:errors.append(i+': evidence not linked to mapped criteria')
        if row['state']=='REVIEWED' and (not row['owner'] or not row['reviewer'] or row['owner']==row['reviewer'] or not row['evidence_ids'] or not row['notes'] or any(data['tasks'][p]['state']!='REVIEWED' for p in TASKS[i]['prerequisites'])):errors.append(i+': needs reviewer, evidence, notes and prerequisite review')
    return errors
def save(path,data):
    errors=check(data)
    if errors:raise ValueError('; '.join(errors))
    fd,tmp=tempfile.mkstemp(dir=path.parent,prefix='.workbench-')
    try:
        with os.fdopen(fd,'w') as f:json.dump(data,f,ensure_ascii=False,indent=2)
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)
def handler(path,token):
    class H(BaseHTTPRequestHandler):
        def log_message(self,*a):pass
        def reply(self,code,body,ctype='application/json; charset=utf-8'):
            if not isinstance(body,bytes):body=json.dumps(body,ensure_ascii=False).encode()
            self.send_response(code);self.send_header('Content-Type',ctype);self.send_header('Content-Length',str(len(body)));self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('Content-Security-Policy',"default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'");self.end_headers();self.wfile.write(body)
        def trusted(self):
            return self.headers.get('Host')==f'127.0.0.1:{self.server.server_port}'
        def do_GET(self):
            if not self.trusted():return self.reply(403,{'error':'invalid host'})
            if self.path=='/':
                return self.reply(200,(HERE/'index.html').read_bytes(),'text/html; charset=utf-8')
            for name,ctype in [('app.js','application/javascript'),('style.css','text/css')]:
                if self.path=='/'+name:return self.reply(200,(HERE/name).read_bytes(),ctype)
            if self.path=='/api/state':
                return self.reply(200,{'state':json.loads(path.read_text()),'tasks':TASKS,'criteria':CRITERIA,'token':token})
            if self.path=='/api/report':
                return self.reply(200,render(report(json.loads(path.read_text())['register'])).encode(),'text/html; charset=utf-8')
            return self.reply(404,{'error':'not found'})
        def do_POST(self):
            if not self.trusted() or self.headers.get('Origin')!=f'http://127.0.0.1:{self.server.server_port}' or not secrets.compare_digest(self.headers.get('X-Session',''),token):return self.reply(403,{'error':'invalid session'})
            try:
                if self.path!='/api/state':return self.reply(404,{'error':'not found'})
                n=int(self.headers.get('Content-Length','0'))
                if not 0<n<=2_000_000:raise ValueError('invalid body size')
                data=json.loads(self.rfile.read(n))
                old=json.loads(path.read_text())
                if data['register']['scope_id']!=old['register']['scope_id']:raise ValueError('scope cannot be changed')
                prior={json.dumps(e,sort_keys=True) for c in old['register']['criteria'] for e in c['evidence_refs']}
                if data['authorization']['status']!='DECLARED' and any(e['classification']=='REAL_AUTHORIZED' and json.dumps(e,sort_keys=True) not in prior for c in data['register']['criteria'] for e in c['evidence_refs']):raise ValueError('new real evidence requires authorization declaration')
                save(path,data);self.reply(200,{'saved':True})
            except (ValueError,KeyError,TypeError,AttributeError) as e:self.reply(400,{'error':str(e)})
    return H
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--scope',required=True);p.add_argument('--store',required=True);p.add_argument('--port',type=int,default=8765);a=p.parse_args()
    path=safe_path(a.store);path.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    if not path.exists():save(path,new(a.scope))
    if json.loads(path.read_text())['register']['scope_id']!=a.scope:raise ValueError('existing register scope mismatch')
    with ThreadingHTTPServer(('127.0.0.1',a.port),handler(path,secrets.token_hex(32))) as s:
        print(f'http://127.0.0.1:{s.server_port} (private local workbench)',flush=True);s.serve_forever()
if __name__=='__main__':main()
