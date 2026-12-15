# LivMD EHR / HEMR — Clinical Integration Truth and Safety Boundaries

**Status:** development-stage clinical interface using demonstration data. **Not a live EHR integration, patient-ready system, or validated medical device.**

## The problem
A clinical dashboard may depict a patient chart, laboratory results, FHIR connections, agents and write-back while storing only JavaScript state. The professional skill is to distinguish **represented workflows** from **executing connections**, then design governance before patient use.

## Evidence architecture
```text
Local desktop host → local HTML/JS clinical prototype
                             ↕
                   Embedded demonstration state
                             ↓
                   Rendered workflow interactions

[DISCONNECTED: SMART/FHIR • hospital EHR • production database • approved write-back]
```
The disconnected boundary is intentional in the public example; no solid 'live' connection is asserted.

## Findings
| Claim | Evidence | Status |
| --- | --- | --- |
| Local HEMR HTML and selected modular source files exist | New 2026-12-16 read-only inspection, 3/3 present | Presence only; no HTML/JS functional tests this pass |
| Static prototype contains simulation markers | Selected source pattern inspection | Simulation is observable in code |
| Earlier full-stack inspection found in-memory clinical demonstrations without verified SMART/FHIR authorization or server-side write-back | Private source-verified architecture report | **DISCONNECTED** |
| Prior scan reported 16 syntax checks passing but zero functional tests | Private Dec 2026 evidence review | No performance/clinical evidence for user workflows |
| Authentication, durable records, patient audit and real integration not demonstrated | Prior architecture/reconciliation | **Release hold** |

## Clinical governance
Before any actual patient data: scoped identity and authorization, role separation, informed consent, immutable audit evidence, protected storage, clinical rules validation, provenance, approved medication safety content, backup/restore, failure and incident response, organizational privacy review and monitored deployment. These are requirements, **not current implemented claims**.

## Reusable template
- Care workflow (not a patient record): `[GENERIC_WORKFLOW_NAME]`
- Source label: `[DEMONSTRATION | ORIGINAL | PRODUCTION]`
- Each action: `[UI_ACTION] -> [HANDLER] -> [STATE_CHANGE] -> [RENDER] -> [PERSISTENCE_EVIDENCE]`
- Data access: `[ACTOR_ROLE]` / `[PURPOSE]` / `[EXPLICIT_AUTHORIZATION]`
- Integration boundary: `[CONNECTED_ONLY_WITH_TEST_RECEIPT]`
- Clinical review: `[APPROVED_OR_PENDING]`
- Human sign-off: `[RESPONSIBLE_CLINICIAN]`
- Deployment decision: `[NOT_APPROVED_UNTIL_EVIDENCE]`

This case study refers to the HEMR prototype only. The separate clinic software, separate public information site and separately proposed online consultation interface must not be conflated with a working HEMR integration.
