"""Module 11 lab: see what a search service does with a question. Runs offline, standard library only.

  python scripts/search_lab.py ask "Who approves an order of 20000 EUR?"
  python scripts/search_lab.py ask "Can I take my holiday later?"
  python scripts/search_lab.py score
  python scripts/search_lab.py score --chunk file

It uses the same sections of the policy files that index_knowledge.py sends to Azure, and ranks them
with BM25, the method that keyword search in Azure is based on. The ranking is close to Azure, not
equal: Azure also changes words to their base form and has more settings.
"""

from __future__ import annotations

import argparse
import csv
import math
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from index_knowledge import ROOT, build_documents

TEST_SET = ROOT / "eval" / "test-set.csv"
COMMON_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "do", "does", "for",
    "from", "get", "have", "how", "i", "if", "in", "is", "it", "my", "not", "of",
    "on", "or", "that", "the", "this", "to", "what", "when", "which", "who", "will", "with",
    "you", "your",
}
SATURATION, LENGTH_WEIGHT = 1.2, 0.75  # the usual BM25 values, also the defaults in Azure


def words(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in COMMON_WORDS]


def whole_files(sections: list[dict]) -> list[dict]:
    """Join the sections of each file again, to show why splitting matters."""
    files: dict[str, dict] = {}
    for doc in sections:
        joined = files.setdefault(doc["source"], {**doc, "section": "(whole file)", "content": ""})
        joined["content"] += doc["content"] + "\n"
    return list(files.values())


def search(question: str, docs: list[dict], top: int = 3) -> list[tuple[float, dict]]:
    """The best documents for a question, with their scores. Documents without a common word are left out."""
    bags = [Counter(words(f"{d['title']} {d['content']}")) for d in docs]
    lengths = [sum(bag.values()) for bag in bags]
    average = sum(lengths) / len(lengths)
    results = []
    for doc, bag, length in zip(docs, bags, lengths, strict=True):
        score = 0.0
        for word in set(words(question)):
            containing = sum(1 for other in bags if word in other)
            if not bag[word]:
                continue
            rarity = math.log(1 + (len(docs) - containing + 0.5) / (containing + 0.5))
            damping = SATURATION * (1 - LENGTH_WEIGHT + LENGTH_WEIGHT * length / average)
            score += rarity * bag[word] * (SATURATION + 1) / (bag[word] + damping)
        if score > 0:
            results.append((score, doc))
    return sorted(results, key=lambda r: (-r[0], r[1]["id"]))[:top]


def policy_questions() -> list[dict[str, str]]:
    with TEST_SET.open(encoding="utf-8", newline="") as handle:
        return [q for q in csv.DictReader(handle) if q["tags"].startswith("policy")]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Keyword search over the Fernhollow policies.")
    actions = parser.add_subparsers(dest="action", required=True)
    ask = actions.add_parser("ask", help="show the best sections for one question")
    ask.add_argument("question")
    score = actions.add_parser("score", help="count how often the right policy is found")
    for sub in (ask, score):
        sub.add_argument("--top", type=int, default=3, help="how many results the model would get")
        sub.add_argument("--chunk", choices=["section", "file"], default="section")
    args = parser.parse_args(argv)

    docs = build_documents()
    if args.chunk == "file":
        docs = whole_files(docs)
    if args.action == "ask":
        found = search(args.question, docs, args.top)
        for number, (points, doc) in enumerate(found, start=1):
            print(f"{number}. {points:5.2f}  {doc['source']}  >  {doc['section']}")
        if not found:
            print("Nothing found. No section shares a word with the question.")
        return 0

    questions, sent, missed = policy_questions(), 0, []
    for item in questions:
        found = search(item["question"], docs, args.top)
        sent += sum(len(doc["content"].split()) for _, doc in found)
        if item["expected_source"] not in {doc["source"] for _, doc in found}:
            missed.append(item)
    hits = len(questions) - len(missed)
    print(f"Right policy in the top {args.top}: {hits} of {len(questions)} ({hits / len(questions):.0%})")
    print(f"Words sent to the model per question: about {sent // len(questions)}")
    for item in missed:
        print(f"  missed {item['id']}: {item['question']}  (needs {item['expected_source']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
