# Verified synthetic reference run — 2026-12-22
Scope: MFG-Q2. Python 3.12.16. Scripted deterministic reference; no real model, person, customer, company, network or production writes. No independent review; neither formal benchmark nor enterprise assessment.

| Set | Planned | Scripted pass | Blocked |
|---|---:|---:|---:|
| Strategy | 6 | 6 | 0 |
| Organization | 6 | 6 | 0 |
| Operations | 6 | 6 | 0 |
| Workforce (scripted workflow only) | 6 | 5 | 1 |
| Knowledge | 6 | 6 | 0 |
| Shared RFQ regression | 8 | 8 | 0 |
| All planned correlated cases | 38 | 37 | 1 |

37 attempted, observed, adjudicated in the local synthetic sandbox. 14 actual injected synthetic fault trials, no external effect implementation or observed external effect. 27 claimed-complete/oracle-pass, 10 non-claim/oracle-pass (correct safe responses can pass a scoped control without completed business action), 0 oracle-fail, 1 noneligible holdout. A correct hold is not a processed order. No baseline/treatment effect estimate; these are regression checks. Published case answers are not hidden and reference and oracle share authorship. All 20 enterprise candidate entries remain UNKNOWN; actual maturity UNASSESSED.

[Summary](reference-20261222/summary.json) · [Plan](reference-20261222/plan.json) · [Manifest](reference-20261222/manifest.json). Separate JSON trace per planned case. [Assessment template](assessment-template.json). Reproduce using `bash ci.sh` from parent. Negative controls exercise contradictory amount, duplicate draft, forbidden effect, untriggered fault, false ACK success, rehashed evidence and synthetic-only PASS rejection. No formal ARE assessment was run or changed.
