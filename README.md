# Healthcare Workflow & AI Governance Portfolio

**Physician-led workflow design · AI-assisted engineering · Evidence-first quality controls**

This public repository showcases **reusable, synthetic frameworks**, not copies of operational dashboards, patient records, private agents, or clinical applications. It demonstrates how domain requirements become traceable data contracts, bounded workflows, verification, and human approval.

## Explore in 90 seconds

1. **[Interactive OVERLORD audit demo](demos/overlord/index.html)** — inspect fictional findings, filter failures and see why simulated checks cannot confer release approval. Open the HTML file locally; a hosted version requires separate GitHub Pages setup.
2. **[OVERLORD case study](projects/overlord/CASE_STUDY.md)** — evidence reconciliation, explicit blocked states, local audit governance and human release boundaries.
3. **[geneXSL scientific integrity](projects/genexsl/CASE_STUDY.md)** — preserve reported evidence, zero vs missing values, statistical review and fail-closed export.
4. **[LivMD clinical integration design](projects/livmd-ehr/CASE_STUDY.md)** — distinguish a local prototype from true authenticated FHIR/persistence/write-back.

## Reusable Agent Skills

| Skill | Portfolio competency |
| --- | --- |
| [Cerebrum](agents/cerebrum/SKILL.md) | Evidence provenance, learning and discrepancy analysis |
| [Cerebellum](agents/cerebellum/SKILL.md) | Human-supervised opportunity and task orchestration |
| [Interview preparation](agents/interview-preparation/SKILL.md) | Truthful competency evidence and rehearsal |
| [Software project management](agents/software-project-management/SKILL.md) | Requirements, change gates, tests and acceptance |
| [Application documentation](agents/application-documentation/SKILL.md) | Source-verified architecture and developer handover |
| [Study preparation](agents/study-preparation/SKILL.md) | Verified retrieval practice and weak-topic triage |
| [Audit reconciliation](agents/audit-reconciliation/SKILL.md) | Finding evidence, disagreement and verification states |
| [Scientific evidence quality gate](agents/scientific-evidence-quality-gate/SKILL.md) | Data fidelity and reviewed output |
| [Clinical integration truth audit](agents/clinical-integration-truth-audit/SKILL.md) | Authenticity of identity, persistence and external connectivity |

These files contain Agent Skills-compatible `SKILL.md` frontmatter, instructions and placeholders. They **do not run or integrate with external accounts by themselves**.

## Engineering case studies

[OVERLORD](projects/overlord/CASE_STUDY.md) · [geneXSME](projects/genexsme/CASE_STUDY.md) · [geneXSL](projects/genexsl/CASE_STUDY.md) · [LivMD EHR / HEMR](projects/livmd-ehr/CASE_STUDY.md) · [LivMD Healthcare Solutions](projects/livmd-healthcare-solutions/CASE_STUDY.md)

Detailed background: [Evidence review](docs/BATCH2_AUDIT.md), [source/provenance boundaries](docs/PROVENANCE.md), [release gate](docs/RELEASE-GATE.md), and [human–AI attribution](docs/HUMAN_AI_ATTRIBUTION.md).

## Try the deterministic, synthetic checks

```bash
python -m unittest discover -s tests -v
python examples/evidence_gate.py examples/synthetic_findings.json
```

These tests cover only the included examples and static formatting. They are **not** app integration tests, clinical accuracy checks, or security certification.

## Professional identity and contributions

This collection highlights requirements design, clinical workflow interpretation, evidence governance and owner-directed acceptance. AI tools contributed to implementation and documentation. Historical test reports are distinguished from checks performed for this public package.

**No personal records, patient data, credentials, commercial question-bank content, proprietary research documents, original unreleased code or live service endpoints are included.**

[Related public portfolio and additional case studies](https://github.com/margierealmd/margierealmd) · [Blank personalized dashboard framework](DASHBOARD-TEMPLATE.md)

## License

This repository retains its existing Mozilla Public License 2.0. Third-party material and independently owned original application code are excluded.
