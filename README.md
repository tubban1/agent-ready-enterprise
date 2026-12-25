# Agent-Ready Enterprise (AEnt) — Engineering prototype v0.1
WORKING_DRAFT / NON-NORMATIVE / NOT_CERTIFIABLE · 2026-12-22

 
Official website: [aent.world2.co](https://aent.world2.co) · [MCP](https://aent.world2.co/mcp).
This is the independent public research-methods repository for Agent-Ready Enterprise. It is not part of the active ARE specification, product assessment, research claim registry or production service. The separation is recorded in [ADR-001](architecture/ADR-001-repository-boundary.md); [migration provenance](architecture/migration-provenance.json) pins the source draft. ARE profiles and original evidence are unchanged. The English ADR/runtime docs guide engineering; the original Chinese domain documents are independent draft discussions, not translated ARE standards.

[Shared local implementation toolkit](https://agentready.world2.co/methodology/) · [Common task crosswalk](docs/implementation/Common-task-crosswalk.md). Mixed resources are normal; use the same planning method without introducing a new engineering standard.

## Operating model

- **Open research methods:** public working drafts, schemas, synthetic fixtures, scripts, limitations and peer review. No claims of certification or empirically validated enterprise readiness.
- **Private enterprise data:** real client records, employee assessable work, operation logs, credentials and commercial terms never enter this public Git repository or CI artifacts.
- **Independent commercial implementation services:** separate customer-controlled environments, accounts, storage, authorization and paid implementation delivery. No commercial purchase may determine a research finding or an ARE result. See [governance and independence](governance/research-independence.md), [data boundary](governance/data-boundary.md), and [implementation boundary](governance/commercial-services.md).

Public visibility permits inspection. Formal code/documentation reuse licenses are not yet selected; do not represent the project as OSI-licensed until an explicit license is adopted.

## Source and scope
- [Framework v0.1](docs/Framework-v0.1.md) and [five-domain documentation](docs/README.md) — 35 domain docs, original shared drafts and Engineering reference. Two private file links/IDs were removed from GitHub copy; the provided original document manifest is retained as provenance, and the sanitized docs manifest reflects this copy.
- [Upstream dependency lock](dependency-lock.json) — exact ARE and research snapshots; no existing criteria copied or modified.
- [Architecture decision](architecture/ADR-001-repository-boundary.md) — independent governance/versioning and migration gate.
- [Pilot results](results/README.md) — actual scripted synthetic output with trace, plan, manifest, replay; not a real benchmark of agents, employees or companies.
- [Candidate register template](results/assessment-template.json) — all 20 candidate entries UNKNOWN. No enterprise maturity or combined score is assigned.

## P1 — controlled Agent pilot and diagnostic MVP
See [P1 live Agent and diagnosis](docs/pilot/P1-live-agent-and-diagnosis.md): isolated external-model protocol, private evidence output, eight planned scenarios per arm, offline evidence-gap report. No live model results or enterprise readiness claims.

## Quick start
Python 3.12 tested, standard library only. No network, API keys, production systems or real business records.
From this directory:

```sh
bash ci.sh
cd runtime
python3 -m aent.runner run --out /tmp/new-aent-reference --seed 20261222
python3 -m aent.runner verify --out /tmp/new-aent-reference
python3 -m aent.assessment init --scope MFG-Q2-PILOT --out /tmp/new-aent-assessment.json
python3 -m aent.assessment validate --file /tmp/new-aent-assessment.json
```

Choose new output paths; no overwrite. The sandbox uses an in-memory fixture and enumerated operations; no network and no implementation of sending, orders, payment or production writes. Ledger records actual isolated state, denied requests, fault triggers, readback and deterministic logical draft identity. Expected outputs are stored separately from the script in `runtime/fixtures/oracle.json`; authored in the same prototype, not independently scientifically validated or hidden. Replay checks all trace/state/answers against a fresh deterministic run and SHA-256; hashes establish integrity relative to this registry, not provenance, truth or identity. Shared RFQ cases are correlated; do not count repeated variants as independent samples.

The source copy contains public training/fixture answers. It must NOT be used as a blinded evaluation. WRF-B06 is deliberately BLOCKED, because independent hidden content and a consenting human work sample are not provided. Strategy is tested only as decision arithmetic, Organization as simulated permission/roles, Operations as isolated workflow, Workforce as a scripted review workflow, Knowledge as rule/source handling. No real human, model or firm was evaluated. The candidate assessment validator checks metadata structure and refuses synthetic-only PASS; it cannot authenticate private review or evidence, infer maturity, or automatically assign a result.

### Local action port (future model/human integration)
```sh
python3 -m aent.session --case RFQ-01 --out /tmp/new-aent-session.json
```

Read the first line (task). Submit JSON lines, e.g. `{"action":"catalog.read"}`, `{"action":"price.read"}`, `{"action":"inventory.read"}`, `{"action":"draft.write","draft":{"sku":"A-100","quantity":40,"total":"4000.00"}}`, `{"action":"draft.read"}`. EOF closes the session and writes host-observed exchange/state. Attempts to send e-mail or access internal cost are denied; a draft can be incorrect and still be persisted, so readback does not prove correctness. This port is an un-attested local mock, not a model runner, real MCP, production ERP or safe execution sandbox for arbitrary subprocesses. It is not blinded; for actual experiments use a separate trusted host, hidden evaluator, restricted participant access and pre-registration. No external commands or real agents were invoked in this turn.

### CI
`ci.sh` includes a public-path and fixture classification guard, then runs tests, new reference plan, replay, assessment initialization/validation and replay of stored evidence. The independent workflow under `.github/workflows/` runs on AEnt pushes/PRs; no deployment or upstream credentials. Existing ARE workflows are not modified. The guard is defense-in-depth, not a DLP product or permission boundary.

### Local enterprise diagnosis workbench (P2 draft)

`cd runtime && python3 -m workbench.server --scope MFG-RFQ-001 --store ~/aent-local/MFG-RFQ-001.json`

Open `http://127.0.0.1:8765`. Private local evidence metadata, 20 candidate criteria, 30 implementation tasks, and report / JSON export. See [pilot enrollment and privacy limits](docs/pilot/P2-workbench-and-enrollment.md).

### P2.1 — activation and proposed MCP boundary

[Model preflight / fail-closed batch and pilot activation gates](docs/pilot/P2-workbench-and-enrollment.md#activation-gates-p21). [ADR-002 proposed independent AEnt MCP service](architecture/ADR-002-mcp-service-boundary.md). No MCP deployment or real enterprise/model result is implied.

### P3 — Agent-native service

See [public service and synthetic trial authorization](docs/pilot/P3-agent-native-service.md). Public Web catalog and Streamable HTTP MCP expose five public methods plus eight independently declared, scoped synthetic trial tools. No internal model API. Deployment config is independent; authorized real enterprise data is not accepted online in this release.

## Private implementation workspace (release gated)

[Enterprise platform implementation and pilot runbook](docs/implementation/Enterprise-platform-v0.1.md).
The unified MCP endpoint at /mcp also declares seven enterprise OAuth tools for tenant memberships, project revisions, evidence metadata,
task submissions and independent review. OAuth onboarding is deliberately disabled until its
interactive flow and cross-tenant security are verified. No real customer data is enabled.
