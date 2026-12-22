"""Private, offline enterprise diagnosis: evidence gaps and actionable work backlog."""
import argparse
import html
import json
from collections import Counter
from pathlib import Path
from aent.assessment import template, validate
from aent.runner import ROOT,sha
from .live import safe_path,put

def report(record):
    issues=validate(record)
    if issues:raise ValueError("invalid evidence register: "+"; ".join(issues))
    reg=json.loads((ROOT/"fixtures/criteria.json").read_text())
    domains={}
    backlog=[]
    for row in record["criteria"]:
        id=row["criterion_id"];c=reg[id];domain=c["domain"]
        g=domains.setdefault(domain,Counter());g[row["verdict"]]+=1
        if row["risk_gate"]!="CLEAR" and row["verdict"]!="NOT_APPLICABLE":
            priority="P0";action="Resolve authorization/risk gate with accountable owner before real effects."
        elif row["verdict"] in {"UNKNOWN","BLOCKED"}:
            priority="P1";action="Collect missing scope-specific evidence and execute candidate test."
        elif row["verdict"]=="FAIL":
            priority="P1";action="Remediate observed failure and independently retest."
        elif row["verdict"]=="PASS":
            priority="P2";action="Verify reviewer independence and original evidence; monitor changes."
        else:
            priority="P2";action="Reconfirm applicability when scope changes."
        backlog.append({"id":id,"domain":domain,"name":c["name"],"priority":priority,"action":action,
                        "evidence_required":c["evidence_requirement"],"test_method":c["method"],"candidate_acceptance":c["provisional_oracle"],
                        "counterexample":c["counterexample"],"document":c["document"],"declared_verdict":row["verdict"],"risk_gate":row["risk_gate"],
                        "reviewer_verified":False,"observed_status":row["observed_status"]})
    backlog.sort(key=lambda r:(r["priority"],r["id"]))
    return {"scope_id":record["scope_id"],"register_sha256":sha(record),"status":"UNASSESSED","review":"INDEPENDENT_REVIEW_REQUIRED",
            "domains":{k:dict(v) for k,v in domains.items()},"engineering":{"status":"REFERENCE_ONLY","references":len(record["engineering_refs"]),"note":"ARE reports are not converted to AEnt scores."},
            "release_gate":"HOLD_REAL_EFFECTS" if any(r["priority"]=="P0" for r in backlog) else "REVIEW_BEFORE_REAL_EFFECTS",
            "backlog":backlog,"limitations":"Structured planning only; supplied evidence metadata and reviewer claims are not authenticated. No maturity, certification, ROI or deployment decision."}

def render(r):
    e=lambda x:html.escape(str(x),quote=True)
    domain_rows="".join(f"<tr><th>{e(k)}</th><td>{e(sum(v.values()))}</td><td>{e(v.get('UNKNOWN',0))}</td><td>{e(v.get('BLOCKED',0))}</td><td>{e(v.get('FAIL',0))}</td><td>{e(v.get('PASS',0))}</td></tr>" for k,v in r["domains"].items())
    tasks="".join(f"<article><h3>{e(x['id'])} · {e(x['name'])}</h3><p class='tag'>{e(x['priority'])} · {e(x['declared_verdict'])} · {e(x['risk_gate'])}</p><p>{e(x['action'])}</p><dl><dt>Evidence</dt><dd>{e(x['evidence_required'])}</dd><dt>Test</dt><dd>{e(x['test_method'])}</dd><dt>Acceptance (candidate)</dt><dd>{e(x['candidate_acceptance'])}</dd><dt>Counterexample</dt><dd>{e(x['counterexample'])}</dd></dl></article>" for x in r["backlog"])
    return f"""<!doctype html><html lang="zh"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AEnt diagnostic report</title><style>
body{{font-family:system-ui,sans-serif;background:#f4f6f9;color:#142338;margin:0}}main{{max-width:1080px;margin:auto;padding:24px}}header{{border-bottom:1px solid #b8c4d5;padding:8px 0 18px}}h1{{margin:0;font-size:clamp(1.6rem,4vw,2.2rem)}}h2{{margin-top:32px}}.gate{{color:#8a4214;font-weight:700}}table{{width:100%;border-collapse:collapse;background:white}}th,td{{padding:12px;text-align:left;border-bottom:1px solid #dde3ea}}.scroll{{overflow:auto}}.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,350px),1fr));gap:12px}}article{{background:#fff;padding:16px;border:1px solid #dde3ea;border-radius:8px;overflow-wrap:anywhere}}h3{{margin:0}}.tag{{font-size:.82rem;color:#315579;font-weight:700}}dt{{font-weight:bold}}dd{{margin:0 0 10px}}footer{{color:#4d5b6b;padding-top:20px}}</style></head><body><main><header><h1>Agent-Ready Enterprise · 证据诊断</h1><p>Scope: {e(r['scope_id'])} · {e(r['status'])}</p><p class="gate">{e(r['release_gate'])}</p><p>{e(r['limitations'])}</p></header><h2>五领域证据状态（申报值，不是认证）</h2><div class="scroll"><table><thead><tr><th>Domain</th><th>总计</th><th>Unknown</th><th>Blocked</th><th>Fail</th><th>Declared pass</th></tr></thead><tbody>{domain_rows}</tbody></table></div><h2>Engineering</h2><p>{e(r['engineering']['note'])} References: {e(r['engineering']['references'])}</p><h2>实施和补证任务</h2><div class="cards">{tasks}</div><footer>Source register SHA-256: {e(r['register_sha256'])} · Private local artifact · Independent review required</footer></main></body></html>"""

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest="cmd",required=True)
    n=sub.add_parser("init");n.add_argument("--scope",required=True);n.add_argument("--out",type=Path,required=True)
    r=sub.add_parser("report");r.add_argument("--register",type=Path,required=True);r.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    if a.cmd=="init":put(safe_path(a.out),template(a.scope));return
    record=json.loads(safe_path(a.register).read_text());result=report(record)
    out=safe_path(a.out);out.mkdir(mode=0o700,exist_ok=False)
    put(out/"diagnosis.json",result)
    with (out/"diagnosis.html").open("x",encoding="utf-8") as f:f.write(render(result))
    print(json.dumps({"status":result["status"],"release_gate":result["release_gate"],"backlog":len(result["backlog"]),"out":str(out)}))
if __name__=="__main__":main()
