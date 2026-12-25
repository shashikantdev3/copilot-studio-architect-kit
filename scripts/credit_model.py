"""Estimate Copilot Credits for a month, and find the assumption that matters most.

  python scripts/credit_model.py
  python scripts/credit_model.py out/my-model.json

The input is a JSON file with rates and assumptions (default: src/governance/credit-model.json).
It is an estimate, not a quote. Standard library only.
"""

from __future__ import annotations

import argparse
import copy
import json
import math
import sys
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "src" / "governance" / "credit-model.json"


def per_conversation(model: dict) -> float:
    return sum(model["rates"][step] * count for step, count in model["per_conversation"].items())


def per_month(model: dict) -> float:
    v = model["volume"]
    conversations = v["employees"] * v["active_share"] * v["conversations_per_person"]
    return conversations * (1 - v["not_charged_share"]) * per_conversation(model)


def sensitivity(model: dict, change: float = 0.5) -> list[tuple[str, float]]:
    """Credits a month when one assumption is higher by `change`. The biggest effect comes first."""
    out = []
    for part in ("per_conversation", "volume"):
        for name, value in model[part].items():
            if not value:
                continue
            other = copy.deepcopy(model)
            other[part][name] = value * (1 + change)
            out.append((name, per_month(other)))
    base = per_month(model)
    return sorted(out, key=lambda item: -abs(item[1] - base))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Estimate Copilot Credits for a month.")
    parser.add_argument("file", nargs="?", type=Path, default=DEFAULT)
    args = parser.parse_args(argv)
    try:
        model = json.loads(args.file.read_text(encoding="utf-8"))
        month, one = per_month(model), per_conversation(model)
        rows = sensitivity(model)
        packs = math.ceil(month / model["pack_credits"])
    except (OSError, ValueError, KeyError, TypeError, ZeroDivisionError) as problem:
        print(f"Cannot use the file: {type(problem).__name__}: {problem}", file=sys.stderr)
        return 2
    print(f"Credits per conversation: {one:.1f}")
    print(f"Credits per month:        {month:,.0f}")
    print(f"Prepaid packs needed:     {packs} (of {model['pack_credits']:,} credits)")
    print(f"Rates checked:            {model['rates']['checked']}")
    print("\nWhat if one assumption is 50% higher?")
    for name, value in rows:
        print(f"  {name:<26}{value:>9,.0f}  ({(value - month) / month:+.0%})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
