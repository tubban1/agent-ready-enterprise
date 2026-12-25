# Cross-domain requirement matrix (P0.2)

v0.1 · 2026-12-25 · RESEARCH CANDIDATE / NON-NORMATIVE. Requirement IDs are planning indices, not assessment criteria or mandatory product features. See [audit and sources](../audits/2026-12-25-COMMON-ARCHITECTURE-AUDIT.md), [concept model](COMMON_CONCEPT_MODEL.md), [conditional model](CONDITIONAL_READINESS.md) and [profiles](PROFILE_SPECIFICATION.md).

A common need is a question applicable across domains; its implementation and evidence depend on scope. No company is classified as file-only or system-only. A single task can span a file, a database, a person, an API and physical goods. The owner selects the minimum adequate implementation, not the most automated one.

## Canonical requirement register and cross-domain instantiations

E = Enterprise; Ed = Education; S = Science; G = government/city; H = household/individual. Examples are prospective, not verified results. ARE references are thematic links to current guidance or candidate attributes, not criterion equivalence. ENT identifiers refer to existing candidate items.

| ID / need | Evidence & negative example | E | Ed | S | G | H | Existing authority / reuse |
|---|---|---|---|---|---|---|---|
| CR-01 Purpose & alternative | Task, beneficiary, baseline, acceptance; reject no-value task | Quote | Prepare lesson | Reproduce result | Public inquiry | Plan purchase | A01 P0/T01; STR-01 |
| CR-02 Inventory & accountable owner | Capability ID/revision, authority, dependencies; missing owner | Catalog + ERP + buyer | Syllabus + teacher | Dataset + lab | Rule + office | Household records | A01 P1/T02; ORG-01, OPS-01 |
| CR-03 Audience-scoped discovery | Relevant path within budget; deny private metadata; fixed known path allowed | Find approved supplier | Find licensed materials | Find method | Find public service | Find local file | S04 DISCOVERABLE/G01; KNW-03 |
| CR-04 Semantics & data fitness | Units, identifiers, scope, provenance; conflicting stale rule | SKU/currency | Rubric version | Units/calibration | Eligibility effective date | Invoice currency | G02; KNW-01/02/04 |
| CR-05 Task contract & coordination | Inputs/output, state, handoffs, ownership; receipt without execution | RFQ to buyer | Teacher reviews plan | Lab queues test | Case routing | Human approval | G03/G08, T03; OPS-01/02 |
| CR-06 Authority & safety | Principal, allowed/denied effects, scope/expiry; revoked access denied | Draft not send | No student disclosure | Licensed dataset | No private case access | No purchase without consent | G04/T04; ORG-01/02 |
| CR-07 Execution & actual effects | Native task/outcome observation; false success or duplicate action | Draft stored once | Export correct lesson | Recompute output | Correct rule answer | Correct budget sum | G03; OPS-02 |
| CR-08 Failure & lifecycle | Detect, reconcile, retry safely or stop; lost acknowledgement | Duplicate quote | Stale source | Failed job | Incomplete request | Missing file | G05; OPS-03, ORG-03 |
| CR-09 Evidence & review | Independent oracle, version, missingness, conflict; screenshot alone insufficient | Authoritative price | Educator rubric | Re-run by reviewer | Policy citation audit | Recompute totals | G06/S05/S07/E00; WRF-03 |
| CR-10 Resource & value | Cost, effort, time per attempt and accepted outcome; unknown not zero | Quote cost | Teacher time | Compute budget | Case resolution | Time saved | G07/A01 P8/T06; STR-01/03/04, OPS-04 |
| CR-11 Change & withdrawal | Version, expiry, incident, recheck and revocation; outdated rule cannot silently remain active | Price list update | New curriculum | Dataset revision | New policy | New preference | G08/T05/T09; KNW-02, ORG-03/04 |
| CR-12 Human oversight & handoff | Role, competence to check specific task, escalation, right to stop; no employee ranking | Buyer signoff | Educator review | Qualified researcher | Responsible official | Owner approves | S03 boundary/A01; WRF-01/02/03/04 |
| CR-13 Privacy & evidence custody | Data minimization, purpose, retention, disclosure permission; leaked metadata | Customer file | Student data | Sensitive participant data | Private citizen record | Personal documents | G04/G06/S10; ORG-02/04 |
| CR-14 Composition & dependencies | Critical transitions, external/human/physical boundaries, separate oracles; component pass insufficient | Spreadsheet → ERP draft → buyer | LMS + teacher | Instrument + notebook | Multiple agencies | Calendar + household member | S03/G08; OPS-01/02/03 |

These IDs cover the current candidate design, not a proof of completeness. A requirement may be viewed from several domains. CR-06 describes enforceable scoped authority, CR-13 data handling; permission ≠ disclosure permission. CR-07 concerns actual effects, CR-09 warranted observation. CR-12 concerns relevant supervision, not general worker ability. Accessibility, localization, physical safety, legal requirements, long-lived communication, provenance, conflicting rights and nondigital constraints are explicit applicability/context tags; retain unmatched gaps rather than force them into a score.

## Enterprise additions, not new common standards

| Existing area | Enterprise-specific extension | Retain / delegate |
|---|---|---|
| Strategy | Portfolio/capital allocation, agent-mediated customer channels, margin and attribution | ENT-STR-01–04; CR-01/10 for shared baseline; STR-02 is commercial channel hypothesis, not universally required |
| Organization | Corporate delegation, authority hierarchy, segregation of duties, supplier exit, policy approval | ENT-ORG-01–04; CR-06/11/12/13 shared; engineering enforcement separately ARE |
| Operations | End-to-end business commitments, SLA, responsibility transitions, exceptions and compensation | ENT-OPS-01–04; CR-05/07/08/14 shared; domain oracle checks commercial semantics |
| Workforce | Role-based task supervision, training, sustainable workload and participation | ENT-WRF-01–04; CR-12 shared; not worker scoring or mandatory staff training in an OPC |
| Knowledge | Business rule steward, taxonomy, version arbitration and applicability to decisions | ENT-KNW-01–04; CR-03/04/11 shared; technical retrieval via ARE |
| Engineering | Software/interface/data properties across all domains | Existing ARE S03–S10 and current profiles; never introduce ENT engineering criteria |

Other domains own their unique acceptance rules: e.g. educator pedagogical review, scientific reproducibility and research consent, public-service mandate and rights, household consent. These are questions for domain experts, not presumed validated standards. Industry, scale and technology never decide applicability by themselves.

## Builder use

At Inventory select CR-01/02 and identify dependencies; at Assessment mark each CR applicable/not applicable/undetermined; at Design state contract, appropriate exposure, effects and oracle; at Implementation choose the minimum adequate native method; at Verification link evidence and preserve negatives; at Publication scope access and owner approval; at Evolution revisit changes. Use existing [capability card](templates/asset-capability-card.md), [task evidence record](templates/task-evidence-acceptance.md) and A01 P0–P8; no new mandatory form. An unattended file-only transfer can still be high risk; a public description can be safe without OAuth. A physical or legal action can remain human-only.
