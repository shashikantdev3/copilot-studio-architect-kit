"""Create the policy index in Azure AI Search and upload the knowledge files.

Run by the azd postprovision hook. It reads AZURE_SEARCH_ENDPOINT and AZURE_SEARCH_INDEX from
the azd environment and signs in with your azd login (no keys).

Each Markdown file in src/knowledge is split into one search document per "## " section,
so answers can cite a section, not a whole file. Keyword search only: no vectors, no model,
so it works on the free tier.

A new role assignment can take several minutes to work, so the script waits and tries again when
the service answers 401 or 403.

Usage: python scripts/index_knowledge.py [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

API_VERSION = "2024-07-01"
ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE_DIR = ROOT / "src" / "knowledge"
SOURCE_URL = "https://github.com/shashikantdev3/copilot-studio-architect-kit/blob/main/src/knowledge/"
WAIT_SECONDS = 30
MAX_TRIES = 21  # about 10 minutes

INDEX_FIELDS = [
    {"name": "id", "type": "Edm.String", "key": True, "filterable": True},
    {"name": "title", "type": "Edm.String", "searchable": True},
    {"name": "section", "type": "Edm.String", "searchable": True},
    {"name": "category", "type": "Edm.String", "filterable": True, "facetable": True},
    {"name": "content", "type": "Edm.String", "searchable": True},
    {"name": "source", "type": "Edm.String", "filterable": True},
    {"name": "url", "type": "Edm.String"},  # Copilot Studio shows a field with a full URL as the citation
]


def azd_env() -> dict[str, str]:
    """Values from `azd env get-values`, falling back to the process environment."""
    values = dict(os.environ)
    try:
        out = subprocess.run(["azd", "env", "get-values"], capture_output=True, text=True, check=True).stdout
        for line in out.splitlines():
            if "=" in line:
                key, _, value = line.partition("=")
                values.setdefault(key.strip(), value.strip().strip('"'))
    except (OSError, subprocess.CalledProcessError):
        pass
    return values


def split_sections(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    title_match = re.search(r"^# (.+)$", text, re.MULTILINE)
    title = title_match.group(1).strip() if title_match else path.stem
    category = path.stem.split("-")[0]  # hr, it, procurement, company
    parts = re.split(r"^## ", text, flags=re.MULTILINE)
    docs = []
    for i, part in enumerate(parts[1:], start=1):
        heading, _, body = part.partition("\n")
        docs.append(
            {
                "id": f"{path.stem}-{i:02d}",
                "title": title,
                "section": heading.strip(),
                "category": category,
                "content": f"{heading.strip()}\n{body.strip()}",
                "source": path.name,
                "url": SOURCE_URL + path.name,
            }
        )
    return docs


def build_documents(folder: Path = KNOWLEDGE_DIR) -> list[dict]:
    docs: list[dict] = []
    for path in sorted(folder.glob("*.md")):
        if path.name.lower() == "readme.md":
            continue
        docs.extend(split_sections(path))
    return docs


def request(method: str, url: str, token: str, body: dict | None = None) -> dict:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read()
        return json.loads(raw) if raw else {}


def request_with_retry(method: str, url: str, token: str, body: dict | None = None) -> dict:
    """Like request, but waits while a new role assignment or a new service becomes ready."""
    for attempt in range(1, MAX_TRIES + 1):
        try:
            return request(method, url, token, body)
        except urllib.error.URLError as err:
            code = err.code if isinstance(err, urllib.error.HTTPError) else None
            if attempt == MAX_TRIES or code not in (None, 401, 403, 503):
                raise
            reason = f"Search returned {code}" if code else f"Search is not reachable yet ({err.reason})"
            print(f"{reason}. New permissions can take a few minutes. "
                  f"Trying again in {WAIT_SECONDS} seconds ({attempt} of {MAX_TRIES - 1}).", flush=True)
            time.sleep(WAIT_SECONDS)
    raise AssertionError("unreachable")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="Print documents, do not call Azure")
    args = parser.parse_args()

    docs = build_documents()
    if args.dry_run:
        print(json.dumps(docs[:2], indent=2))
        print(f"{len(docs)} documents from {KNOWLEDGE_DIR}")
        return 0

    env = azd_env()
    endpoint = env.get("AZURE_SEARCH_ENDPOINT")
    index = env.get("AZURE_SEARCH_INDEX", "fernhollow-policies")
    if not endpoint:
        print("AZURE_SEARCH_ENDPOINT is not set. Run azd provision first.", file=sys.stderr)
        return 1

    # Imported late so --dry-run needs no packages.
    from azure.identity import AzureDeveloperCliCredential

    token = AzureDeveloperCliCredential().get_token("https://search.azure.com/.default").token
    base = endpoint.rstrip("/")
    try:
        request_with_retry("PUT", f"{base}/indexes/{index}?api-version={API_VERSION}", token,
                {"name": index, "fields": INDEX_FIELDS})
        actions = [{"@search.action": "mergeOrUpload", **d} for d in docs]
        result = request_with_retry(
            "POST", f"{base}/indexes/{index}/docs/index?api-version={API_VERSION}", token, {"value": actions})
    except urllib.error.HTTPError as err:
        print(f"Search returned {err.code}: {err.read().decode('utf-8', 'replace')}", file=sys.stderr)
        print("Your account needs Search Service Contributor and Search Index Data Contributor on the service, and "
              "the service must allow role-based access. Then run: azd hooks run postprovision",
              file=sys.stderr)
        return 1
    except urllib.error.URLError as err:
        print(f"Could not reach {endpoint}: {err.reason}", file=sys.stderr)
        return 1

    failed = [r for r in result.get("value", []) if not r.get("status")]
    print(f"Indexed {len(docs) - len(failed)} of {len(docs)} sections into '{index}'.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
