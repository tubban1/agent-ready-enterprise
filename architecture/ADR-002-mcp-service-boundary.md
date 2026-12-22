# ADR-002 — Independent MCP service for AEnt

Status: proposed deployment architecture; no deployment authorized or performed. Complements ADR-001, does not change ARE.

## Decision
AEnt should run its own MCP endpoint and its own Web client against one shared AEnt business API; ARE remains independently deployable and scientifically governed. An example endpoint is `enterprise.<approved-domain>/mcp` (domain not provisioned). Neither a public research endpoint nor the existing loopback prototype is a tenant-ready commercial service. Do not embed enterprise client records in the ARE registry, and do not expose the loopback server to public traffic.

| Boundary | ARE | AEnt |
|---|---|---|
| Purpose | Technical engineering readiness, developer tools, benchmark | Enterprise diagnostic, implementation and monitoring |
| MCP runtime | Existing independent service | Separate service, OAuth audience/scopes, tenant claims and versioning |
| Data | Engineering evidence and profiles, existing access model | Tenant-scoped engagement, authorization, tasks, evidence metadata and artifacts in private enterprise storage |
| Model access | Existing ARE configuration | Independently budgeted credential, no shared cross-project secrets |
| Database | Existing ARE system unchanged | Separate AEnt database/project, tenant isolation and retention |
| Publication | ARE scientific reviewers/maintainers | Separate opt-in and independent reviewer; no automatic promotion into ARE |
| Release | Existing ARE lifecycle | Independent CI, versioned tool contracts, deployment and incident response |

AEnt -> ARE read-only versioned report adapter. Resolve report identity, profile, version, assessment scope, target revision, evidence digest, limitations and provenance. No automatic score translation, no automatic submission, no shared write token. Scope match, authorization failure, missing revision or stale report => UNKNOWN or BLOCKED, never PASS. No reverse runtime dependency.

## Candidate MCP surface (draft, not live)

| Tool | Effect |
|---|---|
| list_domains | public candidate domain registry |
| get_criterion | candidate method, evidence and applicability, version |
| list_implementation_tasks | scoped task catalog |
| create_engagement | create isolated draft, idempotent |
| get_engagement | scope-bound state, access check |
| record_authorization | record authorized decision reference, never manufacture consent |
| record_evidence | store evidence metadata and provenance; no arbitrary file path or external transfer |
| validate_evidence | structural validation, not truth or a readiness verdict |
| update_task | allowed task state transition, prerequisite and reviewer checks |
| import_are_report | read-only scoped technical report reference |
| generate_diagnosis | evidence-gap and risk report, never certification |
| record_independent_review | reviewer authority and conflict declaration checked independently |
| get_pilot_status | observed progress, blocked/unknown and outstanding gates |

Write tools explicitly declare effects, idempotency, preconditions, denied cases and readback identity. No generic execute, autonomous send/payment, production ERP write, or arbitrary URL fetch. A separate authenticated artifact service issues short-lived tenant-bound URLs only after permission checks; omit upload from first public tool surface. Tool access must be derived from verified server identity, never client-supplied tenant ID.

## Release gates
1. Public read-only documentation / synthetic diagnosis demo. No tenant data, no authentication workaround, no publication claim.
2. Private pilot environment: authentication, tenant-scoped authorization, retention/deletion, independent review, signed audit events, separate secrets, backup/restore, cross-tenant denial, revocation, and idempotent readback tests.
3. Independent MCP integration tests using actual clients (list, read, write, deny, verify); deployed sandbox only. Business Web UI consumes same API/service logic, not a parallel scoring engine.
4. Pilot data and paid services remain private; aggregate research release requires separate consent and review. Production activation needs separate approval, no enterprise certification in v0.1.

Commercial-specific adapters may later live in a third private repository if customer-specific IP requires it. For the first phase keep AEnt Web, API, MCP and private-pilot deployment configuration under one independent project; do not split five domains into repositories. Public methods repository currently has no separately selected reuse license.
