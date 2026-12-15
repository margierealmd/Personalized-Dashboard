# Public Healthcare AI & Software Systems Portfolio

**Documentation status:** Publicly shareable, synthetic case studies and Agent Skills. **Private products:** Not published, not certified, not implied ready for patient care.

These five case studies are differentiated by *what was actually observed* and *what remains unverified*. Click through for design decisions, known defects, evidence status and blank reuse frameworks.

| Project | Primary design competency | Verified boundary |
| --- | --- | --- |
| [OVERLORD](projects/overlord/CASE_STUDY.md) | Read-only audit orchestration, reviewer and approval control | Local checks only; two-provider live arbitration unproven |
| [geneXSME](projects/genexsme/CASE_STUDY.md) | Project discovery, task and document workflows | Selected tests passed, original reference links still require repair |
| [geneXSL](projects/genexsl/CASE_STUDY.md) | Scientific evidence preservation and export validation | Statistical/renderer completeness not established |
| [LivMD EHR / HEMR](projects/livmd-ehr/CASE_STUDY.md) | Clinical workflow and interoperability boundaries | Demonstration only; live FHIR/write-back not proven |
| [LivMD Healthcare Solutions](projects/livmd-healthcare-solutions/CASE_STUDY.md) | Modular desktop architecture and workspace isolation | Historic source snapshot, current build parity unknown |

**Live-style synthetic preview:** [OVERLORD demo](demos/overlord/index.html) (a standalone browser file; GitHub Pages hosting, if desired, requires separate configuration). All content is fictional, uses no user data and makes no network calls.

## Reusable Agent Skills

[Evidence reconciliation](agents/audit-reconciliation/SKILL.md) · [Scientific integrity](agents/scientific-evidence-quality-gate/SKILL.md) · [Clinical integration audit](agents/clinical-integration-truth-audit/SKILL.md) · [Full nine-skill index](README.md).

## Review and attribution

See [evidence matrix](docs/BATCH2_AUDIT.md), [publication gate](docs/PUBLICATION_REVIEW.md), [reconstructed skill provenance](docs/PROVENANCE.md), and [human–AI collaboration attribution](docs/HUMAN_AI_ATTRIBUTION.md).

**No operational source, patient material, private personal data, credentials, licensed research articles, exam materials or real application databases are published here.** Technical test results from historical reviews are never represented as a fresh, independent clinical or security audit.
