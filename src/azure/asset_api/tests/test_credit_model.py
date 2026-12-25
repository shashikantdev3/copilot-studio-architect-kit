"""The calculator and the cost model page must tell the same story."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts"))

import credit_model

MODEL = json.loads(credit_model.DEFAULT.read_text(encoding="utf-8"))
PAGE = (ROOT / "docs" / "architecture" / "cost-model.md").read_text(encoding="utf-8")


def test_matches_the_cost_model_page():
    shown = float(re.search(r"\*\*about ([\d.]+)\*\*", PAGE).group(1))
    assert round(credit_model.per_conversation(MODEL), 1) == shown
    month = int(re.search(r"\*\*about ([\d,]+)\*\*(?= \|\n\n)", PAGE).group(1).replace(",", ""))
    assert abs(credit_model.per_month(MODEL) - month) < month * 0.02


def test_biggest_effect_comes_first():
    values = [abs(v - credit_model.per_month(MODEL)) for _, v in credit_model.sensitivity(MODEL)]
    assert values == sorted(values, reverse=True) and values[0] > 0


def test_bad_file_is_refused(tmp_path, capsys):
    path = tmp_path / "bad.json"
    path.write_text('{"rates": {}}', encoding="utf-8")
    assert credit_model.main([str(path)]) == 2
    assert credit_model.main([str(tmp_path / "missing.json")]) == 2


def test_default_file_runs(capsys):
    assert credit_model.main([]) == 0
    assert "Prepaid packs needed:     1" in capsys.readouterr().out
