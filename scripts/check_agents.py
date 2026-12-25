"""Check the agent list against Fernhollow's rules, before anybody builds or publishes.

  python scripts/check_agents.py risks                                        module 13
  python scripts/check_agents.py policy                                       module 15
  python scripts/check_agents.py risks src/governance/example-risky-agent.json

risks    An agent that reads personal data, reads text that outsiders can write, and can send data out
         is one trick away from a leak. Also: high-impact changes without a person, no sign-in, no owner.
policy   Which connectors would the data policy block, and does an agent mix two groups?

It reads text files. It does not connect to a tenant, so it finds design errors, not wrong settings.
Standard library only. Exit code 0: no findings. 1: findings. 2: the file is not usable.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parents[1] / "src" / "governance"
READS, IMPACTS = {"shared", "personal", "untrusted"}, {"low", "high"}
ANONYMOUS = "Chat without Microsoft Entra ID authentication in Copilot Studio"
TOOL_FIELDS = {"name", "connector", "reads", "sends_out", "person_confirms", "changes", "impact"}


def problems_in(agent: dict) -> list[str]:
    """A typing error must not hide a risk, so unknown words are refused."""
    out = []
    for tool in agent["tools"]:
        unknown = set(tool) - TOOL_FIELDS
        if unknown:
            out.append(f"{agent['name']} / {tool['name']}: unknown field {', '.join(sorted(unknown))}")
        if tool.get("reads", "shared") not in READS:
            out.append(f"{agent['name']} / {tool['name']}: reads must be one of {', '.join(sorted(READS))}")
        if tool.get("changes") and tool.get("impact") not in IMPACTS:
            out.append(f"{agent['name']} / {tool['name']}: a tool that changes data needs impact low or high")
    return out


def names(tools: list[dict]) -> str:
    return ", ".join(t["name"] for t in tools)


def risks(agent: dict) -> list[str]:
    tools = agent["tools"]
    personal = [t for t in tools if t.get("reads") == "personal"]
    untrusted = [t for t in tools if t.get("reads") == "untrusted"]
    exits = [t for t in tools if t.get("sends_out") and not t.get("person_confirms")]
    out = []
    if personal and untrusted and exits:
        out.append(
            f"LEAK PATH: personal data ({names(personal)}) + text from outside ({names(untrusted)}) "
            f"+ a way out without a person ({names(exits)}). Remove one of the three."
        )
    alone = [t for t in tools if t.get("changes") and t["impact"] == "high" and not t.get("person_confirms")]
    if alone:
        out.append(f"NO PERSON: {names(alone)} has high impact. Move the decision into an approval (module 06).")
    if personal and not agent["sign_in"]:
        out.append("NO SIGN-IN: the agent reads personal data and does not know who is asking.")
    if not agent["owner"] or not agent["backup_owner"]:
        out.append("NO OWNER: name an owner and a backup owner.")
    return out


def group_of(connector: str, policy: dict) -> str:
    if connector in policy["blocked"]:
        return "blocked"
    return "business" if connector in policy["business"] else policy["everything_else"]


def policy_findings(agent: dict, policies: list[dict]) -> list[str]:
    used = [t["connector"] for t in agent["tools"] if t["connector"]] + agent["channels"] + agent["features"]
    if not agent["sign_in"]:
        used.append(ANONYMOUS)
    used = sorted(set(used))
    out = []
    for policy in policies:
        if "*" not in policy["environments"] and agent["environment"] not in policy["environments"]:
            continue
        groups = {connector: group_of(connector, policy) for connector in used}
        blocked = [c for c, g in groups.items() if g == "blocked"]
        if blocked:
            out.append(f"BLOCKED by '{policy['name']}': {', '.join(blocked)}")
        business, other = ([c for c, g in groups.items() if g == wanted] for wanted in ("business", "non-business"))
        if business and other:
            out.append(f"MIXED GROUPS in '{policy['name']}': {', '.join(other)} cannot be used with business connectors")
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check the agent list against Fernhollow's rules.")
    parser.add_argument("check", choices=["risks", "policy"])
    parser.add_argument("agents", nargs="?", type=Path, default=FOLDER / "agents.json")
    parser.add_argument("--policy-file", type=Path, default=FOLDER / "data-policy.json")
    args = parser.parse_args(argv)
    try:
        agents = json.loads(args.agents.read_text(encoding="utf-8"))["agents"]
        policies = json.loads(args.policy_file.read_text(encoding="utf-8"))["policies"]
        errors = [p for agent in agents for p in problems_in(agent)]
    except (OSError, KeyError, ValueError) as problem:
        errors = [f"cannot read the file: {type(problem).__name__}: {problem}"]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 2
    total = 0
    for agent in agents:
        findings = risks(agent) if args.check == "risks" else policy_findings(agent, policies)
        total += len(findings)
        print(f"{agent['name']} ({agent['environment']}): {'ok' if not findings else f'{len(findings)} findings'}")
        for finding in findings:
            print(f"  - {finding}")
    return 1 if total else 0


if __name__ == "__main__":
    raise SystemExit(main())
