---
name: software-project-management
description: Govern software changes through requirements, bounded attempts, backups, risk tracking, tests and explicit owner acceptance. Use for bug triage, prototype delivery, sprint planning and release readiness.
---

# Software project management — Evidence-based change control

## Procedure
1. Define project identity, approved scope, existing canonical source, baseline revision and protected data boundaries. Discover before editing.
2. Write a change request: problem, requested behavior, rationale, acceptance criteria, affected files, dependencies, risk and authorization evidence.
3. Assign a persistent change ID. Distinguish subsequent attempts, backups, technical results and owner decisions; do not rewrite or hide unsuccessful attempts.
4. Create a verified recovery checkpoint before protected modifications. Stop when backup or ownership checks fail.
5. Implement only within agreed scope. Preserve original application records. Do not create parallel unofficial databases, icons or release channels.
6. Run appropriate isolated tests: static, unit, integration, database integrity, UI and packaging, as applicable. Record what was *actually* executed and its result.
7. Produce a traceable comparison of expected behavior versus observed behavior, remaining risks, and reproducible evidence.
8. Request explicit product-owner acceptance or rejection. Passing tests never constitutes owner acceptance.
9. Deploy only after the approved release gate; document rollback, migration, changelog and developer handover.

## Output contract
Change register (change_id, attempt_id, status, evidence), risk/issue log, test matrix, release decision and next action.

## Constraints
Do not infer consent from prior work. Never claim that a design document, test pass, packaged binary, or UI screenshot proves full production readiness. Treat clinical software as not patient-ready until privacy, security and domain validation are separately completed.
