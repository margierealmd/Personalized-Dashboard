# Release controls and scope

**Current public scope:** Newly authored case studies, generic Agent Skills, a standalone synthetic dashboard demonstration and test fixtures. **Not released:** The underlying private applications, source databases, actual agents, integration credentials or clinical information.

## Before adding original software or operational datasets

1. Establish authorship, ownership and third-party license rights.
2. Review every file and the full Git history for credentials, private identifiers, clinical/educational records and proprietary content.
3. Run static/synthetic tests and retain exact version, command and output; add behavior and integration tests separately.
4. Resolve known defects and security/privacy risks with reviewers; never conflate a passing test with a production release.
5. Obtain explicit human approval for any original-code, clinical, live system, public service or commercial deployment.

## Claims that remain prohibited

- “Fully autonomous multi-agent controller,” without live provider review evidence.
- “Validated medical decision support,” without verified clinical validation.
- “Connected EHR/FHIR,” based only on UI labels or simulated records.
- “Approved or production-ready,” when only local or synthetic tests passed.
- “All bugs repaired,” when isolated patches were not integrated.

## Published documentation status

The sanitized documents and synthetic demonstrations may be publicly reviewed. All underlying software remains private and under its own governance. Existing case-study limitations and test failures remain visible; publication of prose does not signify technical or clinical acceptance.
