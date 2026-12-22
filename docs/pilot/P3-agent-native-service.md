# P3 — Agent-native public research service (working draft)

AEnt is independent of ARE. Target: https://aent.world2.co/mcp (Streamable HTTP JSON POST) and accompanying Web catalog. The Python route uses the existing candidate registry and deterministic synthetic host; no LLM API, no model inference, no production connector.

## Exposure boundary

Five public tools: list_domains, get_criterion, list_implementation_tasks, get_synthetic_diagnosis, list_benchmark_cases. Eight scoped synthetic tools: start_trial, catalog_read, price_read, inventory_read, draft_write, draft_read, submit_trial, get_trial_status. All tools declare independent operations. Catalog and report are shared with Web. The public service does not intake real evidence, employee data, client documents, or conduct real enterprise assessment. The existing authorized local workbench remains separate. Full enterprise engagement, OAuth and tenant security are future launch gates, not implemented here.

## Synthetic authorization

The owner enrolls a participant with an independently generated random URL-safe token of at least 32 characters. Store only its SHA-256 hex digest in `aent_trial_grants` with participant label (not private name), expiration, and revoked false. Deliver the token privately to the participant's MCP client; clients that support custom Authorization headers use `Bearer <token>`. No token is a model API key. Public catalog requires none. No public token mint. The runtime database role cannot change grant state or delete trials. A revoked/expired token blocks every read/write of a trial. Each grant can run each of the eight cases once. For 16 trials issue two independent grants, label the actual Agent and version in the private preregistration. Do not share tokens in public logs or GitHub. OAuth discovery/interactive login is not implemented; clients limited to OAuth may use public methods only.

Start a trial by case ID; use the returned trial_id and expected revision for every action (max 20). Reads of business state are recorded as actions. After any uncertain response, query get_trial_status before proceeding. Final submission invokes the deterministic host oracle, retains the trace, and refuses a second final. A passed synthetic trial is not an enterprise result; fixtures are public/not blind. A run from an ordinary HTTP script is integration testing, not model evaluation.

## Infrastructure

Vercel independent project; Cloudflare DNS-only CNAME for aent.world2.co; Neon independent EU-central project, production schema in deploy/schema.sql. Production DATABASE_URL is a sensitive Vercel variable bound to restricted database role. Never commit credentials. No shared upstream ARE write permissions or data. Storage contains synthetic trial traces only. 14-day customer pilot requires written scope, real-data safeguards and independent review; not activated by this release.

Local gate: bash ci.sh. Hosted gate: verify custom DNS, HTTPS, initialize, tools/list, all five public calls, invalid token denial, authorized synthetic action state/revision/final round trip, revoked token denial. Keep synthetic results separate from actual Agent experiments.
