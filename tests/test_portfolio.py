"""Tests only public synthetic and structural artifacts. No real app data or APIs."""
from pathlib import Path
import ast
import importlib.util
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "examples" / "evidence_gate.py"
SPEC = importlib.util.spec_from_file_location("evidence_gate", MODULE)
gate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(gate)

def fixture(**overrides):
    data = {
        "id": "SYNTHETIC-TEST-1", "claim": "Synthetic claim",
        "source_evidence": "VERIFIED", "test_status": "PASS",
        "requires_domain_review": False, "domain_review_verified": False,
        "owner_accepted": False, "deployment_verified": False
    }
    data.update(overrides)
    return data

class EvidenceGateTests(unittest.TestCase):
    def test_no_source_proof_wins_over_pass(self):
        self.assertEqual(gate.classify(fixture(source_evidence="SIMULATED",test_status="PASS",owner_accepted=True,deployment_verified=True)),
                         "NEEDS_SOURCE_VERIFICATION")
    def test_failed_test_wins_over_owner_acceptance(self):
        self.assertEqual(gate.classify(fixture(test_status="FAIL",owner_accepted=True,deployment_verified=True)),
                         "FAILED_TEST")
    def test_blocked_not_false_success(self):
        self.assertEqual(gate.classify(fixture(test_status="BLOCKED")), "BLOCKED_EXECUTION")
    def test_not_run_not_pass(self):
        self.assertEqual(gate.classify(fixture(test_status="NOT_RUN")), "TEST_NOT_RUN")
    def test_domain_review_gate(self):
        self.assertEqual(gate.classify(fixture(requires_domain_review=True)), "DOMAIN_REVIEW_PENDING")
    def test_owner_gate(self):
        self.assertEqual(gate.classify(fixture()), "OWNER_REVIEW_PENDING")
    def test_deployment_proof_gate(self):
        self.assertEqual(gate.classify(fixture(owner_accepted=True)), "DEPLOYMENT_EVIDENCE_MISSING")
    def test_positive_case_narrowly_scoped(self):
        self.assertEqual(gate.classify(fixture(owner_accepted=True,deployment_verified=True)), "TESTED_AND_APPROVED_IN_DEFINED_SCOPE")
    def test_missing_fields_error(self):
        with self.assertRaises(ValueError): gate.classify({"id": "A"})
    def test_duplicate_id_error(self):
        f=fixture()
        with self.assertRaises(ValueError): gate.evaluate([f,f])

class PublicationTests(unittest.TestCase):
    def test_five_separate_case_studies(self):
        projects=("overlord","genexsme","genexsl","livmd-ehr","livmd-healthcare-solutions")
        for name in projects:
            text=(ROOT/"projects"/name/"CASE_STUDY.md").read_text(encoding="utf-8")
            self.assertIn("##",text)
            self.assertIn("[",text)  # editable placeholders
            self.assertTrue("not" in text.lower() or "unverified" in text.lower())
    def test_three_skill_packages(self):
        skills=("audit-reconciliation","scientific-evidence-quality-gate","clinical-integration-truth-audit")
        for name in skills:
            p=ROOT/"agents"/name/"SKILL.md"
            text=p.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"))
            front=text.split("---",2)[1]
            self.assertIn("name: "+name,front)
            self.assertRegex(front,r"(?m)^description: .{40,1024}$")
            self.assertGreater(len(text),1000)
    def test_synthetic_example_results(self):
        data=json.loads((ROOT/"examples"/"synthetic_findings.json").read_text(encoding="utf-8"))
        states=[x["evidence_state"] for x in gate.evaluate(data)]
        self.assertEqual(states,["OWNER_REVIEW_PENDING","FAILED_TEST","FAILED_TEST","TEST_NOT_RUN","NEEDS_SOURCE_VERIFICATION"])
    def test_demo_code_syntax(self):
        ast.parse(MODULE.read_text(encoding="utf-8"))
    def test_bounded_privacy_patterns(self):
        patterns=[
            re.compile(r"(?i)[A-Z]:[/\\]Users[/\\]"),
            re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
            re.compile(r"(?i)(?:ghp_|github_pat_)[A-Za-z0-9_]{16,}"),
            re.compile(r"(?i)sk-[A-Za-z0-9]{18,}"),
            re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"),
            re.compile(r"(?i)DUMMY-MARGIEREAL-[0-9]"),
        ]
        for path in ROOT.rglob("*"):
            if path.is_file() and path.suffix.lower() in (".md",".json",".py"):
                body=path.read_text(encoding="utf-8")
                for pattern in patterns:
                    self.assertIsNone(pattern.search(body), str(path)+" sensitive pattern")

if __name__=="__main__":
    unittest.main()
