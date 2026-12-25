"""Check a deployment settings file before an import, not after.

  python scripts/check_settings.py deployment-settings.test.json
  python scripts/check_settings.py deployment-settings.prod.json --other deployment-settings.test.json

It compares the file with the environment variables in src/solutions/FernhollowCore:
every variable is there, no unknown ones, no placeholder left, and each value has the right form.
With --other it also finds a production file that still points to the test system.
It prints names, not values. Standard library only. Exit code 0: good. 1: findings. 2: not readable.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

DEFINITIONS = Path(__file__).resolve().parents[1] / "src" / "solutions" / "FernhollowCore" / "environmentvariabledefinitions"
NUMBER = "100000001"
PLACEHOLDER = re.compile(r"REPLACE|example\.invalid|^\s*$", re.IGNORECASE)
MUST_DIFFER = {"fhw_AssetApiBaseUrl"}  # one system for each stage


def defined_variables() -> dict[str, str]:
    """Name to type. The XML files are our own source, read from this repository."""
    out = {}
    for path in sorted(DEFINITIONS.glob("*/environmentvariabledefinition.xml")):
        root = ET.parse(path).getroot()
        out[root.attrib["schemaname"]] = root.findtext("type", "")
    return out


def read_settings(path: Path) -> tuple[dict[str, str], list[dict]]:
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    return {v["SchemaName"]: str(v["Value"]) for v in data["EnvironmentVariables"]}, data["ConnectionReferences"]


def is_number(value: str) -> bool:
    return re.fullmatch(r"\d+(\.\d+)?", value) is not None


def check(values: dict[str, str], connections: list[dict], defined: dict[str, str]) -> list[str]:
    out = [f"{name}: missing" for name in defined if name not in values]
    out += [f"{name}: not defined in FernhollowCore. A typing error?" for name in values if name not in defined]
    for name in (n for n in defined if n in values):
        value = values[name]
        if PLACEHOLDER.search(value):
            out.append(f"{name}: still empty or a placeholder")
        elif defined[name] == NUMBER and not is_number(value):
            out.append(f"{name}: must be a plain number such as 500")
        elif name.endswith("Url") and not re.fullmatch(r"https://[^\s/]+(/\S*[^/\s])?", value):
            out.append(f"{name}: must start with https:// and have no slash at the end")
        elif name.endswith("Approvers") and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
            out.append(f"{name}: must be one email address")
    for connection in connections:
        if not connection.get("ConnectionId"):
            out.append(f"{connection.get('LogicalName', 'a connection reference')}: no ConnectionId")
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a deployment settings file before an import.")
    parser.add_argument("file", type=Path)
    parser.add_argument("--other", type=Path, help="the settings of another stage, to compare")
    args = parser.parse_args(argv)
    try:
        values, connections = read_settings(args.file)
        findings = check(values, connections, defined_variables())
        if args.other:
            other, _ = read_settings(args.other)
            same = [n for n in sorted(MUST_DIFFER) if n in values and values[n].lower() == other.get(n, "").lower()]
            findings += [f"{name}: same as in {args.other.name}. Each stage needs its own system" for name in same]
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as problem:
        print(f"Cannot read the settings: {type(problem).__name__}: {problem}", file=sys.stderr)
        return 2
    for finding in findings:
        print(f"- {finding}")
    print(f"{args.file.name}: {'ok' if not findings else f'{len(findings)} findings'}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
