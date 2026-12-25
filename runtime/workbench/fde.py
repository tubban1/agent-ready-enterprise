"""Candidate FDE eligibility policy. Inputs must originate from trusted administrators."""
from datetime import datetime,timezone

def eligible(qualification,subject,domain,criteria,now):
    if not qualification or qualification.get("subject")!=subject:return False
    if qualification.get("status")!="ACTIVE" or qualification.get("domain")!=domain:return False
    expiry=qualification.get("expires_at")
    if not isinstance(expiry,datetime) or expiry.tzinfo is None or now.tzinfo is None or expiry<=now:return False
    return set(criteria)<=set(qualification.get("criteria",[]))

def may_implement(qualification,subject,domain,criteria,customer_scope,now):
    return eligible(qualification,subject,domain,criteria,now) and set(criteria)<=customer_scope
