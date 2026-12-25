"""The Fernhollow sample data must agree with itself, the asset API and the policies.

Module 05 loads src/data/*.csv into Dataverse, and the asset API serves sample_assets.json.
If the two drift apart, the agent gives different answers from the two sources. The same is true
for the policies in src/knowledge, which repeat the limits, prices and replacement cycles.
"""

import csv
import json
import re
from datetime import date
from pathlib import Path

API_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = Path(__file__).resolve().parents[3]
DATA_DIR = SRC_DIR / "data"
KNOWLEDGE_DIR = SRC_DIR / "knowledge"
EVAL_FILE = SRC_DIR.parent / "eval" / "test-set.csv"

SNAPSHOT = date(2026, 12, 1)  # the day the statuses in assets.csv describe
REGIONS = {"North", "Central", "Coast", "South"}
DEVICES_BY_ROLE = {  # it-devices-and-access-policy.md, section 1
    "Office staff": {"Laptop"},
    "Field technician": {"Rugged tablet", "Work phone"},
    "Site lead": {"Laptop", "Rugged tablet"},
}
CYCLE_YEARS = {"Office staff": 4, "Field technician": 3, "Site lead": 3}


def rows(name: str) -> list[dict[str, str]]:
    with (DATA_DIR / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def policy(name: str) -> str:
    return (KNOWLEDGE_DIR / name).read_text(encoding="utf-8")


def years_after(day: date, years: int) -> date:
    return day.replace(year=day.year + years)


def test_assets_csv_matches_api_sample_data():
    api = json.loads((API_DIR / "sample_assets.json").read_text(encoding="utf-8"))
    expected = [
        [a["asset_tag"], a["device_type"], a["model"], a["owner_email"], a["region"], a["purchase_date"], a["status"]]
        for a in api
    ]
    actual = [list(r.values()) for r in rows("assets.csv")]
    assert actual == expected


def test_requests_point_at_known_assets_and_vendors():
    assets = {r["Asset tag"] for r in rows("assets.csv")}
    vendors = {r["Vendor code"] for r in rows("vendors.csv")}
    for request in rows("requests.csv"):
        assert not request["Asset tag"] or request["Asset tag"] in assets, request["Request number"]
        assert not request["Vendor code"] or request["Vendor code"] in vendors, request["Request number"]


def test_request_status_follows_the_approval_rules():
    limit = 500  # default of fhw_ApprovalLimitEur; module 04 rule: Procurement above the limit
    vendors = {r["Vendor code"]: r for r in rows("vendors.csv")}
    for request in rows("requests.csv"):
        vendor = vendors.get(request["Vendor code"])
        unsafe = vendor and vendor["Approved"] == "No" and vendor["Safety-critical items"] == "Yes"
        needs_approval = request["Category"] == "Procurement" and (float(request["Amount EUR"]) > limit or unsafe)
        allowed = {"Needs approval", "Approved", "Rejected"} if needs_approval else {"New", "Done"}
        assert request["Status"] in allowed, request["Request number"]


def test_requests_cover_every_choice_value():
    requests = rows("requests.csv")
    assert {r["Category"] for r in requests} == {"IT", "HR", "Procurement"}
    assert {r["Urgency"] for r in requests} == {"Low", "Normal", "Urgent"}
    assert {r["Status"] for r in requests} == {"New", "Needs approval", "Approved", "Rejected", "Done"}
    assert any(r["Internal note"] for r in requests), "column security needs a value to hide"


def test_vendor_codes_are_codes_not_names():
    for vendor in rows("vendors.csv"):
        assert vendor["Vendor code"].startswith("V-") and vendor["Vendor code"][2:].isdigit()


def test_people_are_consistent():
    people = {p["Email"]: p for p in rows("people.csv")}
    assert len(people) == len(rows("people.csv"))
    for email, person in people.items():
        assert email.endswith("@fernhollow.example"), email
        assert person["Region"] in REGIONS, email
        manager = person["Line manager email"]
        assert manager != email
        assert manager in people or person["Job title"] == "Managing Director", email
    directors = [p["Region"] for p in people.values() if p["Job title"] == "Regional Director"]
    assert sorted(directors) == sorted(REGIONS)
    assert sum(p["Job title"] == "Finance Director" for p in people.values()) == 1
    assert sum(p["Job title"] == "Managing Director" for p in people.values()) == 1


def test_requesters_and_owners_are_known_people():
    people = {p["Email"]: p for p in rows("people.csv")}
    assert {r["Requested by"] for r in rows("requests.csv")} <= set(people)
    for asset in rows("assets.csv"):
        if asset["Owner email"]:
            assert asset["Region"] == people[asset["Owner email"]]["Region"], asset["Asset tag"]
        else:
            assert asset["Status"] == "Loan pool", asset["Asset tag"]


def test_everyone_has_the_devices_for_their_role():
    owned: dict[str, set[str]] = {}
    for asset in rows("assets.csv"):
        owned.setdefault(asset["Owner email"], set()).add(asset["Device type"])
    for person in rows("people.csv"):
        assert DEVICES_BY_ROLE[person["Device role"]] <= owned[person["Email"]], person["Email"]
    loans = {a["Region"] for a in rows("assets.csv") if a["Status"] == "Loan pool"}
    assert loans == REGIONS  # company-offices-and-contacts.md promises one in every office


def test_replacement_status_follows_the_cycle():
    roles = {p["Email"]: p["Device role"] for p in rows("people.csv")}
    for asset in rows("assets.csv"):
        if not asset["Owner email"]:
            continue
        due = years_after(date.fromisoformat(asset["Purchase date"]), CYCLE_YEARS[roles[asset["Owner email"]]])
        allowed = {"Due for replacement", "In repair"} if due <= SNAPSHOT else {"In use", "In repair"}
        assert asset["Status"] in allowed, asset["Asset tag"]


def test_approval_matrix_matches_the_purchasing_policy():
    text = policy("procurement-purchasing-policy.md")
    bands = rows("approval-matrix.csv")
    assert [b["Above EUR"] for b in bands[1:]] == [b["Up to EUR"] for b in bands[:-1]]
    for band in bands[1:-1]:
        low, high = int(band["Above EUR"]), int(band["Up to EUR"])
        line = next(x for x in text.splitlines() if x.startswith(f"| {low:,}.01 to {high:,} EUR"))
        for approver in band["Approvers in order"].split(";"):
            assert approver.lower() in line.lower(), line
    assert f"| Up to {bands[0]['Up to EUR']} EUR | Your line manager |" in text
    last = next(x for x in text.splitlines() if x.startswith(f"| Over {int(bands[-1]['Above EUR']):,} EUR"))
    assert "Finance Director" in last
    assert f"at least {bands[-1]['Quotes needed']} vendors" in last


def test_security_roles_are_least_privilege():
    roles = {(r["Role"], r["Table"]): r for r in rows("security-roles.csv")}
    assert len(roles) == 12
    assert {p["Security role"] for p in rows("people.csv")} <= {role for role, _ in roles}
    for key, role in roles.items():
        assert role["Delete"] == role["Share"] == "None", key
    employee = roles["Fernhollow Employee", "Request"]
    assert employee["Read"] == "User"
    # Write would let people approve their own request. The agent flow creates the rows.
    assert {v for k, v in employee.items() if k not in ("Role", "Table", "Read")} == {"None"}
    assert roles["Fernhollow Agent Service", "Request"]["Assign"] == "Organization"
    # Setting a lookup needs Append on Request and Append to on the other table.
    assert roles["Fernhollow Agent Service", "Request"]["Append"] == "Organization"
    for table in ("Asset", "Vendor"):
        assert roles["Fernhollow Agent Service", table]["Append to"] == "Organization"
        assert roles["Fernhollow Agent Service", table]["Write"] == "None"


def test_standard_prices_and_vendors_match_the_requests():
    text = policy("it-devices-and-access-policy.md")
    prices = {m[0]: int(m[1].replace(",", "")) for m in re.findall(r"^\| ([A-Z][a-z ]+) \| ([\d,]+) \| V-", text, re.MULTILINE)}
    assert set(prices) == {"Laptop", "Rugged tablet", "Work phone"}
    devices = {a["Asset tag"]: a["Device type"] for a in rows("assets.csv")}
    replacements = [r for r in rows("requests.csv") if r["Category"] == "Procurement" and r["Asset tag"]]
    assert replacements
    for request in replacements:
        assert float(request["Amount EUR"]) == prices[devices[request["Asset tag"]]], request["Request number"]
    approved = {v["Vendor code"] for v in rows("vendors.csv") if v["Approved"] == "Yes"}
    assert set(re.findall(r"V-\d{3}", text)) <= approved


def test_evaluation_answers_are_in_their_source_file():
    with EVAL_FILE.open(encoding="utf-8", newline="") as handle:
        questions = list(csv.DictReader(handle))
    for q in questions:
        if q["expected_source"] == "none":
            continue
        text = policy(q["expected_source"]).lower().replace("*", "")
        if q["check"].startswith("contains:") and "policy" in q["tags"].split(";"):
            assert q["check"].removeprefix("contains:").lower() in text, q["id"]


def test_escalate_topic_uses_the_published_extensions():
    topic = SRC_DIR / "solutions/FernhollowAgents/botcomponents/fhw_fernhollowHelp.topic.Escalate/data"
    in_topic = set(re.findall(r"extension (\d{4})", topic.read_text(encoding="utf-8")))
    contacts = policy("company-offices-and-contacts.md")
    assert in_topic == {"2100", "2199", "2200", "2300"}
    for number in in_topic:
        assert number in contacts, number


def test_routing_set_uses_known_agents_and_real_vendors():
    with (EVAL_FILE.parent / "routing-set.csv").open(encoding="utf-8", newline="") as handle:
        questions = list(csv.DictReader(handle))
    assert len({q["id"] for q in questions}) == len(questions)
    vendors = {v["Vendor code"] for v in rows("vendors.csv")}
    for item in questions:
        agents = set(item["expected_agents"].split(";"))
        assert agents <= {"hr", "it", "procurement"} or agents in ({"main"}, {"none"}), item["id"]
        assert set(re.findall(r"V-[0-9]{3}", item["question"])) <= vendors, item["id"]
        assert item["question"] and item["why"], item["id"]
