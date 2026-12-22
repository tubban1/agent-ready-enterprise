# ADR-001 — Separate ARE and Agent-Ready Enterprise
Status: accepted repository separation and public research boundary; working draft methods; license and operational review controls remain decisions for the owner.
Date: 2026-12-22. Scope: AEnt draft engineering; not an ARE standards change.

## Decision
Use **Agent-Ready Enterprise** (AEnt) as an independent repository and product family. Repository: `tubban1/agent-ready-enterprise`. Owner approved a public methods repository, private enterprise data and independent commercial implementation. Original review staging: isolated `enterprise/` subtree on the ARE draft branch; no merge into ARE main. Migration provenance records the exact source commit and blob hashes; license and future maintainers remain to be selected. Do not move or rename the existing ARE repo, criteria, APIs, evidence, production sites, issues or research history.

| Boundary | ARE | Agent-Ready Enterprise |
|---|---|---|
| Research object | Software / interface / data contributions to conditional task execution | Enterprise strategy, organization, operations, workforce and knowledge |
| Authority | Existing S01–S10, engineering profiles, developer framework and research | Separate candidate ENT registry, experimental methods, governance |
| Product | Technical readiness and developer tooling | Diagnostics, workflow delivery, training, knowledge governance and continuous regression |
| Evidence | Existing engineering profile/service/original artifacts | Scoped organization/process evidence; references to ARE, never duplicated scores |
| Ownership | Engineering scientific review/maintainers | enterprise domain owners and reviewer independent of implementation/sales |
| Releases | Existing ARE gates and versions unchanged | Own independent version, CI, data retention, release policy |
| Data | Public technical repository and scoped private evidence | Public methods and synthetic fixtures; private client evidence and commercial contracts |

Alternatives: one monorepo is easier to coordinate, but couples publication, access, release, review, vulnerability blast radius and enterprise client material to a public engineering standard. A third commercial service repository may later isolate client-specific integrations; not warranted for the first prototype. Do not create six repositories: the five domains share evidence and task lifecycle. Engineering remains an upstream reference.

## Dependency contract
Dependency is one-way: AEnt -> ARE. ARE does not depend on AEnt at build or release time. Refer to fixed commit URLs and exact assessment profile versions, with scope, target, report identity, result, evidence reference + hash, limitations and review. Importing an ARE result must not convert it into another score or change the original status. Unknown or stale compatibility remains UNKNOWN; do not silently follow main. No duplicated criteria; no shared write token, DB, intake or publish pipeline by default. Any future adapter calls existing authorized ARE endpoint, using current contracts and a separate scoped credential; no automatic publication.

## Release and migration gate
1. Public methods/synthetic visibility is approved. License, future maintainers and branch protection remain explicit owner/governance decisions; real enterprise data never enters this Git repository.
2. Copy the reviewed subtree, preserving Git provenance/manifest; set up own CI with no deployment.
3. Confirm pinned ARE contract links and test both repositories independently.
4. Review evidence classification and commercial conflicts before publication; don't infer customer consent from service contract.
5. Close staging draft as superseded once independent repo is verified; do not merge staging into ARE main. Optional ARE cross-link requires separate review.
6. Future changes to upstream technical criteria follow ARE governance only; conflicting changes block integration pending explicit compatibility review.

## Next engineering milestones
- P0 (this change): preserved draft docs, synthetic RFQ sandbox, 38 planned reference cases, deterministic replay, negative controls, separate assessment register, local action port, CI command.
- P1: independent oracle review + hidden fixture; secure host-controlled action transport for actual model baseline/treatment runs; pre-registered run plan and private logs; no uncontrolled production state; same observation window/permissions for all arms.
- P2: authorized manufacturing partner, actual employees and process owners; parallel tasks, informed participation and delayed human test; independent business/financial review; incident stop rules. No employment decisions.
- P3: integrate existing ARE reports by pinned contracts; pilot product diagnostic/implementation packages and independent reviewer workflow. Separate QA from paid delivery; anonymized aggregate only if approved.
