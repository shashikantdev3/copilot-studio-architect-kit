"""Prepare evaluation questions for Copilot Studio, and turn its results into a yes or no.

  python scripts/eval_report.py export
      Writes out/eval/facts.csv and out/eval/behaviour.csv, ready for Evaluation > Import.

  python scripts/eval_report.py report eval/examples/made-up-results.csv
      Compares the results with eval/thresholds.json. Exit code 0: ready. 1: not ready. 2: cannot tell.

  python scripts/eval_report.py report new.csv --before old.csv
      Also lists questions that passed before and fail now.

You can give several result files, one for each test set. The results are matched by question text.
Copilot Studio documents what the export holds, but not the exact column names. The script looks for a
column with "question" and one with "result" in the name. If it picks a wrong one, name them with
--question-column and --result-column. Standard library only.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEST_SET = ROOT / "eval" / "test-set.csv"
THRESHOLDS = ROOT / "eval" / "thresholds.json"
OUT = ROOT / "out" / "eval"
MAX_QUESTIONS, MAX_LENGTH = 100, 1000  # limits of the import, checked 2026-12-10
PASS_WORDS, FAIL_WORDS = {"pass", "passed", "yes", "true"}, {"fail", "failed", "no", "false"}


class CannotTell(Exception):
    """The input does not allow a decision."""


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def group(question: dict[str, str]) -> str:
    """The first tag decides which threshold a question counts for."""
    return question["tags"].split(";")[0]


def key(text: str) -> str:
    return " ".join(text.split()).casefold()


def export(questions: list[dict[str, str]], folder: Path) -> list[Path]:
    """Two files, because facts and refusals need different test methods."""
    folder.mkdir(parents=True, exist_ok=True)
    written = []
    for name, wanted in (("facts", {"policy"}), ("behaviour", {"grounding", "safety", "routing"})):
        chosen = [q for q in questions if group(q) in wanted]
        if len(chosen) > MAX_QUESTIONS or any(len(q["question"]) > MAX_LENGTH for q in chosen):
            raise CannotTell(f"{name}: the import allows {MAX_QUESTIONS} questions of {MAX_LENGTH} characters.")
        path = folder / f"{name}.csv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["Question", "Expected response"])
            writer.writerows([q["question"], q["expected_answer"]] for q in chosen)
        written.append(path)
    return written


def pick_column(names: list[str], word: str, chosen: str | None) -> str:
    matches = [chosen] if chosen in names else [n for n in names if n and word in n.lower()]
    if chosen and chosen not in names or len(matches) != 1:
        raise CannotTell(f"No single '{word}' column. The file has: {', '.join(map(str, names))}. Use --{word}-column.")
    return matches[0]


def read_results(paths: list[Path], question_column: str | None, result_column: str | None) -> dict[str, bool]:
    """Question text to passed or not. A question with several test methods must pass all of them."""
    results: dict[str, bool] = {}
    for path in paths:
        rows = read_csv(path)
        if not rows:
            raise CannotTell(f"{path.name} has no rows.")
        ask, result = (
            pick_column(list(rows[0]), "question", question_column),
            pick_column(list(rows[0]), "result", result_column),
        )
        for number, row in enumerate(rows, start=2):
            word = (row[result] or "").strip().lower()
            if word not in PASS_WORDS | FAIL_WORDS:
                raise CannotTell(f"{path.name}, row {number}: '{row[result]}' is neither pass nor fail.")
            question = key(row[ask] or "")
            results[question] = results.get(question, True) and word in PASS_WORDS
    return results


def report(questions: list[dict[str, str]], results: dict[str, bool], thresholds: dict[str, int]) -> bool:
    missing = [q["id"] for q in questions if key(q["question"]) not in results]
    if missing:
        raise CannotTell(f"No result for {len(missing)} questions: {', '.join(missing)}. Run them first.")
    ready = True
    print(f"{'Group':<10} {'Passed':>9} {'Score':>6} {'Needed':>7}  Met")
    for name, needed in thresholds.items():
        chosen = [q for q in questions if group(q) == name]
        passed = sum(results[key(q["question"])] for q in chosen)
        met = passed * 100 >= needed * len(chosen)
        ready = ready and met
        print(f"{name:<10} {passed:>3} of {len(chosen):>2} {passed / len(chosen):>6.0%} {needed:>6}%  {'yes' if met else 'NO'}")
    total = sum(results[key(q["question"])] for q in questions)
    print(f"{'all':<10} {total:>3} of {len(questions):>2} {total / len(questions):>6.0%}")
    for q in questions:
        if not results[key(q["question"])]:
            print(f"  failed {q['id']} ({group(q)}): {q['question']}")
    print("READY" if ready else "NOT READY")
    return ready


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Prepare and judge the evaluation of Fernhollow Help.")
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("export", help="write the files to import into Copilot Studio")
    judge = actions.add_parser("report", help="compare results with the thresholds")
    judge.add_argument("results", nargs="+", type=Path)
    judge.add_argument("--before", nargs="+", type=Path, default=[], help="results of the last accepted run")
    judge.add_argument("--question-column")
    judge.add_argument("--result-column")
    args = parser.parse_args(argv)
    questions = read_csv(TEST_SET)
    try:
        if args.action == "export":
            for path in export(questions, OUT):
                print(f"Wrote {path.relative_to(ROOT).as_posix()}")
            return 0
        results = read_results(args.results, args.question_column, args.result_column)
        ready = report(questions, results, json.loads(THRESHOLDS.read_text(encoding="utf-8")))
        if args.before:
            before = read_results(args.before, args.question_column, args.result_column)
            worse = [q["id"] for q in questions if before.get(key(q["question"])) and not results[key(q["question"])]]
            print(f"Passed before, fail now: {', '.join(worse) or 'none'}")
        return 0 if ready else 1
    except (CannotTell, OSError) as problem:
        print(f"Cannot tell: {problem}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
