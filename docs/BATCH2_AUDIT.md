# Batch 2 — Evidence and Capability Audit

**Audit date:** 16 December 2026. The five projects are separate scopes. This is a bounded portfolio/publication assessment and a read-only source inspection, not a new integrated end-to-end test.

## Method
- Read local private product architecture, test reports, change ledgers and source location declarations.
- Confirm the presence of selected source files without copying their contents.
- Parse selected Python modules with Python AST and one local package JSON file as a **syntax-only** test.
- For HEMR HTML and local Solutions JavaScript, check a narrow set of source patterns. Pattern counts do not prove absence, security, connectivity or runtime health.
- Reconcile with previously dated test receipts without relabeling those tests as freshly run.
- Write only generic, synthetic public case studies. No app, data store, network service, installer, API key or clinic workflow was modified.

## Capability and evidence matrix
| Project | 2026-12-16 source-inspection result | Previously reported executed tests | Unresolved release blocker | Portfolio outcome |
| --- | --- | --- | --- | --- |
| OVERLORD | 6/6 selected Python files present and parse | 25 controller/MCP checks passed in earlier review; simulated two-reviewer verification | Live account/provider review incomplete; failed/blocked tasks | Governance case study, **no full autonomous claims** |
| geneXSME | 5/5 selected Python files present and parse | 13 service + 12 browser checks passed in earlier report | Three original reference paths broken, isolated repairs unmerged; rights check | Project workflow case study |
| geneXSL | 5/5 selected Python files present and parse | Earlier appraisal suite: 279 passed, 2 failed, 21 setup errors; chart routes returned 503 | Missing review-contract fixtures, plotting deps and unverified approved export | Scientific integrity case study |
| LivMD EHR/HEMR | 3/3 selected files present; content is HTML/JS, not checked with Python AST | Prior report: 16 JS syntax passes; 0 functional tests | No proven live SMART/FHIR, auth, durable write-back, clinical validity | Clinical boundary/architecture case study only |
| LivMD Solutions desktop shell | 5/5 selected **Aug 2026 snapshot** files present, package JSON parsed | Earlier source-level architecture only in this pass | Latest installed package parity, complete Codex request protocol and patient-service claims unproven | Modular architecture case study only |

**What the counts mean:** Sources were sampled, not exhaustively audited. The earlier report numbers came from different test suites and must **not** be added into an overall readiness percentage. The source check is not a security review. No new application test suite was run here.

## Material distinctions
- The branded Solutions desktop shell ≠ HEMR ≠ Online dashboard ≠ separate clinic record system. They have different trust boundaries and maturity.
- geneXSME references may include third-party content; no article text or branded reference materials copied.
- geneXSL clinical and statistical output still requires independent expert review.
- OVERLORD's simulated agent results do not prove live reviewers authenticate or agree.
- A working local interface does not establish protected patient persistence or NPC/privacy compliance.

## Attribution and evidence
These are author-reviewed concept summaries created from existing human direction, source and AI-assisted development evidence. They do not claim that one person independently typed every line of the original applications. Detailed evidence reports and hashes remain **private**. Public claims are limited to what the documents and bounded checks support.

## Next verification for each candidate
- OVERLORD: provider login, bounded live answer, peer review, approval and audit-log tests.
- geneXSME: original-reference repairs, combined regression, rights, signed-off release.
- geneXSL: reviewed_packet fixture, integrated renderer, chart deps, approved synthetic manuscript export.
- LivMD EHR: authenticated synthetic patient workflow, storage, audit, FHIR sandbox interoperability and clinical safety review.
- LivMD Solutions: reconcile current package/source, secure bridge and permissions, separate public site status.

**Publication decision:** case studies and templates can be considered for public review; original software, sensitive evidence and clinical deployments are on HOLD.
