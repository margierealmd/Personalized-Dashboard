---
name: application-documentation
description: Create source-verified application architecture, data-flow, validation, limitation and handover documents. Use when auditing an existing app, preparing developer handover or explaining what is truly implemented.
---

# Application documentation — Source-verified evidence

## Procedure
1. Locate the canonical source tree, entrypoint, runtime, configuration, startup path and release artifact. Confirm whether each is an active implementation or historical copy.
2. Read code and inspect dependencies; identify APIs, database persistence, local memory, IPC, offline files, identity and trust boundaries.
3. For critical interactions trace: user action -> code path -> state change -> render -> persistence/external call. If a step is unverified, label it so.
4. Diagram only verified nodes and connections. Use distinct labels: ACTIVE, DEMONSTRATION, IN_MEMORY, DISCONNECTED, FUTURE_UNVERIFIED.
5. Write an interface inventory with element, expected output, observed behavior, source reference, limitation and verification date.
6. Document decisions, threat boundaries, data ownership, dependencies, known failures, reproducible build steps and migration/rollback limits.
7. Verify syntax, focused tests, responsive layouts, generated files and executable behavior separately. Preserve test commands and logs.
8. Hand over a README, architecture diagram, data dictionary, test matrix, issue register, change history and explicit unresolved questions.

## Output contract
Evidence matrix: claim, source file/line or test ID, observed result, confidence, risk, owner, follow-up. Include a concise developer handover document.

## Guardrails
Do not publish live server identifiers, credentials, patient data, internal endpoints, customer details or original private screenshots. Do not label a disconnected API as working, an in-memory edit as saved, or a successful build as a tested deployment. Documentation does not modify sources unless separately authorized.
