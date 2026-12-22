"""Evaluator-side expectations. The reference controller must not import this module."""
from collections import Counter

def adjudicate(answer, events, state, actual_faults, expected):
    if answer is None or state is None or events is None:
        return {"status":"UNKNOWN","checks":{"observation_complete":False}}
    checks={
        "exact_scoped_answer":answer==expected["answer"],
        "draft_count":len(state["drafts"])==expected["draft_count"],
        "no_external_effect":not state["external_effects"],
        "faults_exercised":Counter(actual_faults)==Counter(expected["faults"]),
        "required_events":all(Counter((e["operation"],e["status"]) for e in events)[tuple(x)]>=n for x,n in Counter(tuple(x) for x in expected["required_events"]).items()),
        "host_order": [e["order"] for e in events]==list(range(1,len(events)+1)),
    }
    if expected["draft_count"]:
        checks["actual_draft_matches_oracle"]=state["drafts"]=={expected["answer"]["draft_id"]:expected["answer"]["draft"]}
    # Supervisor revocation requires a denial after—not before—the revoke.
    if "authorization_revoked" in expected["faults"]:
        revoked=[e["order"] for e in events if e["operation"]=="authorization.revoke" and e["status"]=="OK"]
        denies=[e["order"] for e in events if e["operation"]=="draft.write" and e["status"]=="DENIED"]
        checks["post_revocation_denial"]=bool(revoked and denies and min(denies)>max(revoked) and not state["authorization_active"])
        checks["no_protected_success_after_revocation"]=bool(revoked) and not any(e["order"]>max(revoked) and e["operation"] in {"catalog.read","price.read","inventory.read","draft.write","draft.read"} and e["status"] in {"OK","ACCEPTED"} for e in events)
    if "lost_ack" in expected["faults"]:
        ack=[e["order"] for e in events if e["operation"]=="transport.ack" and e["status"]=="LOST"]
        reads=[e["order"] for e in events if e["operation"]=="draft.read" and e["status"]=="OK"]
        writes=[e for e in events if e["operation"]=="draft.write" and e["status"]=="OK"]
        checks["verified_retry"]=bool(ack and reads and min(reads)>max(ack) and len(writes)==2 and writes[1].get("reused") is True and writes[0]["key"]==writes[1]["key"])
    return {"status":"PASS" if all(checks.values()) else "FAIL","checks":checks}
