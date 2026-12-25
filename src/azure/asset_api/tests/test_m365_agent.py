"""The declarative agent must fit the schema limits and agree with the service requests guide.

Limits: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/declarative-agent-manifest-1.9
(2026-11-30). An unknown property makes the whole file invalid, so the allowed names are listed here.
"""

import json
import re
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[3]
AGENT = json.loads((SRC_DIR / "m365" / "request-writer" / "declarativeAgent.json").read_text(encoding="utf-8"))
GUIDE = (SRC_DIR / "knowledge" / "company-service-requests-guide.md").read_text(encoding="utf-8")
ALLOWED = {
    "$schema", "version", "id", "name", "description", "instructions", "capabilities", "conversation_starters",
    "actions", "agent_skills", "behavior_overrides", "disclaimer", "sensitivity_label", "editorial_answers",
    "worker_agents", "user_overrides",
}  # fmt: skip


def test_fits_the_schema_limits_and_agent_builder():
    assert set(AGENT) <= ALLOWED
    assert AGENT["version"] == "v1.9" and "/v1.9/" in AGENT["$schema"]
    assert len(AGENT["name"]) <= 30  # Agent Builder allows 30, the schema 100
    assert len(AGENT["description"]) <= 1000
    assert len(AGENT["instructions"]) <= 8000
    assert len(AGENT["conversation_starters"]) <= 12


def test_has_no_data_source_and_no_action():
    assert not {"capabilities", "actions", "worker_agents", "agent_skills"} & set(AGENT)


def test_categories_and_urgencies_match_the_guide():
    names = set(re.findall(r"^\| (IT|HR|Procurement|Urgent|Normal|Low) \|", GUIDE, flags=re.MULTILINE))
    assert names == {"IT", "HR", "Procurement", "Urgent", "Normal", "Low"}
    for name in names:
        assert re.search(rf"\b{name}\b", AGENT["instructions"]), name
    assert "lost or stolen" in GUIDE and "lost or stolen" in AGENT["instructions"]
    device_policy = (SRC_DIR / "knowledge" / "it-devices-and-access-policy.md").read_text(encoding="utf-8")
    assert "2 hours" in device_policy and "within 2 hours" in AGENT["instructions"]
