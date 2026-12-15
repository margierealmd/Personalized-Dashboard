---
name: clinical-integration-truth-audit
description: Audit claims of clinical application connectivity, patient-data persistence, authentication and write-back using source and test evidence. Use when differentiating a demonstration EHR interface from a clinically deployable system.
---

# Clinical integration truth audit — generic LivMD HEMR-style workflow

## Objective
Demonstrate clinical software governance by verifying the execution path behind each feature label. This skill does not prescribe, diagnose, access live records or connect to a hospital.

## Inputs
`[PRODUCT_ID]`, `[CANONICAL_ENTRY]`, `[APP_VERSION]`, `[DEMO_SOURCE]`, `[ACTOR_ROLES]`, `[SERVICE_CONTRACT]`, `[TEST_RECEIPTS]`.

## Procedure
1. Locate the configured entrypoint and currently packaged runtime; do not assume a similarly named file is active.
2. For each interface action trace `user -> handler -> validation -> state -> storage -> external call -> observable result`.
3. Classify each node or arrow using: ACTIVE_LOCAL, DEMONSTRATION, IN_MEMORY, DISCONNECTED, FUTURE_UNVERIFIED.
4. Verify server-side authentication and authorization with synthetic allowed/denied requests. Client-side labels do not count.
5. Verify persistence by isolated save/restart/reload/revoke tests; `localStorage` alone is not an auditable EHR.
6. Verify SMART/FHIR/OAuth only with permitted test-environment endpoints, scoped token checks and network receipts; never infer integration from mock JSON, `fetch` references or screen text.
7. Verify clinical write-back with a controlled test record, identity, purpose, version, result and immutable audit event. Never write to real patient data without separately authorized clinical governance.
8. Fail closed on absent evidence. Produce a clear 'disconnected' diagram and blockers for privacy, clinical safety and disaster recovery.

## Output
```text
FEATURE: [SYNTHETIC_ORDER_ACTION]
EXECUTION: [LOCAL_DEMO_ONLY]
DATA_STORE: [IN_MEMORY]
AUTHORIZATION: [NOT_VERIFIED]
EXTERNAL_INTEGRATION: [DISCONNECTED]
PROOF_REQUIRED: [SYNTHETIC_SAVE_RELOAD_AND_AUDIT_RECEIPT]
DEPLOYMENT: HOLD
```

## Publication and clinical safety
No patient names, IDs, screenshots, real medication records, source code containing identifiers, private tokens, or unreviewed treatment algorithms. A passing UI screenshot never establishes clinical validity, legal compliance or actual physical printing.
