# Public research / private enterprise data contract

Status: prototype repository admission policy. No production data platform has been deployed.

| Class | Examples | Storage and release |
|---|---|---|
| PUBLIC_METHOD | specification drafts, research protocols, schemas, public source references | public AEnt repository |
| PUBLIC_SYNTHETIC | manufactured fixtures, deterministic regression traces, public canned oracle | public repo after review; label synthetic |
| PRIVATE_ENTERPRISE | client records, identifiable logs, workforce evidence, financial and operational data, commercial terms | customer-authorized isolated storage outside Git, with scoped identities and retention/deletion rules |
| SECRET | credentials, tokens, signing keys | approved secret store only; never repo, examples, issue, CI output or published report |
| RELEASE_CANDIDATE | derived, non-identifying aggregate from authorized enterprise study | private until explicit release consent, independent privacy and scientific review |

Do not upload actual enterprise records here, even to a temporary branch. Git history, fork and CI artifact retention may outlive deletion. Keep private run artifacts in a distinct environment/storage, tenant-scoped credentials and access/audit controls; use pseudonymous evidence references/hashes only when authorized, and consider that hashes and rare combinations can still be identifying. Keep actual source evidence private. No customer run on public CI. No public use of personal names, employee data, ERP records, invoices, raw telemetry or secret identifiers unless separately authorized and reviewed.

Pilot onboarding must establish purpose, data inventory and owner, scope, access expiry/revocation, permissions, retention/delete plan, security stop rule, participant consent, provenance, incident escalation and an explicit opt-in publication decision. Do not infer permission from having credentials, contract, or access. No employee career scoring or disciplinary decisions from experimental findings.

## Technical admission checks
The public guard rejects tracked forbidden data paths/extensions, symlinks, specific credential signatures and reference run metadata not labelled synthetic/zero real trials. It is deliberately narrow and cannot detect all PII, credentials, commercially sensitive text, or masked/proprietary content. A pass is not privacy authorization or an actual DLP audit. Review content before publishing; use separate private access controls rather than relying on .gitignore.
