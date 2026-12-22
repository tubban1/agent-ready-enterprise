"""Host bridge for external model orchestrators; no provider key or network in host."""
import json,sys
from .live import trial,plan,put,safe_path

class NeedReply(Exception): pass
def advance(t,replies,max_steps):
    i=0;pending=None
    def adapter(messages):
        nonlocal i,pending
        if i==len(replies):
            pending=messages
            raise NeedReply()
        r=replies[i];i+=1
        if r.get("error"):raise RuntimeError(r["error"])
        return r
    result=trial(t,adapter,max_steps,"VERCEL_GATEWAY_MODEL_REQUESTED")
    if pending is not None and result["failure"]=="NeedReply":
        return {"done":False,"messages":pending}
    return {"done":True,"record":result}
def main():
    args=json.load(sys.stdin)
    if args["operation"]=="plan":
        result=plan(args["seed"],args["arms"],1,args["max_steps"])
    elif args["operation"]=="advance":
        result=advance(args["trial"],args["replies"],args["max_steps"])
    else:raise ValueError("unknown operation")
    if args.get("out"):put(safe_path(args["out"]),result)
    print(json.dumps(result,ensure_ascii=False))
if __name__=="__main__":main()
