# LivMD Healthcare Solutions — Modular Digital-Health Systems Concept

**Scope clarification:** This entry describes the **LivMD Solutions desktop hub and architectural grouping** observed in an August 2026 source snapshot. The phrase “LivMD Healthcare Solutions” is treated as proposed portfolio branding, **not independent proof of a registered healthcare company, publicly available service, or deployed EHR**.

## Problem
Projects combining clinical reference tools, local productivity, external services and future healthcare applications need visible system boundaries so a single desktop shell is not mistaken for a fully connected health platform.

## Architecture under review
```text
LivMD Solutions desktop hub (Electron)
    ├─ local project registry and UI state
    ├─ IPC/preload bridge for desktop operations
    ├─ optional Codex integration (limited protocol)
    └─ opens separate project roots (NOT implied integrations):
           ├─ LivMD HEMR — clinical demo
           ├─ LivMD Online — static workflow concept
           └─ other authorized project workspaces
Shared local MCP tooling is a separate component, not hospital connectivity.
```

## What the source actually supports
| Observation | Evidence grade | Limit |
| --- | --- | --- |
| 2026 source snapshot includes Electron main/renderer, preload, Codex bridge and package metadata | Source inventory | **Snapshot may not match today's installed version** |
| Five selected snapshot files were present and package JSON parsed (2026-12-16) | New read-only structural check | No current executable or UI test |
| Desktop shell contains local IPC, project-launch and local-state code | Earlier source-level architecture analysis | Does not establish a connected clinical backend |
| Earlier analysis found incomplete handling for server-initiated Codex requests | Source-verified architecture report | Do not claim complete agent approvals/plugins/MCP interoperability |
| Website/online scaffold lacked verified server, patient/session persistence and a functional consultation service | Prior audit and reconciliation | No public healthcare deployment claim |

The source snapshot declares the desktop shell private/unlicensed. **Do not copy or redistribute original code or assets** without a new affirmative rights review.

## Showcase skills, not medical-service claims
Cross-module boundary mapping, Electron desktop architecture, permission isolation, local data handling, dependency manifests, approval requests, differences between simulation and integration, documentation of incomplete work.

## Reusable template
- Portfolio brand: `[BRAND_OR_PROJECT]`
- Components: `[APP_A]`, `[APP_B]`, `[SHARED_SERVICE]`
- Data flow and classification: `[LOCAL] / [SIMULATED] / [EXTERNAL_VERIFIED]`
- Credential boundary: `[OWNER_MANAGED_SECURITY]`
- Authority for external calls: `[EXPLICIT_APPROVAL_STEP]`
- Current release identity: `[BUILD_SHA_AND_DATE]`
- Live connectivity proof: `[REQUEST_AND_AUDIT_RECEIPT_OR_NONE]`
- Outstanding security/rights review: `[REVIEWER_AND_DATE]`

**Decision:** suitable as an **architecture and governance case study** once wording is approved. Not suitable for advertising active clinical consultation, EHR access or registered healthcare service until separately evidenced.
