# geneXSL — Scientific Evidence and Documentation Integrity

**Status:** private research workflow prototype; no claim of independently validated statistical conclusions.

## Problem
Evidence processing can accidentally overwrite a source fact, turn a true zero into a missing value, produce an unreviewed manuscript, or label an export successful when its render actually failed.

## Architecture principle
```text
Source document + identity/version
           ↓
Immutable extracted evidence
           ↓
Structured canonical packet (typed values and missingness)
           ↓
Critical appraisal / statistical interpretation
           ↓
Explicit human scientific review
           ↓
Document renderer / artifact verification
```
Each boundary has a separate status; an artifact must not be marked complete merely because a file path was allocated.

## Evidence and risk register
| Observation | Source grade | Correct claim |
| --- | --- | --- |
| Five selected Python modules/tests present and parse on 2026-12-16 | New static check | Selected syntax valid, nothing more |
| Earlier reported suite: 279 pass, 2 fail and 21 setup errors | Prior targeted testing, not rerun | Scientific/manuscript pipeline **not fully passing** |
| Missing `reviewed_packet` in test calls caused errors | Prior test findings | Review-contract fixtures and integration need repair |
| Two chart routes returned HTTP 503; plotting dependencies unavailable | Prior runtime test | Chart service **not working** in tested environment |
| An isolated patch preserved typed `0`, `0.0` and `False` instead of converting them to not-extracted | Prior isolated test evidence | Demonstrated a defensible missingness rule; no installed integration claimed |
| Word/PDF/PPTX output flows had known incomplete renderer checks | Earlier development review | Final reviewed export not verified |

## Generalizable engineering skill
**Scientific integrity is a data contract**, not an attractive report. Preserve direct excerpts and source locators; record exclusions, subgroup definitions, endpoint units, adjustments, confidence intervals, missingness, conflicts, manuscript changes and reviewer decisions.

## Reusable evidence-packet template
```json
{
  "study_id": "[PUBLIC_IDENTIFIER_OR_SYNTHETIC_ID]",
  "source": {"title": "[TITLE]", "version": "[VERSION]", "locator": "[PAGE_OR_TABLE]"},
  "extracted": {"field": "[FIELD_NAME]", "value": null, "unit": "[UNIT_OR_NULL]", "missing_reason": "[NOT_REPORTED_OR_NOT_REVIEWED]"},
  "interpretation": {"claim": "[DRAFT_CLAIM]", "basis": "[EVIDENCE_LINK]", "certainty": "[LOW_MODERATE_HIGH]"},
  "review": {"status": "PENDING_HUMAN_REVIEW", "reviewer": "[AUTHORIZED_ROLE]"},
  "export": {"status": "NOT_VERIFIED", "artifact_sha256": null}
}
```
A genuine numeric zero is not the same as `null`; `false` is not absent. An LLM interpretation is never substituted for extracted source data.

**Publication gate:** rights and license review, external evidence validation, explicit scientific approval, reproducible statistical fixtures, renderer dependency packaging and byte-verified final exports.
