# Enterprise platform v0.1 — release-gated private workspace

**Status: candidate implementation, no certification, customer onboarding HOLD.**

Canonical website: https://aent.world2.co. The sole MCP endpoint is /mcp for public research, synthetic trials and enterprise OAuth tools. OAuth protected-resource metadata: /.well-known/oauth-protected-resource/mcp. Tool dispatch separates opaque trial grants from signed enterprise tokens; tenant membership is checked independently. The legacy endpoint is removed without redirect.

## Implementation workflow
1. Obtain written pilot authorization from a named enterprise owner, independent reviewer,
   scope of criteria, evidence handling and expiration. Do not create real records before this.
2. Provision a tenant and enroll distinct identities in OWNER, IMPLEMENTER and REVIEWER roles.
   Enrollment is administrative, not self-service. An authenticated OAuth token alone confers no membership.
3. Owner creates a scoped project. Implementer reads the existing task library, attaches evidence
   identifiers (SHA-256 + criterion + classification; no raw artifacts) and submits tasks.
4. Reviewer independently accepts or requests changes, with a reference to a separate reviewed record.
   Task prerequisites must be accepted; reviewed tasks cannot be silently overwritten.
5. An administrator records documented authorization with permitted criterion IDs, accountable owner,
   independent reviewer and expiry. The runtime cannot change authorization or memberships.
6. Event records capture subject, operation and revision. No delete operation is exposed.
   Revisions protect concurrent updates. Authorization checks apply to new real evidence, task
   submission, review acceptance, and project readback. This is not WORM storage or proof of evidence authenticity.

## Deployment
Apply deploy/enterprise-schema.sql using the owner role. The migration explicitly revokes default table grants before assigning least-privilege access. The shared restricted deployment role
gets only the explicitly granted permissions. For production separation, use a dedicated runtime
role and separate customer environments rather than the shared research role. Verify tenant isolation
with a negative cross-tenant test before onboarding any customer.

Neon managed Better Auth is the issuer. Configure an application-owned login and consent page
using the supported SDK and signed authorization query. Configure the issuer and JWKS with
ENTERPRISE_OAUTH_ISSUER and ENTERPRISE_OAUTH_JWKS. Access token validation requires signature,
exact issuer, exact resource audience, subject, expiration and openid scope. Enterprise access tokens cannot act as synthetic trial grants. Discovery can advertise the resource, but enterprise operations and workspace onboarding are deliberately disabled unless ENTERPRISE_OAUTH_ENABLED=true. Do not enable until login, consent, PKCE, expiry, invalid
audience, revocation/membership removal, two-user review and cross-tenant denial have been tested.
OAuth access tokens may remain valid until expiry; membership and authorization checks enforce
application revocation immediately. Do not log bearer tokens or store them in browser localStorage.

## 14-day manufacturing pilot — authorization gates
D0: named sponsor, reviewer, signed scope and data agreement; capture actual baseline sample design.
D1–2: map RFQ, approval and document ownership; verify isolated read-only system interfaces.
D3–4: freeze candidate criteria, evidence mapping, acceptance thresholds and selection rules.
D5–7: use synthetic shadow RFQs; no production writes, quote sending or ordering.
D8–10: only if authorized, compare limited redacted historical RFQs with human baseline.
D11–12: independent review of mismatches, unknowns, escalation and withheld outputs.
D13: validate deletion/return plan and business metrics; D14: go/hold/no-go, owner approval.
No pilot starts until authorization. Product purchase cannot influence research assessment.
No names, customer records, quotations or personalized workforce assessments belong in public GitHub.

## Known limitations
No raw evidence store or verified end-to-end OAuth login in this increment. Browser login/consent and workspace pages use the pinned Neon SDK and OAuth PKCE; successful local bundling does not prove live authentication.
No production changes or external sends. Metadata hashes do not establish source truth.
The public benchmark and its frozen schemas remain unchanged while real agent comparisons run.
