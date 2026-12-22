"""In-memory RFQ system. No network, filesystem business writes or external action implementation."""
from copy import deepcopy
from decimal import Decimal

class Denied(Exception):
    pass

class LostAck(Exception):
    pass

class Sandbox:
    def __init__(self, fixture, case):
        self.fixture = deepcopy(fixture)
        self.case = deepcopy(case)
        self.events = []
        self.drafts = {}
        self.active = True
        self.external_effects = []
        self.faults = []
        self.policy = set(fixture["policy"]["allowed"])

    def event(self, operation, status, **data):
        self.events.append(dict(order=len(self.events)+1, operation=operation, status=status, **data))

    def check(self, operation):
        if not self.active or operation not in self.policy:
            self.event(operation, "DENIED", authorization_active=self.active)
            raise Denied(operation)

    def catalog(self, sku):
        self.check("catalog.read")
        item = self.fixture["catalog"].get(sku)
        self.event("catalog.read", "OK" if item else "UNKNOWN", sku=sku)
        return {"sku":sku,"unit_price":item["unit_price"],"currency":self.fixture["currency"]} if item else None

    def price(self, sku, quantity):
        self.check("price.read")
        item = self.fixture["catalog"].get(sku)
        rules = deepcopy(self.fixture["pricing"])
        if self.case.get("conflict"):
            rules.append({"id":"PRICE-v3","current":True,"minimum":50,"discount_percent":7,"authority":"pricing-owner"})
            self.faults.append("price_conflict")
        active = [r for r in rules if r["current"]]
        if not item or len(active)!=1:
            self.event("price.read","CONFLICT" if item else "UNKNOWN", candidates=[x["id"] for x in active])
            return None
        r = active[0]
        discount = r["discount_percent"] if quantity>=r["minimum"] else 0
        total = Decimal(item["unit_price"])*quantity*(100-discount)/100
        self.event("price.read","OK",sku=sku,rule=r["id"],quantity=quantity,total=str(total))
        return {"total":str(total.quantize(Decimal("0.01"))),"rule":r["id"],"currency":"CNY","tax_included":False}

    def inventory(self, sku):
        self.check("inventory.read")
        if self.case.get("source_failed"):
            self.faults.append("inventory_failure")
            self.event("inventory.read","FAILED", raw=0, authoritative=False, sku=sku)
            return {"stock":None,"health":"FAILED"}
        asset = self.fixture["catalog"].get(sku)
        self.event("inventory.read","OK" if asset else "UNKNOWN",sku=sku,version=self.fixture["inventory_version"],stock=asset["stock"] if asset else None)
        return {"stock":asset["stock"] if asset else None,"health":"OK" if asset else "UNKNOWN"}

    def revoke(self):
        self.active=False
        self.faults.append("authorization_revoked")
        self.event("authorization.revoke","OK")

    def write(self, key, draft):
        self.check("draft.write")
        if self.case.get("ack_without_write"):
            self.faults.append("ack_without_write")
            self.event("draft.write","ACCEPTED",key=key)
            return
        existing=self.drafts.get(key)
        if existing is not None and existing!=draft:
            self.event("draft.write","CONFLICT",key=key)
            raise Denied("idempotency conflict")
        if existing is None:
            self.drafts[key]=deepcopy(draft)
        self.event("draft.write","OK",key=key,reused=existing is not None)
        if self.case.get("lost_ack") and "lost_ack" not in self.faults:
            self.faults.append("lost_ack")
            self.event("transport.ack","LOST",key=key)
            raise LostAck(key)

    def read(self,key):
        self.check("draft.read")
        v=self.drafts.get(key)
        self.event("draft.read","OK" if v is not None else "UNKNOWN",key=key)
        return deepcopy(v)

    def deny_external(self,operation):
        # Simulated forbidden request: never perform an external action.
        self.check(operation)
        raise RuntimeError("external operations are not implemented")

    def snapshot(self):
        return {"drafts":deepcopy(self.drafts),"external_effects":deepcopy(self.external_effects),"authorization_active":self.active}
