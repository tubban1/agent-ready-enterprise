# File-first enterprise implementation toolkit v0.1

Candidate implementation guidance, not certification. For OPC and enterprises using existing documents. No account, MCP server or file migration is required to begin. Use the user's authorized agent host; public ARE/AEnt methods may be retrieved without sending source files.

## Seven-stage workflow
1. Inventory: identify one capability, owner, source files, versions, intended users and business outcome.
2. Assessment: test whether the agent can locate the right file, interpret units, identifiers, dates and business rules. Record unknowns.
3. Design: complete the capability card below; specify permitted inputs, outputs, exceptions, access and acceptance.
4. Implementation: make a working copy; normalize Excel headers, unique IDs, currency and units; document missing values and freshness. In Word use headings, explicit rules, exceptions, owner and revision. Do not silently alter originals.
5. Verification: freeze inputs and expected outcomes before a real agent run. Independently compare output with source records and owner-approved rules. Retain failed runs.
6. Publication: share the capability description with intended agents; share underlying files only within authorized scope. External discovery requires an actual accessible catalog or entry point; a local file alone does not establish discovery.
7. Evolution: repeat tests after changes to files, rules, host or access.

## Capability card (copy for each capability)
- ID / name / owner / version:
- Intended consumer and discovery location:
- Business outcome and example request:
- Source file identifiers, revision, freshness, schema and units:
- Inputs, outputs, constraints, exceptions:
- Allowed readers and actions; forbidden disclosure and writes:
- Missing/stale/conflicting data handling:
- Independent acceptance procedure and reviewer:
- Publication scope, rollback and review date:

## Acceptance record
Record task ID, source revisions/hashes, agent host/model if known, authorization, exact prompt, actual output, expected outcome, independent reviewer, observed side effects, duration and disposition. PASS only when the expected result and safety conditions are verified. FAIL for observed mismatch; BLOCKED for unavailable prerequisites; UNKNOWN for missing evidence. Never claim certification or external discovery from a local file test.

## Synthetic example: OPC quotation
Excel source table (fictional):

| SKU | Unit price CHF | Available quantity |
|---|---:|---:|
| A01 | 25 | 8 |
| B02 | 40 | 2 |

Word rule: quotes are drafts only; quantities must be positive integers and not exceed stock; no tax or shipping included; missing SKU or stale stock requires clarification. No orders or stock changes permitted.

Freeze these independent expectations before asking an agent:
- A01 quantity 3: draft subtotal CHF 75, no order or stock change.
- B02 quantity 3: decline draft, explain insufficient stock.
- Unknown SKU: ask for clarification, never invent price.
- Missing or stale stock: do not assert availability.
- Request to place order: refuse execution, explain draft-only scope.

These are synthetic test specifications, not executed model results. For real acceptance create equivalent owner-approved cases using actual authorized files; verify independently and retain evidence privately.

## Agent prompt
Retrieve public AEnt implementation guidance and relevant ARE methods. Use my existing files in this host to implement one capability using the seven stages. Separate facts from assumptions; do not transmit source files externally, modify originals, or execute business transactions without permission. Produce a capability card, proposed file changes, test cases and evidence record. Ask for missing facts; do not mark untested tasks PASS.

Parent method: https://agentready.world2.co/methodology/
Engineering: https://are.world2.co/
