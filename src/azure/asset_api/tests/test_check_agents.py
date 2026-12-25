"""The agent checker must find the known design errors, and must not guess when the file is wrong."""

import csv
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts"))

import check_agents

GOVERNANCE = ROOT / "src" / "governance"


def load(name: str) -> dict:
    return json.loads((GOVERNANCE / name).read_text(encoding="utf-8"))


@pytest.fixture
def risky() -> dict:
    return load("example-risky-agent.json")["agents"][0]


def test_fernhollow_agents_have_no_findings(capsys):
    assert check_agents.main(["risks"]) == 0
    assert check_agents.main(["policy"]) == 0


def test_example_has_every_kind_of_risk(risky):
    text = "\n".join(check_agents.risks(risky))
    assert all(word in text for word in ("LEAK PATH", "NO PERSON", "NO SIGN-IN", "NO OWNER"))


@pytest.mark.parametrize("position", [0, 1, 2])
def test_removing_any_one_of_the_three_closes_the_leak(risky, position):
    del risky["tools"][position]
    assert not any("LEAK PATH" in finding for finding in check_agents.risks(risky))


def test_a_person_in_front_of_the_exit_closes_the_leak(risky):
    risky["tools"][2]["person_confirms"] = True
    assert not any("LEAK PATH" in finding for finding in check_agents.risks(risky))


def test_policy_blocks_and_mixes(risky):
    text = "\n".join(check_agents.policy_findings(risky, load("data-policy.json")["policies"]))
    assert "BLOCKED by 'Fernhollow tenant baseline'" in text and "MIXED GROUPS" in text
    assert "BLOCKED by 'Fernhollow production'" in text


def test_production_policy_does_not_apply_to_a_developer_environment(risky):
    risky["environment"] = "fhw-dev-alex"
    text = "\n".join(check_agents.policy_findings(risky, load("data-policy.json")["policies"]))
    assert "production" not in text


@pytest.mark.parametrize(
    "change",
    [{"reads": "privat"}, {"send_out": True}, {"changes": True}],
)
def test_a_typing_error_is_refused(tmp_path, risky, change, capsys):
    risky["tools"][0].update(change)
    path = tmp_path / "agent.json"
    path.write_text(json.dumps({"agents": [risky]}), encoding="utf-8")
    assert check_agents.main(["risks", str(path)]) == 2


def test_unreadable_file_is_not_ok(tmp_path, capsys):
    assert check_agents.main(["risks", str(tmp_path / "missing.json")]) == 2


def test_owners_are_roles_not_people():
    with (ROOT / "src" / "data" / "people.csv").open(encoding="utf-8") as handle:
        people = {value for row in csv.DictReader(handle) for value in row.values()}
    for agent in load("agents.json")["agents"]:
        assert agent["owner"] not in people and agent["backup_owner"] not in people


def test_sample_inventory_matches_what_module_15_says():
    with (GOVERNANCE / "sample-inventory.csv").open(encoding="utf-8") as handle:
        inventory = list(csv.DictReader(handle))
    with (ROOT / "src" / "data" / "people.csv").open(encoding="utf-8") as handle:
        people = {row["Email"] for row in csv.DictReader(handle)}
    assert len(inventory) == 12
    assert len([a for a in inventory if a["Owner"] not in people]) == 2
    assert len([a for a in inventory if a["Authentication"] == "No authentication"]) == 1


def test_trello_example_gives_two_findings():
    agent = load("agents.json")["agents"][0]
    agent["tools"].append({"name": "Create a card", "connector": "Trello", "sends_out": True, "person_confirms": True})
    findings = check_agents.policy_findings(agent, load("data-policy.json")["policies"])
    assert len(findings) == 2 and "MIXED GROUPS" in findings[0] and "BLOCKED" in findings[1]
