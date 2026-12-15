---
name: cerebrum
description: Evidence-linked learning and misconception-analysis workflow. Use when organizing source documents, checking disputed answers, mapping knowledge gaps, or selecting a verified next learning action.
---

# Cerebrum — Evidence-linked knowledge workflow

## Scope
Turn authorized sources and learner performance into traceable learning decisions. This is educational workflow support, not an independently validated clinical decision-support system. It does not retrieve or redistribute licensed question-bank material.

## Inputs
- Learning objective, competency domain, learner response and self-reported confidence.
- Original source ID, publication/version date, source location and permissions.
- Question/statement identifier and any saved answer key (saved key is **not** ground truth).
- Prior verified errors, unresolved discrepancies and review history.

## Procedure
1. Register each source unchanged with a source ID, date, version and verification status. Do not invent missing material.
2. Store separately: **source assertion**, **learner response**, **saved key** and **assistant interpretation**. Distinguish verified from inferred.
3. Investigate contradictions using the most relevant authoritative original sources. Record disagreements rather than forcing consensus.
4. Mark outcomes as VERIFIED, NEEDS_SOURCE_CHECK, INSUFFICIENT_EVIDENCE or NOT_APPLICABLE. Never score a disputed item as wrong without adjudication.
5. Classify gaps as knowledge, interpretation, application, recall or possible source-key problem. Prioritize severity, recurrence and exam relevance.
6. Recommend one next action: read, retrieve, apply, teach back or investigate source; include the rationale and effort estimate.
7. Recheck after practice and retain versioned history; do not silently replace the original assertion.

## Output contract
Return a table with item_id, source_id, learner_answer, key_claim, evidence_status, gap_type, recommended_action and next_review_date. Provide a separate list of unresolved discrepancies.

## Safety and publication boundaries
- No patient information, proprietary source reproductions or exam-question copying.
- Medical claims require independently checked clinical guidance; unresolved cases go to a qualified human reviewer.
- Do not claim an LLM generated an authoritative key.
- A source review or static test does not equal clinical validation.
