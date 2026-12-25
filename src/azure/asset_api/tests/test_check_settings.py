"""The settings check must stop a bad file before it reaches an environment."""

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts"))

import check_settings

TEMPLATE = ROOT / "src" / "solutions" / "deployment-settings.template.json"
GOOD = {
    "fhw_ApprovalLimitEur": "500",
    "fhw_AssetApiBaseUrl": "https://func-test.example.com/api",
    "fhw_ProcurementApprovers": "procurement@fernhollow.example",
}


def write(path: Path, values: dict, connections=()) -> str:
    data = {
        "EnvironmentVariables": [{"SchemaName": k, "Value": v} for k, v in values.items()],
        "ConnectionReferences": list(connections),
    }
    path.write_text(json.dumps(data), encoding="utf-8")
    return str(path)


def test_good_file(tmp_path):
    assert check_settings.main([write(tmp_path / "a.json", GOOD)]) == 0


def test_template_has_every_variable_and_is_not_ready(capsys):
    values, _ = check_settings.read_settings(TEMPLATE)
    assert set(values) == set(check_settings.defined_variables())
    assert check_settings.main([str(TEMPLATE)]) == 1
    assert "fhw_AssetApiBaseUrl: still empty or a placeholder" in capsys.readouterr().out


@pytest.mark.parametrize(
    "name, value",
    [
        ("fhw_ApprovalLimitEur", "500 EUR"),
        ("fhw_ApprovalLimitEur", ""),
        ("fhw_AssetApiBaseUrl", "http://func-test.example.com/api"),
        ("fhw_AssetApiBaseUrl", "https://func-test.example.com/api/"),
        ("fhw_ProcurementApprovers", "procurement"),
        ("fhw_ProcurementApprover", "procurement@fernhollow.example"),
    ],
)
def test_bad_values(tmp_path, name, value, capsys):
    assert check_settings.main([write(tmp_path / "a.json", GOOD | {name: value})]) == 1
    assert name in capsys.readouterr().out


def test_missing_variable_and_connection(tmp_path, capsys):
    values = {k: v for k, v in GOOD.items() if k != "fhw_ApprovalLimitEur"}
    path = write(tmp_path / "a.json", values, [{"LogicalName": "fhw_dataverse", "ConnectionId": ""}])
    assert check_settings.main([path]) == 1
    out = capsys.readouterr().out
    assert "fhw_ApprovalLimitEur: missing" in out and "fhw_dataverse: no ConnectionId" in out


def test_production_must_not_use_the_test_system(tmp_path, capsys):
    test = write(tmp_path / "test.json", GOOD)
    same = write(tmp_path / "same.json", GOOD | {"fhw_AssetApiBaseUrl": "https://FUNC-test.example.com/api"})
    good = write(tmp_path / "prod.json", GOOD | {"fhw_AssetApiBaseUrl": "https://func-prod.example.com/api"})
    assert check_settings.main([same, "--other", test]) == 1
    assert check_settings.main([good, "--other", test]) == 0
    assert "func-" not in capsys.readouterr().out.replace("prod.json", "")


def test_unreadable_files(tmp_path, capsys):
    broken = tmp_path / "broken.json"
    broken.write_text("{", encoding="utf-8")
    assert check_settings.main([str(broken)]) == 2
    assert check_settings.main([str(tmp_path / "missing.json")]) == 2
