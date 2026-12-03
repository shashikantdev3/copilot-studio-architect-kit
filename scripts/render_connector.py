"""Write a copy of the Fernhollow asset connector with your Function host filled in.

The connector in src/connectors/fernhollow-assets has a placeholder host, so no environment
detail is ever committed. This script writes a ready-to-import copy to out/connector/
(out/ is git-ignored). Import that copy in the maker portal (module 04, task 5).

The host comes from, in order:
  1. --base-url https://func-xxxx.azurewebsites.net/api
  2. ASSET_API_BASE_URL from `azd env get-values` (after `azd up`)

Usage: python scripts/render_connector.py [--base-url URL]
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src" / "connectors" / "fernhollow-assets"
TARGET = ROOT / "out" / "connector"
PLACEHOLDER = "REPLACE-WITH-FUNCTION-HOST.azurewebsites.net"


def base_url_from_azd() -> str:
    try:
        result = subprocess.run(
            ["azd", "env", "get-value", "ASSET_API_BASE_URL"],
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError:
        return ""
    return result.stdout.strip() if result.returncode == 0 else ""


def render(definition: dict, base_url: str) -> dict:
    """Return the definition with host and basePath taken from base_url."""
    parsed = urlparse(base_url)
    if parsed.scheme != "https" or not parsed.netloc:
        raise ValueError(f"Expected an https URL such as https://func-xxxx.azurewebsites.net/api, got '{base_url}'")
    rendered = dict(definition)
    rendered["host"] = parsed.netloc
    rendered["basePath"] = parsed.path.rstrip("/") or "/"
    return rendered


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base-url", help="The asset API base URL, ending in /api")
    args = parser.parse_args(argv)

    base_url = args.base_url or base_url_from_azd()
    if not base_url:
        print("No base URL. Run `azd up` first, or pass --base-url https://<your function host>/api")
        return 1

    definition = json.loads((SOURCE / "apiDefinition.swagger.json").read_text(encoding="utf-8"))
    if definition.get("host") != PLACEHOLDER:
        print(f"Warning: the source host is not the placeholder ({definition.get('host')}). Was it edited by hand?")
    try:
        rendered = render(definition, base_url)
    except ValueError as error:
        print(error)
        return 1

    TARGET.mkdir(parents=True, exist_ok=True)
    (TARGET / "apiDefinition.swagger.json").write_text(json.dumps(rendered, indent=2) + "\n", encoding="utf-8")
    shutil.copyfile(SOURCE / "apiProperties.json", TARGET / "apiProperties.json")
    print(f"Wrote {TARGET.relative_to(ROOT).as_posix()}/ with host {rendered['host']}{rendered['basePath']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
