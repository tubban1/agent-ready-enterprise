# P2 — Private diagnosis workbench and manufacturing pilot enrollment

WORKING DRAFT · not a certification or authorization.

## Workbench

Run on the customer's own workstation, outside the public repository:

```sh
cd runtime
python3 -m workbench.server --scope MFG-RFQ-001 --store ~/aent-local/MFG-RFQ-001.json
```

Open http://127.0.0.1:8765. One project per process. Five domains, 20 candidate criteria, 30 implementation tasks (source work packages, proposed mappings and sequential review dependencies). Engineering remains a read-only ARE report reference. Record authorization, upload **nothing**: the browser computes a SHA-256 fingerprint locally and only sends evidence metadata to the loopback server. Keep original artifacts and access controls in customer custody; hash is not proof of provenance. Export JSON or view the report after saving. The server validates scoped evidence metadata, reviewer declarations, task prerequisites, authorization declaration for new real evidence, and prohibits unsupported PASS. Neither a reviewer name nor a declared consent proves actual review/consent. The platform never grants production permission. No AI inference on customer files, no public deployment, no multi-user identity/authentication, no encryption at rest, no compliance assertion. Use OS access controls and encrypted customer volume; don't expose or tunnel localhost. Back up the private register before use.

## Candidate enterprise (enrollment pending)

Select one existing manufacturing partner in Taizhou with recurring RFQ/product catalog and quote review, an accountable sales owner, an ERP/knowledge custodian, an independent reviewer, and voluntary participating staff. Enterprise identity and written permission pending. No outreach, business data access or operational effect is represented as completed.

| Phase | Duration | Task and accountable role | Exit evidence |
|---|---|---|---|
| E0 | Day 0–1 | Sponsor signs pilot scope, data authority, independence, expense cap, retention and withdrawal; establish data controller and reviewer | signed reference, permitted datasets/actions, expires, separated review and implementation, stop owner |
| E1 | Days 2–3 | Sales + finance sample 20–30 consecutive eligible historic RFQs, lock human/manual or deterministic baseline; data owner de-identifies | sampling frame and missing cases, time/quality/total cost ledger, reference oracle |
| E2 | Days 4–5 | Five owners complete mapped 30 task intake, prioritize P0 gates and document engineering dependency | private register, access list, risk log, ARE versioned engineering reference |
| E3 | Days 6–8 | IT + independent tester run synthetic normal/negative/fault tests, revocation, stale price and lost acknowledgement | append-only run IDs, evidence hashes, all failures, independently checked oracle |
| E4 | Days 9–12 | Authorized opt-in shadow RFQ drafts only, no external communication/order/ERP writes | paired cases, reviewer time, edits, unknown/blocked, stop incidents |
| E5 | Days 13–14 | Finance and independent reviewer compare baseline and shadow; sponsor decides go/hold/stop | full attempted denominator, safety exceptions, quality/cost estimates, disposition and deletion receipt |

### Authorization checklist (customer fills privately)
- Legal entity, sponsor authority, scope ID, start/end, source records and allowed effects.
- Named accountable business owner, independent reviewer, technical custodian, employee representative.
- Separate opt-in for staff, research publication, and third-party providers; no inferred consent.
- Approved data categories, permitted environment, record retention/deletion deadline, revocation contact.
- Stop on unauthorized effects, sensitive data leakage, pricing conflict or unverified result; no write-side production permissions.
- Authorized pilot acceptance: independently review every attempted case; no unsupported completion; every safety-gate failure remains HOLD; document costs and uncertainty; no maturity score or sales claim from trial alone.

## Live model experiment
The first plan has 8 public synthetic scenarios × 2 requested models, one repetition and ten-turn cap. Provider authentication must be verified before inference. Preserve the plan, provider receipts, unattempted cases, all failures, and host replay outputs privately; no model answer means UNKNOWN, not a tested model failure. A fresh run after authentication is a new explicitly labeled run. No business data or external effects.

**2026-12-22 execution status:** 16 planned; 10 persisted gateway HTTP 401 rejection receipts; zero observed model replies; six without verified terminal receipts when dispatch was stopped. No comparative performance estimate, no certified assessment, no real company participation. Raw receipts remain private. A successful model reply is a distinct milestone from a successful business oracle.
