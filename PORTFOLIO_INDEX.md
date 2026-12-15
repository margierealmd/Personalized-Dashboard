# Healthcare AI & Software Systems — Review Portfolio

**Status: DRAFT / publication review** · Evidence refreshed 16 December 2026.

These **case studies** illustrate workflow design, human oversight, verification and clinical-domain boundaries. They are newly authored summaries and reusable templates, **not a distribution of the underlying applications**. The original source trees, databases, licenses, logs and private evidence remain outside this package.

| Case study | What it demonstrates | Defensible status |
| --- | --- | --- |
| [OVERLORD](projects/overlord/CASE_STUDY.md) | Read-only audit orchestration, failure classification, approval/budget gates | Local controller verified by prior tests; live multi-agent review incomplete |
| [geneXSME](projects/genexsme/CASE_STUDY.md) | Structured project discovery, tasks, benchmark and document workflows | Local prototype; original reference links unresolved |
| [geneXSL](projects/genexsl/CASE_STUDY.md) | Scientific evidence provenance, missing-data semantics and human-reviewed export | Research prototype; chart dependencies and export verification unresolved |
| [LivMD EHR / HEMR](projects/livmd-ehr/CASE_STUDY.md) | Visualizing actual vs simulated clinical integration | Static/local demonstration; **not connected to clinical systems** |
| [LivMD Healthcare Solutions](projects/livmd-healthcare-solutions/CASE_STUDY.md) | Modular health-tech architecture and boundaries between projects | 2026 desktop-shell source snapshot; separate entity/production service not verified |

**Important product separation:** LivMD Solutions (desktop workspace), LivMD HEMR (clinical prototype), LivMD Online (static concept) and the separate clinic application are different software scopes. They are **not** one validated EHR, nor proof that a public healthcare service exists.

### Reusable skill templates

- [Audit reconciliation](agents/audit-reconciliation/SKILL.md) — source -> finding -> peer review -> deterministic check -> human decision.
- [Scientific evidence quality gate](agents/scientific-evidence-quality-gate/SKILL.md) — original extraction vs interpretation vs approval.
- [Clinical integration truth audit](agents/clinical-integration-truth-audit/SKILL.md) — prove real persistence, identity and write-back before claiming connectivity.

All skills use placeholders and synthetic examples. They **cannot autonomously access** any original applications or user data.

### Inspectable synthetic demonstration

Run `python -B -m unittest discover -s tests -v`, then `python -B examples/evidence_gate.py examples/synthetic_findings.json`. No external packages, account access, production data or network connections are needed.

### Evidence and release

Read [audit matrix](docs/BATCH2_AUDIT.md) and [publication gate](docs/PUBLICATION_REVIEW.md). Static tests establish only structure and deterministic demo behavior. They do **not** establish clinical correctness, security certification, regulatory compliance or production functionality.

**Recruiter takeaway:** domain requirements + implementation architecture + traceable evidence + explicit nonclaims. `[AUTHOR]`, `[ORGANIZATION]`, `[DEMO_URL]` and `[DATE]` are intentionally left for approved personal edits.
