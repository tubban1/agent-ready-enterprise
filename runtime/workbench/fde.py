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

def assigned_scope(cur,project_id,subject,customer_scope):
    """Read current trusted records; missing records deny access."""
    cur.execute("""SELECT q.criteria,a.scope FROM aent_fde_qualifications q
      JOIN aent_fde_assignments a ON a.subject=q.subject
      JOIN aent_enterprise_projects p ON p.id=a.project_id
      JOIN aent_enterprise_members o ON o.tenant=p.tenant AND o.subject=a.owner_subject AND o.role='OWNER'
      WHERE a.project_id=%s AND q.subject=%s AND q.domain='enterprise'
      AND q.status='ACTIVE' AND q.expires_at>now()
      AND NOT a.revoked AND a.expires_at>now()""",(project_id,subject))
    row=cur.fetchone()
    if not row:raise PermissionError("Active FDE qualification and project assignment required")
    return frozenset(customer_scope)&frozenset(row[0])&frozenset(row[1])
