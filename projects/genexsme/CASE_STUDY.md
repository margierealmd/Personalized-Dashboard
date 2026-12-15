# geneXSME — Structured Project and SME Workflow

**Status:** local development prototype; not certified enterprise project-management software.

## Problem
Operational experts need a repeatable way to turn an ambiguous project into scoped requirements, measurable tasks, edited documents, process comparisons and reviewable decisions without losing the original context.

## Observed design
A local Python/FastAPI service, SQLite persistence and HTML/JavaScript/SVG interface support guided project creation, tasks/dependencies and dates, Gantt visualization, editable Word drafts, benchmarking, workflow comparison and a source-reference learning area. One locally documented implementation uses synthetic demonstration projects.

## Verifiable evidence
| Finding | Provenance | Disposition |
| --- | --- | --- |
| Five selected source/test Python files present and parse | Local static read-only pass, 2026-12-16 | Syntax only; no application launched |
| Project service 13/13 checks; browser walkthrough 12/12 checks | Dated internal functional report, 2026-12-13 | Core workflow technically demonstrated on the tested revision |
| Three original reference links returned HTTP 404 | Same internal report | **Unresolved in original** |
| Hash-matched path correction returned HTTP 200 on a copy | Isolated repair evidence | Not proof that the active app has been repaired |
| Multiple proposed patches exist in isolation | Internal change ledger | Combined regression, owner approval and release not established |

## Boundaries
The original prototype documentation described a single-user/local application and some documentation diverged from later authorization work. Therefore, do **not** claim stable enterprise authentication, source rights to reference libraries, automatic critical path, true BPMN 2.0 or external deployment.

## Demonstrable transferable skills
Requirements elicitation, CRUD/persistence workflow, traceable change IDs, task/dependency validation, deterministic benchmarking, draft document generation and truthful release status.

## Reusable template
- Project/owner: `[PROJECT_NAME]`, `[OWNER_ROLE]`
- Discovery objective: `[BUSINESS_PROBLEM]`
- Input fields and validation: `[FIELDS_WITH_RULES]`
- Data ownership / store: `[SCHEMA_REFERENCE_NO_LIVE_DATA]`
- Workflow states: `[DRAFT] -> [REVIEW] -> [APPROVED]`
- Evidence for every button: `[ACTION] -> [HANDLER] -> [STATE] -> [PERSISTENCE_PROOF]`
- Test command / environment: `[ISOLATED_TEST]`
- Outstanding defects: `[DEFECT_REGISTER]`
- Final acceptance: `[PRODUCT_OWNER_DECISION]`

**Before publication of original code:** resolve reference-library and third-party content rights; use synthetic data; confirm existing license and full Git history; rerun all affected test suites on the same revision.
