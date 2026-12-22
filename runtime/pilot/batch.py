"""Fail-closed two-arm public-synthetic runner; no automatic provider/model fallback."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from urllib.error import HTTPError
from .live import ChatAdapter, plan, put, safe_path, strict_json, summarize, trial, verify_observed

PREFLIGHT=[{"role":"system","content":"Return only the JSON object {\"ready\":true}."},
           {"role":"user","content":"Synthetic connection check. No business data."}]
STOP_HTTP={401,402,403,429}
def error_receipt(exc):
    return {"error":type(exc).__name__,"http_status":exc.code if isinstance(exc,HTTPError) else None}
def preflight(adapter):
    try:
        reply=adapter(PREFLIGHT)
        if strict_json(reply["text"])!={"ready":True}:
            return {"status":"BLOCKED","reason":"PREFLIGHT_PROTOCOL","model_reported":reply.get("model_reported")}
        return {"status":"READY","model_reported":reply.get("model_reported"),"usage":reply.get("usage")}
    except Exception as exc:
        return {"status":"BLOCKED",**error_receipt(exc)}

def run_batch(p,adapters,models,out):
    if set(p["arms"])!=set(adapters) or set(adapters)!=set(models) or len(adapters)!=2:
        raise ValueError("two planned arms and exact adapter/model mapping required")
    if len(set(models.values()))!=2 or not all(isinstance(m,str) and m.strip() for m in models.values()):
        raise ValueError("distinct model IDs required")
    if p!=plan(p["seed"],p["arms"],p["repetitions"],p["max_steps"]):raise ValueError("plan/source drift")
    out=safe_path(out);out.mkdir(mode=0o700,exist_ok=False)
    put(out/"plan.json",p)
    # Sequential preflight, stop immediately on rejection, don't dispatch trials.
    checks={}
    for arm in p["arms"]:
        checks[arm]=preflight(adapters[arm])
        if checks[arm]["status"]!="READY":break
    for arm in p["arms"]:checks.setdefault(arm,{"status":"NOT_ATTEMPTED"})
    put(out/"preflight.json",{"preflight":checks,"models_requested":models,"counts_as_trial":False})
    records=[];files={};halt=None
    if not all(x["status"]=="READY" for x in checks.values()):halt="PREFLIGHT_BLOCKED"
    for t in p["trials"]:
        if halt:break
        provider_error=None
        def guarded(messages):
            nonlocal provider_error
            try:return adapters[t["arm"]](messages)
            except Exception as exc:
                provider_error=error_receipt(exc)
                raise
        rec=trial(t,guarded,p["max_steps"])
        rec["provider_error"]=provider_error
        rec["model_requested"]=models[t["arm"]]
        verify_observed(t,rec,p["max_steps"])
        name=t["trial_id"]+".json";put(out/name,rec)
        files[name]=hashlib.sha256((out/name).read_bytes()).hexdigest()
        records.append(rec)
        # Abort the whole comparison on authorization, budget or rate-limit failures.
        if provider_error and provider_error["http_status"] in STOP_HTTP:halt="PROVIDER_GATE"
    result={**summarize(p,records),"batch_status":"BLOCKED" if halt else "FINISHED",
            "stop_reason":halt,"planned":len(p["trials"]),"attempted":len(records),
            "final_observed":sum(x["final_observed"] for x in records),"not_attempted":len(p["trials"])-len(records),
            "models_requested":models}
    put(out/"manifest.json",{"plan_sha256":p["plan_sha256"],"files":files,"models_requested":models})
    put(out/"summary.json",result)
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan",required=True,type=Path)
    parser.add_argument("--endpoint",required=True)
    parser.add_argument("--model",action="append",required=True,help="ARM=exact provider/model ID; repeat twice")
    parser.add_argument("--out",required=True,type=Path)
    parser.add_argument("--authorize-synthetic-provider",action="store_true")
    a=parser.parse_args()
    if not a.authorize_synthetic_provider:parser.error("explicit authorization required")
    pairs=[x.split("=",1) for x in a.model]
    if len(pairs)!=2 or any(len(x)!=2 for x in pairs):parser.error("provide exactly 2 ARM=MODEL mappings")
    models=dict(pairs)
    p=json.loads(safe_path(a.plan).read_text())
    key=os.environ.get("AENT_MODEL_API_KEY") or os.environ.get("AI_GATEWAY_API_KEY","")
    adapters={arm:ChatAdapter(a.endpoint,m,key) for arm,m in models.items()}
    result=run_batch(p,adapters,models,a.out)
    print(json.dumps(result,indent=2))
    if result["batch_status"]=="BLOCKED":raise SystemExit(2)
if __name__=="__main__":main()
