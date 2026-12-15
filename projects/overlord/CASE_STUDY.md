# OVERLORD — Evidence-Bounded Engineering Audit

**Case-study status:** private local prototype; portfolio documentation only. Do not distribute original source, installer, ledger or settings.

## Problem and engineering decision
Multiple prototype applications can appear healthy even when tests are blocked, API agents cannot respond, or a UI badge describes only simulated behavior. A control plane should expose **what was actually checked** rather than equating a green dashboard with verified deployment.

## Architecture (conceptual)
```text
Registered source projects (read-only)
            ↓
Bounded inventory + deterministic checks
            ↓
Local evidence/task ledger and issue states
          ↙   ↘
Optional reviewers → comparison/reconciliation
            ↓
Deterministic verification → owner acceptance → separate release gate
```
A failed, blocked, missing or conflicting result is never silently converted to PASS.

## Evidence and limitations
| Observation | Evidence grade | What can be said |
| --- | --- | --- |
| Selected local Python modules for controller, budget and audit found; 6/6 parsed on 2026-12-16 | New read-only source inspection | Selected files are present and syntactically parse; **not a runtime test** |
| Earlier functional review reported 25 passing controller/MCP checks | Previously recorded test evidence, not rerun | Local controls had targeted test coverage |
| Earlier report said manifest entries checked, database intact and paid API disabled | Previously recorded release workflow | A particular earlier build was verified; not an independent security certificate |
| Prior live queue included blocked Claude login and incomplete Codex replies | Previously recorded failure states | **A fully functioning live two-agent review is NOT demonstrated** |
| Simulated reciprocal review worked on a disposable copy | Simulated test only | Demonstrates decision-model wiring, not live provider interoperability |

### Design choices worth showcasing
- **Read-only by default:** audit never alters applications merely to inspect them.
- **Evidence states:** `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `NEEDS_MORE_EVIDENCE`.
- **Budget gating:** paid calls require explicit activation; subscription access does not imply API permission.
- **Owner boundary:** a test pass does not equal permission to modify, merge or deploy.
- **Audit trail:** distinguish last known observation from current conditions; preserve failed attempts.

## Reusable portfolio demonstration
Use the synthetic evidence-classification script in `../../examples/evidence_gate.py`. Show how a tested local controller remains `OWNER_REVIEW_PENDING` rather than becoming a verified public release.

## Adapt this framework
- Product: `[PROJECT_NAME]`
- Assets under review: `[ALLOWLISTED_SOURCE_ROOTS]`
- Permitted read operations: `[READ_ONLY_ACTIONS]`
- Reviewer agents actually connected: `[VERIFIED_AGENTS]`
- Test artifact and exact date: `[TEST_RUN_ID_AND_DATE]`
- Owner decision: `[PENDING_OR_APPROVED_DECISION]`
- External APIs / cost constraints: `[APPROVED_BUDGET_POLICY]`

**Release gate:** independently revalidate agent authentication, evidence retrieval, approval controls, local access boundaries, failure recovery and source/package identity. No broad autonomous authority is claimed.
