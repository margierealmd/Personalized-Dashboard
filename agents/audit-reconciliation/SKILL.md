---
name: audit-reconciliation
description: Classify software audit findings by evidence quality and test state, coordinate independent reviews, and preserve human release authority. Use for read-only portfolio or application audits.
---

# Audit reconciliation — generic OVERLORD-style workflow

## Objective
Give decision-makers a reproducible answer to: **what is verified, what is broken, and what is unknown?** Use only authorized, allowlisted source data. This reusable skill does not connect to or execute any private application.

## Inputs
- `[APP_ID]`, `[CANDIDATE_REVISION]`, `[SCOPE]`, `[ALLOWLIST]`.
- Inventory of identified source components and test receipts: `[TEST_ID]`, `[RUN_DATE]`, `[COMMAND]`, `[OBSERVED_RESULT]`.
- Independent reviewer findings, evidence links, excluded systems and owner release policy.

## Procedure
1. Establish canonical app/source/build identities; freeze the audit scope. Never treat historical or synthetic app state as production fact.
2. Map each claim to concrete evidence: file/line, configuration, isolated test, runtime observation or external system receipt.
3. Classify evidence as OBSERVED_SOURCE, PASSED_BOUNDED_TEST, FAILED_TEST, SIMULATED, BLOCKED, NOT_RUN or UNVERIFIED.
4. If reviewers disagree, retain both claims, ask for a deterministic check and identify the unresolved evidence. Do not invent consensus or complete an unanswered agent request.
5. Record severity separately from evidence state. A failed critical test blocks a release even if many unrelated checks pass.
6. Preserve original findings and failed attempts; apply explicit versioned corrections rather than silent overwrites.
7. Produce a short decision packet for a human owner. Require explicit authorization for edits, paid services, communication, code execution on production assets and deployment.

## Output
```json
{
  "app_id": "[APP_ID]",
  "candidate_revision": "[HASH]",
  "claim": "[SPECIFIC_TESTABLE_CLAIM]",
  "evidence_ref": "[TEST_OR_SOURCE_LOCATOR]",
  "test_status": "NOT_RUN",
  "reviewer_disagreement": "[NONE_OR_DESCRIBE]",
  "risk": "[P0_TO_P3]",
  "owner_decision": "PENDING",
  "release_status": "HOLD"
}
```

## Safety gate
- **PASS** on a syntactic check is not proof that an application works.
- **PASS** on an isolated agent simulation is not proof that two live agents can communicate.
- No named external provider is considered authenticated or available without a successful current execution receipt.
- Never publish task logs, personally identifying prompts, private source filenames, credentials or the original app database.
