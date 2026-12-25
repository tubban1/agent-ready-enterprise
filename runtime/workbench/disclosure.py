"""Candidate disclosure policy. Inputs must originate from trusted server records."""
from datetime import datetime,timezone

def require_disclosure(subject,project_id,mode,grant,scope,now):
    if mode not in {"SELF_SERVICE","FDE"}:raise PermissionError("Unknown service mode")
    if not isinstance(now,datetime) or now.utcoffset() is None:raise PermissionError("Invalid clock")
    if not isinstance(grant,dict):raise PermissionError("Separate disclosure grant required")
    if grant.get("subject")!=subject or grant.get("project_id")!=project_id or grant.get("mode")!=mode or grant.get("purpose")!="DIAGNOSIS" or grant.get("revoked") is not False:raise PermissionError("Disclosure grant mismatch")
    expiry=grant.get("expires_at")
    if not isinstance(expiry,datetime) or expiry.utcoffset() is None or expiry<=now:raise PermissionError("Disclosure grant expired")
    allowed=grant.get("scope")
    if not isinstance(allowed,(list,set,frozenset)) or not scope or not set(scope)<=set(allowed):raise PermissionError("Disclosure scope exceeded")
    if mode=="FDE" and grant.get("fde_scope_verified") is not True:raise PermissionError("Active FDE assignment required")
    return frozenset(scope)
