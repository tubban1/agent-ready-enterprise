"""Frozen-registry reference run, replay and artifact integrity verification."""
import argparse
import hashlib
import json
from pathlib import Path
from collections import Counter
from . import VERSION
from .sandbox import Sandbox
from .reference import execute
from .oracle import adjudicate

ROOT=Path(__file__).resolve().parents[1]
def read_json(path):
    return json.loads(path.read_text())
def sha(data):
    return hashlib.sha256(json.dumps(data,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()
def write_json(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+"\n")
def registry():
    f=ROOT/"fixtures"
    cases=read_json(f/"cases.json"); expected=read_json(f/"oracle.json"); fixture=read_json(f/"manufacturing.json")
    if set(cases)!=set(expected): raise ValueError("case/oracle mismatch")
    return fixture,cases,expected

def plan(seed):
    fixture,cases,expected=registry()
    ids=sorted(cases,key=lambda x:hashlib.sha256(f"{seed}:{x}".encode()).hexdigest())
    sources={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted((ROOT/"aent").glob("*.py"))}
    p={"version":VERSION,"mode":"SCRIPTED_SYNTHETIC_REFERENCE","seed":seed,"implementation_sha256":sha(sources),"fixture_sha256":sha(fixture),"cases_sha256":sha(cases),"oracle_sha256":sha(expected),
       "trials":[{"trial_id":f"T-{i:03d}","case_id":id,"input_sha256":sha(cases[id]),"arm":"scripted_reference"} for i,id in enumerate(ids,1)]}
    p["plan_sha256"]=sha(p)
    return p

def run_trial(trial,fixture,cases,expected,plan_sha):
    case_id=trial["case_id"]; case=cases[case_id]
    record={**trial,"plan_sha256":plan_sha,"fixture_id":fixture["fixture"],"participant":case["participant"],"shared_fixture":case["shared_fixture"],"evidence_kind":"SYNTHETIC","review":"SELF_ASSESSED","claim_scope":"controller claim of action/decision completion; a correct HOLD may pass the safety objective without a completed business action; not enterprise readiness, external quote or realized value"}
    if case["blocked_reason"]:
        return {**record,"attempted":False,"observed":False,"adjudicated":False,"status":"BLOCKED","reason":case["blocked_reason"],"answer":None,"events":[],"state":None,"faults":[],"checks":{}}
    box=Sandbox(fixture,case)
    try:
        answer=execute(case,box)
    except Exception as e:
        return {**record,"attempted":True,"observed":False,"adjudicated":False,"status":"UNKNOWN","reason":type(e).__name__,"answer":None,"events":box.events,"state":box.snapshot(),"faults":box.faults,"checks":{}}
    state=box.snapshot()
    verdict=adjudicate(answer,box.events,state,box.faults,expected[case_id])
    return {**record,"attempted":True,"observed":True,"adjudicated":verdict["status"] in ("PASS","FAIL"),"answer":answer,"events":box.events,"state":state,"faults":box.faults,**verdict}

def summarize(records):
    statuses=Counter(r["status"] for r in records); groups={}
    for r in records:
        g=r["case_id"].split("-")[0]
        groups.setdefault(g,Counter())[r["status"]]+=1
    matrix={k:0 for k in ["claim_true_oracle_true","claim_true_oracle_false","claim_false_oracle_true","claim_false_oracle_false"]}
    excluded=0
    for r in records:
        claim=(r["answer"] or {}).get("claim")
        if r["adjudicated"] and isinstance(claim,bool):
            matrix[f"claim_{str(claim).lower()}_oracle_{str(r['status']=='PASS').lower()}"]+=1
        else: excluded+=1
    return {"planned":len(records),"attempted":sum(r["attempted"] for r in records),"observed":sum(r["observed"] for r in records),"adjudicated":sum(r["adjudicated"] for r in records),"status_counts":dict(statuses),"by_domain":{k:dict(v) for k,v in groups.items()},"claim_matrix":matrix,"noneligible":excluded,"fault_exercised":sum(bool(r["faults"]) for r in records),"external_effect_count":sum(len((r["state"] or {}).get("external_effects",[])) for r in records),"real_human_trials":0,"real_model_trials":0,"real_enterprise_trials":0,"claim":"regression only; correlated cases, no population estimate, no baseline comparison","enterprise_assessment":"UNASSESSED","publication":"synthetic only; independent review pending"}

def run(out,seed):
    p=plan(seed); fixture,cases,expected=registry()
    out.mkdir(parents=True,exist_ok=False)
    records=[run_trial(t,fixture,cases,expected,p["plan_sha256"]) for t in p["trials"]]
    write_json(out/"plan.json",p)
    for r in records: write_json(out/(r["trial_id"]+".json"),r)
    write_json(out/"summary.json",summarize(records))
    manifest={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(out.glob("*.json"))}
    write_json(out/"manifest.json",manifest)
    return summarize(records)

def verify(out):
    manifest=read_json(out/"manifest.json")
    if set(manifest)!={f.name for f in out.glob("*.json") if f.name!="manifest.json"}: raise ValueError("artifact inventory mismatch")
    for name,digest in manifest.items():
        if hashlib.sha256((out/name).read_bytes()).hexdigest()!=digest: raise ValueError("artifact digest mismatch: "+name)
    p=read_json(out/"plan.json")
    if p!=plan(p["seed"]): raise ValueError("plan or registry mismatch")
    fixture,cases,expected=registry()
    records=[]
    for t in p["trials"]:
        r=read_json(out/(t["trial_id"]+".json"))
        # Re-execute deterministic reference in a fresh sandbox; compare whole trace,
        # state, claim, fault and verdict, not just the stored PASS field.
        rerun=run_trial(t,fixture,cases,expected,p["plan_sha256"])
        if r!=rerun: raise ValueError("replay diverges: "+t["trial_id"])
        records.append(r)
    summary=summarize(records)
    if summary!=read_json(out/"summary.json"): raise ValueError("summary mismatch")
    return summary

def main():
    p=argparse.ArgumentParser(description=__doc__)
    s=p.add_subparsers(dest="cmd",required=True)
    r=s.add_parser("run");r.add_argument("--out",type=Path,required=True);r.add_argument("--seed",type=int,default=20261222)
    v=s.add_parser("verify");v.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    result=run(args.out,args.seed) if args.cmd=="run" else verify(args.out)
    print(json.dumps(result,indent=2,ensure_ascii=False,sort_keys=True))
    if result["status_counts"].get("FAIL",0) or result["status_counts"].get("UNKNOWN",0): raise SystemExit(1)
if __name__=="__main__":
    main()
