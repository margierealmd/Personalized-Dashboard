# Reusable AI Workflow Skills — Portfolio Review Candidate

A portfolio-safe collection of six reusable, human-supervised Agent Skills derived from separate clinical-learning, job-support, interview, software-management, documentation and study workflows.

**Release status:** REVIEW CANDIDATE. These are redacted workflow templates, NOT copies of private applications, fully deployed autonomous agents, or evidence of model/clinical validation. All underlying personal records and operational integrations remain outside this package.

## Skills
| Skill | Professional capability | Evidence classification |
| --- | --- | --- |
| [Cerebrum](agents/cerebrum/SKILL.md) | Source-linked learning, discrepancy analysis, competency gaps | Reconstructed from original written specification and working study context |
| [Cerebellum](agents/cerebellum/SKILL.md) | Job/task orchestration, approvals, scheduling and follow-through | Reconstructed template; dedicated original job-assistant prompt not recovered |
| [Interview preparation](agents/interview-preparation/SKILL.md) | Evidence-grounded role fit, rehearsals and competency gaps | Reconstructed from local interview-preparation generator |
| [Software project management](agents/software-project-management/SKILL.md) | Requirements, change gates, acceptance, release evidence | Reconstructed from PM prototype and change-control rules |
| [Application documentation](agents/application-documentation/SKILL.md) | Source-verified architecture, QA reports, handover | Reconstructed from documentation protocol and diagram framework |
| [Study preparation](agents/study-preparation/SKILL.md) | Retrieval practice, weak-topic prioritization, progress checks | Reconstructed from study workflows and handover notes |

## How to use
Each agents/<name>/SKILL.md is a self-contained instruction module with the name/description YAML frontmatter used by Agent Skills-compatible tools. Supply your own authorized, current sources. These files do not execute apps, log into accounts, make bookings or send messages on their own.

See docs/PROVENANCE.md for what was inspected and what is still uncertain. See docs/RELEASE-GATE.md for confidentiality and validation requirements. examples/scenarios.json contains synthetic evaluation scenarios; tests/check_package.py checks structure and obvious publishing hazards but does NOT test model behavior.

## Professional positioning
Physician-led design of structured workflows, evidence provenance, human decision boundaries, and software-delivery governance. Claims of production readiness, external adoption and patient safety require separate verification.

## License
See the repository's existing LICENSE (Mozilla Public License 2.0). No third-party clinical content, paid question-bank data or proprietary code is included. No rights to third-party material are granted.
