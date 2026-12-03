"""The Dataverse sample rows in src/data must agree with the asset API's sample data.

Module 05 loads src/data/*.csv into Dataverse, and the asset API serves sample_assets.json.
If the two drift apart, the agent gives different answers from the two sources.
"""

import csv
import json
from pathlib import Path

API_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = Path(__file__).resolve().parents[3] / "data"


def rows(name: str) -> list[dict[str, str]]:
    with (DATA_DIR / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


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


def test_request_status_follows_the_default_approval_limit():
    limit = 500  # default of fhw_ApprovalLimitEur; module 04 rule: Procurement above the limit
    for request in rows("requests.csv"):
        needs_approval = request["Category"] == "Procurement" and float(request["Amount EUR"]) > limit
        expected = "Needs approval" if needs_approval else "New"
        assert request["Status"] == expected, request["Request number"]


def test_vendor_codes_are_codes_not_names():
    for vendor in rows("vendors.csv"):
        assert vendor["Vendor code"].startswith("V-") and vendor["Vendor code"][2:].isdigit()
