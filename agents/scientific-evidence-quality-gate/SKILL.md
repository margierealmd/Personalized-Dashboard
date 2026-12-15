---
name: scientific-evidence-quality-gate
description: Validate evidence packets before scientific appraisal and manuscript export. Use to preserve missing versus zero values, citation provenance, independently reviewed interpretations and fail-closed document outputs.
---

# Scientific evidence quality gate — generic geneXSL-style workflow

## Scope
Protect evidence integrity when transforming an authorized scientific source into a structured report. No proprietary study files, unpublished data or automated clinical judgments are included.

## Required inputs
`[SOURCE_ID]`, `[PUBLICATION_VERSION]`, `[PAGE_OR_TABLE_LOCATOR]`, `[EXTRACTED_DATA]`, `[ANALYST_INTERPRETATION]`, `[REVIEWER_DECISION]`, `[OUTPUT_ARTIFACT]`.

## Procedure
1. Preserve original evidence verbatim in a read-only record, with source date, table/figure and extraction method.
2. Parse fields with explicit type, unit, population, endpoint, follow-up and missingness reason.
3. Retain **0**, **0.0** and **false** as present values. Use `null` only with a documented missing/review reason.
4. Keep the author's original result separate from the analyst's conclusion and the agent's explanation.
5. Independently inspect appropriate effect measures, denominators, adjustment, multiplicity, adverse events and contradictory results; label uncertainty.
6. Do not promote a scientific draft to approved until an authorized reviewer explicitly accepts the exact content version.
7. Render a file only with available dependencies. Verify generated output existence, size/content, format and receipt. An empty file or missing renderer is FAILURE, not success.
8. Record residual gaps and clinical/regulatory boundaries. No study-derived treatment recommendation is issued without independent clinical review.

## Output table
source_id | endpoint | extracted_value | type | unit | locator | missing_reason | interpretation | reviewer_status | export_status

## Example (synthetic, not a trial result)
```json
{"endpoint":"[OUTCOME]","value":0,"value_type":"integer","source_locator":"[TABLE]","missing_reason":null,"reviewer_status":"PENDING","export_status":"NOT_VERIFIED"}
```

## Hard stops
Never invent statistics, conflate missing with negative, alter source numbers to agree with a conclusion, or claim a document was delivered when a renderer failed. Do not copy third-party reports or source documents into a public showcase.
