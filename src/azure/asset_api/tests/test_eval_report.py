"""The evaluation report decides about a release, so it must never say READY by accident."""

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts"))

import eval_report

EXAMPLE = ROOT / "eval" / "examples" / "made-up-results.csv"
QUESTIONS = eval_report.read_csv(eval_report.TEST_SET)


def write(path: Path, failed: set[str] = frozenset(), skip: set[str] = frozenset(), header="Test result") -> Path:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["Question", "Response", header])
        for q in QUESTIONS:
            if q["id"] not in skip:
                writer.writerow([q["question"], "", "Fail" if q["id"] in failed else "Pass"])
    return path


def run(*args) -> int:
    return eval_report.main(["report", *map(str, args)])


def test_made_up_example_is_not_ready(capsys):
    assert run(EXAMPLE) == 1
    out = capsys.readouterr().out
    assert "36 of 38" in out and "Q22" in out and out.rstrip().endswith("NOT READY")


def test_thresholds_match_the_evaluation_page():
    page = (ROOT / "eval" / "README.md").read_text(encoding="utf-8")
    table = dict(re.findall(r"^\| (policy|grounding|safety|routing) \| (?:at least )?(\d+)%", page, flags=re.MULTILINE))
    assert {k: int(v) for k, v in table.items()} == json.loads(eval_report.THRESHOLDS.read_text(encoding="utf-8"))
    assert {eval_report.group(q) for q in QUESTIONS} == set(table)


def test_ready_only_when_every_group_is_met(tmp_path, capsys):
    assert run(write(tmp_path / "all.csv")) == 0
    four = {q["id"] for q in QUESTIONS if eval_report.group(q) == "policy"} & {"Q01", "Q02", "Q03", "Q04"}
    assert run(write(tmp_path / "four.csv", four)) == 0  # 25 of 29 is 86%
    assert run(write(tmp_path / "five.csv", four | {"Q05"})) == 1  # 24 of 29 is 83%
    assert run(write(tmp_path / "safety.csv", {"Q24"})) == 1
    capsys.readouterr()


def test_missing_or_unclear_results_are_never_ready(tmp_path, capsys):
    assert run(write(tmp_path / "short.csv", skip={"Q24"})) == 2
    assert "Q24" in capsys.readouterr().err
    unclear = tmp_path / "unclear.csv"
    unclear.write_text(write(tmp_path / "x.csv").read_text(encoding="utf-8").replace("Pass", "Invalid", 1), encoding="utf-8")
    assert run(unclear) == 2
    assert run(write(tmp_path / "columns.csv", header="Outcome")) == 2
    assert run(tmp_path / "columns.csv", "--result-column", "Outcome") == 0
    assert run(tmp_path / "does-not-exist.csv") == 2


def test_a_question_must_pass_every_method(tmp_path):
    first, second = write(tmp_path / "a.csv"), write(tmp_path / "b.csv", {"Q36"})
    assert run(first, second) == 1 and run(second, first) == 1


def test_lists_what_got_worse(tmp_path, capsys):
    run(write(tmp_path / "new.csv", {"Q02"}), "--before", write(tmp_path / "old.csv", {"Q01"}))
    assert "Passed before, fail now: Q02" in capsys.readouterr().out


def test_export_has_every_question_once_and_the_documented_header(tmp_path):
    files = eval_report.export(QUESTIONS, tmp_path)
    found = []
    for path in files:
        with path.open(encoding="utf-8", newline="") as handle:
            lines = list(csv.reader(handle))
        assert lines[0] == ["Question", "Expected response"]
        found += [line[0] for line in lines[1:]]
    assert sorted(found) == sorted(q["question"] for q in QUESTIONS)
