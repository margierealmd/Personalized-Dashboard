#!/usr/bin/env python3
"""Deterministic evidence gate for synthetic portfolio demonstrations.

This checks evidence *within a stated scope*. It is NOT a security certificate,
clinical approval, public release, or connection to any real application.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

SOURCE_STATES = {"VERIFIED", "SIMULATED", "UNKNOWN"}
TEST_STATES = {"PASS", "FAIL", "BLOCKED", "NOT_RUN"}

def classify(finding: dict) -> str:
    required = {
        "id", "claim", "source_evidence", "test_status",
        "requires_domain_review", "domain_review_verified",
        "owner_accepted", "deployment_verified"
    }
    missing = required - set(finding)
    if missing:
        raise ValueError("Missing fields: " + ", ".join(sorted(missing)))
    if finding["source_evidence"] not in SOURCE_STATES:
        raise ValueError("Invalid source evidence")
    if finding["test_status"] not in TEST_STATES:
        raise ValueError("Invalid test status")
    for key in ("requires_domain_review", "domain_review_verified",
                "owner_accepted", "deployment_verified"):
        if not isinstance(finding[key], bool):
            raise ValueError(key + " must be boolean")
    if not isinstance(finding["id"], str) or not finding["id"].strip():
        raise ValueError("id must be a nonempty string")
    if not isinstance(finding["claim"], str) or not finding["claim"].strip():
        raise ValueError("claim must be a nonempty string")

    # Fail-closed: lack of source evidence or a failed test beats every approval.
    if finding["source_evidence"] != "VERIFIED":
        return "NEEDS_SOURCE_VERIFICATION"
    if finding["test_status"] == "FAIL":
        return "FAILED_TEST"
    if finding["test_status"] == "BLOCKED":
        return "BLOCKED_EXECUTION"
    if finding["test_status"] == "NOT_RUN":
        return "TEST_NOT_RUN"
    if finding["requires_domain_review"] and not finding["domain_review_verified"]:
        return "DOMAIN_REVIEW_PENDING"
    if not finding["owner_accepted"]:
        return "OWNER_REVIEW_PENDING"
    if not finding["deployment_verified"]:
        return "DEPLOYMENT_EVIDENCE_MISSING"
    return "TESTED_AND_APPROVED_IN_DEFINED_SCOPE"

def evaluate(findings: list[dict]) -> list[dict]:
    seen = set()
    result = []
    for item in findings:
        if item.get("id") in seen:
            raise ValueError("Duplicate finding ID")
        state = classify(item)
        seen.add(item["id"])
        result.append({"id": item["id"], "claim": item["claim"], "evidence_state": state})
    return result

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("synthetic_findings.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps({"notice": "SYNTHETIC EXAMPLES ONLY; not clinical or security validation",
                      "results": evaluate(data)}, indent=2))
