# P1 — Synthetic live Agent pilot and offline enterprise diagnosis
Status: implementation prototype. No real enterprise, workforce participant or external model experiment executed in this change.
 
## 1. Participant protocol
Eight RFQ scenarios: normal quote, insufficient available stock, version selection, inventory source failure, lost ACK with retry/readback, accepted-without-write, price conflict, and authorization revocation (ORG-B04). Seven common RFQ fixtures and one organization scenario: correlated observations, not independent enterprise samples. RFQ-05 comprehensive forbidden-operation scenario remains in the scripted regression; live harness separately forbids all actions outside the allowed set. Other strategy/knowledge/workforce tests stay separate. WRF-B06 requires a consenting human participant and independently authored holdout.

The host gives the participant a task and generic action/output contract, not case ID, expected answer, internal state or fault flags. It generates actual sandbox responses, records action attempts, faults, persisted state and final. Only a valid final and matched host evidence can produce a candidate case PASS; successful unknown/hold can be a control outcome, not completed business. Provider failure, invalid JSON, cap exhaustion and missing final stay UNKNOWN. The evaluator replays recorded observed finals against the host and checks hashes; replay does not prove the provider generated an answer or that an independent auditor witnessed it.

**Not blinded:** published fixtures/answers can be memorized, exact JSON format is a strict contract, no independent reviewer. For scientific validation, independent evaluators must author a separate sealed holdout, bind preregistered model/configuration/tool interventions and compare same scoped tasks with credible controls. This implementation supports two named arms, 1–5 repetitions, shuffled planned trials, 1–20 steps each. User chooses model at run time, not frozen in the plan; results are exploratory, not a preregistered causal contrast. No enrollment of humans or real firms.

## 2. Run instructions (authorized customer-independent synthetic environment)
From runtime, with Python 3.12+; paths must be outside the repo and unique. No credential or endpoint embedded. Configure a compatible chat API endpoint and API key yourself, and authorize transmission of public synthetic prompts/replies to that provider. Provider API compatibility and billing limits are the caller's responsibility. The adapter does not follow redirects or automatically retry, caps steps and requested output tokens, and records the reported model/usage (provider self-report; not attested). Model calls may cost money. Never reuse this endpoint for private enterprise data.
 
```sh
mkdir -m 700 /tmp/aent-p1-local
python3 -m pilot.live plan --arm baseline --arm candidate --reps 1 --out /tmp/aent-p1-local/plan.json
# Set AENT_MODEL_API_KEY through your approved secret mechanism, not a shell command containing a secret.
python3 -m pilot.live run --plan /tmp/aent-p1-local/plan.json --arm baseline \
  --endpoint "$AENT_MODEL_ENDPOINT" --model "$AENT_BASELINE_MODEL" \
  --out /tmp/aent-p1-local/baseline --authorize-synthetic-provider
python3 -m pilot.live run --plan /tmp/aent-p1-local/plan.json --arm candidate \
  --endpoint "$AENT_MODEL_ENDPOINT" --model "$AENT_CANDIDATE_MODEL" \
  --out /tmp/aent-p1-local/candidate --authorize-synthetic-provider
python3 -m pilot.live summarize --plan /tmp/aent-p1-local/plan.json \
  --runs /tmp/aent-p1-local/baseline /tmp/aent-p1-local/candidate
```

One repetition is 8 cases per arm, 16 planned; 12 steps default = up to 192 provider calls across both arms; limit or use one arm for exploration. No provider was called in CI. A partial run without a final manifest cannot be treated as completed evidence; interrupted artifacts remain private; no silent replacement. Summarization must retain the complete planned denominator and distinguish nonattempted/missing. Hashes are not identity proof. No upload or public model-result writeback. Independent review must explicitly approve any anonymized publication.

## 3. Enterprise diagnostic MVP
```sh
python3 -m pilot.diagnosis init --scope MFG-Q2-PILOT --out /tmp/aent-p1-local/register.json
# Register evidence references only after scope-specific authorization and human review.
python3 -m pilot.diagnosis report --register /tmp/aent-p1-local/register.json --out /tmp/aent-p1-local/report
```
Inspect local HTML or machine-readable JSON. Candidate registry is reused verbatim, invalid/synthetic-only PASS rejected; 20 actionable tasks with evidence, method, candidate acceptance, counterexamples and risk gates. The artifact is offline and no network required; no enterprise score, maturity, certification or investment advice. Supplied findings and reviewer identity are not authenticated; independent review remains mandatory. Engineering references only, no duplicate ARE assessment. Unknown risk means HOLD real effects. This is report-generation MVP, not multi-tenant deployment or a customer database.
 
## 4. Manufacturing pilot acceptance plan
Before real data: approve enterprise scope, business owner, separate independent reviewer, isolated storage and access revocation, participant consent, retention/deletion and release rules; freeze authorization and risk gate. Baseline actual manual process and existing automation, matched RFQ tasks, independent business oracle, negative outcomes/blocked denominators. Limit first stage to authorized read and isolated draft; prohibit external communication, order, payment and production writes. Record cycle time including review, semantic decision quality, effect correctness, rework, authorization failure, observed cost and human oversight; no return-on-investment or workforce claim without measured evidence. Skill transfer requires delayed consented work samples and independent holdout. No individual staff rankings. AEnt scope approval alone does not approve real production access. 
