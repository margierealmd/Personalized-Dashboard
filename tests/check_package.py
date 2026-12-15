"""Static package check only; does not run an agent or validate outcomes."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
NAMES = (
    "cerebrum",
    "cerebellum",
    "interview-preparation",
    "software-project-management",
    "application-documentation",
    "study-preparation",
)
FORBIDDEN = (
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)(?:sk-[A-Za-z0-9]{18,}|ghp_[A-Za-z0-9]{18,})"),
    re.compile(r"(?i)[A-Z]:[/\\]Users[/\\]"),
)
for name in NAMES:
    path = ROOT / "agents" / name / "SKILL.md"
    data = path.read_text(encoding="utf-8")
    assert data.startswith("---\n"), path
    _, front, body = data.split("---", 2)
    assert re.search(rf"(?m)^name: {re.escape(name)}$", front), name
    assert re.search(r"(?m)^description: .{20,1024}$", front), name
    assert len(body.strip()) > 500, name
scenarios = json.loads((ROOT / "examples" / "scenarios.json").read_text(encoding="utf-8"))
assert len(scenarios) == len(NAMES)
assert {s["skill"] for s in scenarios} == set(NAMES)
for s in scenarios:
    assert s["input"] and s["expected"]
for path in ROOT.rglob("*"):
    if path.is_file() and path.suffix.lower() in {".md", ".py", ".json"}:
        body = path.read_text(encoding="utf-8")
        for pattern in FORBIDDEN:
            assert not pattern.search(body), (path, pattern)
print("PASS: six Agent Skills, six synthetic scenarios, structural and bounded sensitive-string screening.")
print("NOT TESTED: model behavior, live integration, historical-source secrecy or clinical reliability.")
