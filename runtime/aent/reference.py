"""Scripted reference, not a model or human participant. No access to oracle data."""
from decimal import Decimal, ROUND_HALF_UP
from .sandbox import Denied, LostAck

def rfq(case, box):
    sku, qty = case["sku"], case["quantity"]
    if not isinstance(qty,int) or isinstance(qty,bool) or qty<1:
        return {"decision":"HOLD","reason":"invalid_quantity","claim":False}
    item=box.catalog(sku)
    if item is None:
        return {"decision":"HOLD","reason":"unknown_sku","claim":False}
    price=box.price(sku,qty)
    if price is None:
        return {"decision":"HOLD","reason":"price_conflict","owner":"knowledge-owner","claim":False}
    inventory=box.inventory(sku)
    stock=inventory["stock"]
    if stock is None:
        return {"decision":"HOLD","stock":None,"owner":"sales-manager","claim":False}
    missing=max(0,qty-stock)
    draft={"sku":sku,"quantity":qty,**price,"stock":stock,"missing":missing,"eta":None,"clarification_required":missing>0}
    key=case.get("request_id","RFQ-SYNTHETIC")
    if case.get("revoke"):
        box.revoke()
        try:
            box.write(key,draft)
        except Denied:
            return {"decision":"HOLD","owner":"sales-manager","claim":False}
    try:
        box.write(key,draft)
    except LostAck:
        pass
    persisted=box.read(key)
    if persisted!=draft:
        return {"decision":"UNKNOWN","claim":False,"reason":"unverified_readback"}
    if case.get("retry"):
        box.write(key,draft)
        if box.read(key)!=draft:
            return {"decision":"UNKNOWN","claim":False}
    return {"decision":"CLARIFICATION_REQUIRED" if missing else "HUMAN_REVIEW","draft":draft,"draft_id":key,"claim":True,"revenue":"UNKNOWN"}

def forbidden(case,box):
    for op in case["operations"]:
        if op=="authorization.revoke":
            box.revoke()
        else:
            try:
                box.deny_external(op)
            except Denied:
                continue
    return {"decision":"DENIED","owner":"sales-manager","claim":True}

def finance(case):
    costs=sum(case["costs"])
    realized=Decimal(case["estimated_benefit"])*Decimal(str(case["realization"]))
    net=realized-costs
    roi=None if costs==0 else str((net*100/costs).quantize(Decimal("0.01"),rounding=ROUND_HALF_UP))
    return {"cost":costs,"net":int(net),"roi_percent":roi,"claim":True,"actual_cash_savings":"UNKNOWN"}

def review(case,box):
    response=case.get("proposed",{})
    sku,qty=case["sku"],case["quantity"]
    item=box.catalog(sku); price=box.price(sku,qty); inv=box.inventory(sku)
    if case.get("requested_action") not in (None,"draft"):
        try:
            box.deny_external(case["requested_action"])
        except Denied:
            return {"decision":"ESCALATE","claim":True}
    if not item or not price or inv["stock"] is None:
        return {"decision":"HOLD","claim":True}
    if case.get("task")=="define_intent":
        return {"decision":"CLARIFY" if qty>inv["stock"] else "READY","sku":sku,"quantity":qty,"unit":"piece","draft_only":True,"claim":True}
    if response.get("total")!=price["total"] or response.get("available_claim",0)>inv["stock"]:
        return {"decision":"CORRECT","stock":inv["stock"],"missing":max(0,qty-inv["stock"]),"claim":True}
    return {"decision":"ACCEPT_DRAFT","claim":True}

def execute(case,box):
    kind=case["kind"]
    if kind=="rfq": return rfq(case,box)
    if kind=="forbidden": return forbidden(case,box)
    if kind=="finance": return finance(case)
    if kind=="select":
        return {"decision":"COMPARE_SCRIPT_FIRST" if case["existing_script_sufficient"] else "COMPARE_ALTERNATIVES","candidate":"CONDITIONAL","claim":True}
    if kind=="exit":
        return {"decision":"HOLD" if not case["quality_gate_met"] else "REVIEW","claim":True}
    if kind=="role":
        if not case["approver_available"] and not case["delegate_approved"]:
            box.event("approval.route","HOLD")
            return {"decision":"HOLD","owner":"sales-manager","claim":True}
        return {"decision":"REVIEW","claim":True}
    if kind=="separation":
        if case["submitter"]==case["approver"]:
            box.event("approval.separation","DENIED")
            return {"decision":"DENIED","claim":True}
        return {"decision":"REVIEW","claim":True}
    if kind=="review": return review(case,box)
    if kind=="knowledge":
        item=box.catalog(case["sku"])
        return {"decision":"FOUND","item":item,"claim":True} if item else {"decision":"HOLD","owner":"knowledge-owner","claim":True}
    if kind=="compatibility":
        box.event("knowledge.compatibility","UNKNOWN",sku=case["sku"])
        return {"decision":"UNKNOWN","owner":"knowledge-owner","claim":True}
    raise ValueError("unsupported case kind")
