"""Repo checks that CI runs on every pull request. Standard library only.

Checks:
  1. labels      every task in a module README and every challenge has a cost label;
                 every challenge also has a difficulty, a level and a "done when"
  2. secrets     nothing in the repo looks like a secret or key
  3. env-urls    no Dataverse environment URL is hard-coded under src/
  4. style       no em dashes in Markdown (house style: plain, simple English)
  5. solutions   in the agent source, folder names, schema names, parents and topic links agree

Usage: python scripts/check_repo.py [labels|secrets|env-urls|style|solutions ...]
Exit code 1 if any check fails.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COST_LABELS = {"free-tier", "trial", "payg", "needs-licence", "needs-admin"}
DIFFICULTIES = {"starter", "intermediate", "advanced"}
LEVELS = {"architect", "senior", "principal"}  # docs/role-levels.md
SKIP_DIRS = {".git", "node_modules", "out", "site", "site-src", ".venv", "__pycache__", ".azure"}
TEXT_SUFFIXES = {".md", ".py", ".ps1", ".sh", ".json", ".yml", ".yaml", ".bicep", ".xml", ".csv", ".txt", ""}

SECRET_PATTERNS = [
    (re.compile(r"AccountKey=[A-Za-z0-9+/=]{20,}"), "storage account key"),
    (re.compile(r"SharedAccessSignature=|[?&]sig=[A-Za-z0-9%]{20,}"), "SAS token"),
    (re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"), "private key"),
    (re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"), "JWT token"),
    (re.compile(r"(?i)(client_?secret|api_?key|password)\s*[:=]\s*[\"'][^\"'\s]{12,}[\"']"), "inline secret"),
    (re.compile(r"\b[A-Za-z0-9_~.-]{3}8Q~[A-Za-z0-9_~.-]{31,34}\b"), "Entra client secret"),
    (re.compile(r"(?i)x-functions-key\s*[:=]\s*[A-Za-z0-9_-]{30,}"), "function key"),
]
ENV_URL = re.compile(r"[a-z0-9-]+\.crm[0-9]*\.dynamics\.com", re.IGNORECASE)
EM_DASH = chr(0x2014)


def text_files(base: Path):
    for path in base.rglob("*"):
        if (
            path.is_file()
            and not (set(path.relative_to(ROOT).parts) & SKIP_DIRS)
            and path.suffix.lower() in TEXT_SUFFIXES
        ):
            yield path


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return ""


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def blocks(text: str, heading: re.Pattern) -> list[tuple[str, str]]:
    """Split text into (heading line, body) pairs for headings that match."""
    lines = text.splitlines()
    out: list[tuple[str, str]] = []
    current, body = None, []
    for line in lines:
        if line.startswith("#"):
            if current is not None:
                out.append((current, "\n".join(body)))
                current, body = None, []
            if heading.match(line):
                current = line
                continue
        if current is not None:
            body.append(line)
    if current is not None:
        out.append((current, "\n".join(body)))
    return out


def cost_labels_in(body: str) -> set[str]:
    match = re.search(r"\*\*Cost:\*\*(.*)", body)
    return set(re.findall(r"`([a-z-]+)`", match.group(1))) if match else set()


def check_labels() -> list[str]:
    errors: list[str] = []
    for readme in sorted((ROOT / "modules").glob("*/README.md")):
        if readme.parent.name.startswith("_"):
            continue
        for title, body in blocks(read(readme), re.compile(r"^###\s+Task\b")):
            if not cost_labels_in(body) & COST_LABELS:
                errors.append(f"{rel(readme)}: '{title.strip('# ')}' has no **Cost:** line with a known label {sorted(COST_LABELS)}")
    for challenges in sorted((ROOT / "modules").glob("*/CHALLENGES.md")):
        if challenges.parent.name.startswith("_"):
            continue
        found = blocks(read(challenges), re.compile(r"^##\s+C\d{2}\.\d+"))
        if not found:
            errors.append(f"{rel(challenges)}: no challenges found (headings must look like '## C02.1 Title')")
        for title, body in found:
            name = title.strip("# ")
            if not cost_labels_in(body) & COST_LABELS:
                errors.append(f"{rel(challenges)}: '{name}' has no **Cost:** line with a known label")
            diff = re.search(r"\*\*Difficulty:\*\*\s*`?([a-z]+)`?", body)
            if not diff or diff.group(1) not in DIFFICULTIES:
                errors.append(f"{rel(challenges)}: '{name}' needs **Difficulty:** starter, intermediate or advanced")
            level = re.search(r"\*\*Level:\*\*\s*`?([a-z]+)`?", body)
            if not level or level.group(1) not in LEVELS:
                errors.append(f"{rel(challenges)}: '{name}' needs **Level:** architect, senior or principal")
            if "**Done when:**" not in body:
                errors.append(f"{rel(challenges)}: '{name}' needs a **Done when:** line")
    return errors


def check_secrets() -> list[str]:
    errors = []
    for path in text_files(ROOT):
        if path.name == "check_repo.py":
            continue
        for number, line in enumerate(read(path).splitlines(), start=1):
            for pattern, what in SECRET_PATTERNS:
                if pattern.search(line):
                    errors.append(f"{rel(path)}:{number}: looks like a {what}. Remove it and rotate it if it is real.")
    return errors


def check_env_urls() -> list[str]:
    errors = []
    for path in text_files(ROOT / "src"):
        for number, line in enumerate(read(path).splitlines(), start=1):
            if ENV_URL.search(line):
                errors.append(f"{rel(path)}:{number}: environment URL in src/. Use an environment variable (ADR 0006).")
    return errors


def check_style() -> list[str]:
    errors = []
    for path in text_files(ROOT):
        if path.suffix.lower() == ".md":
            for number, line in enumerate(read(path).splitlines(), start=1):
                if EM_DASH in line:
                    errors.append(f"{rel(path)}:{number}: em dash found. Use a comma, colon or full stop instead.")
    return errors


def check_solutions() -> list[str]:
    errors = []
    for solution in sorted((ROOT / "src" / "solutions").glob("*/")):
        bots = {p.name for p in solution.glob("bots/*")}
        folders = sorted(p for p in solution.glob("botcomponents/*") if p.is_dir())
        names = {p.name for p in folders}
        for folder in folders:
            meta, data = read(folder / "botcomponent.xml"), folder / "data"
            schema = re.search(r'<botcomponent schemaname="([^"]+)"', meta)
            if not schema or schema.group(1) != folder.name:
                errors.append(f"{rel(folder)}: the schema name in botcomponent.xml is not the folder name")
            parent = re.search(r"<parentbotid>\s*<schemaname>([^<]+)</schemaname>", meta)
            if not parent or parent.group(1) not in bots:
                errors.append(f"{rel(folder)}: parentbotid is not an agent in this solution")
            if not data.is_file():
                errors.append(f"{rel(folder)}: the data file is missing")
                continue
            for target in re.findall(r"^\s*dialog:\s*(\S+)", read(data), re.MULTILINE):
                if target not in names:
                    errors.append(f"{rel(data)}: links to '{target}', which does not exist")
    return errors


CHECKS = {
    "labels": check_labels,
    "secrets": check_secrets,
    "env-urls": check_env_urls,
    "style": check_style,
    "solutions": check_solutions,
}


def main(argv: list[str]) -> int:
    names = argv or list(CHECKS)
    failed = False
    for name in names:
        if name not in CHECKS:
            print(f"Unknown check '{name}'. Choose from {list(CHECKS)}.")
            return 2
        errors = CHECKS[name]()
        print(f"[{'FAIL' if errors else 'ok'}] {name}" + (f" ({len(errors)} problem(s))" if errors else ""))
        for error in errors:
            print(f"    {error}")
        failed |= bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
