# Professional diagnosis reuse audit
Status: candidate implementation plan; no customer enrollment.

Baseline: 0f7888863e59bba49b15647c001358b1ba7ce7e4.
Shared service contract: https://github.com/tubban1/agent-ready/blob/d076f37c0b197d3e66d429b1f90c64b3ff34d024/methodology/PROFESSIONAL_SERVICES.md

| Existing component | Reuse | Gap |
|---|---|---|
| runtime/aent/assessment.py | template and validate evidence register | criterion-first; scope is a string, not an organization capability inventory |
| runtime/pilot/diagnosis.py | report and render | declared verdict counts and generic backlog, no verified organization-level decision |
| runtime/workbench/tasks.json and common-task-map.json | existing implementation task catalog and common requirement mapping | select tasks by scoped capability gaps, not blanket application |
| runtime/workbench/enterprise_tools.py | existing authenticated dispatch and project/evidence/review tools | no diagnosis or plan approval operation |
| ARE engineering references | independent technical assessment | never convert to enterprise score |

## Next increment
Add an organization-neutral intake contract in the umbrella: organization reference, owner, purpose, capability, task, resources, baseline, audience, risk, authorized scope and unknowns. Reuse the existing common profile and capability card; extend only missing service metadata. AEnt adapts this intake to its existing evidence register and task mapping. Do not duplicate report(), validate(), criteria or project storage. Report generation must preserve source scope, declared versus verified status, applicability and unresolved evidence. Missing information is UNKNOWN, not failure or pass. Separate diagnosis from approved implementation; no implied authorization.

## Acceptance
Synthetic mixed-resource intake, missing owner/scope, unknown evidence, conflicting revisions and unauthorized effects. Existing diagnosis regression must remain green. No real customer data, new endpoint or onboarding enablement in this increment.
