"""MkDocs hook: links from a page to a file that is not on the website go to GitHub instead.

The site holds README, costs, contributing, security, docs, modules and eval (see .github/workflows/docs.yml).
Links to scripts/ or src/ work on GitHub, but would be dead on the site. MkDocs calls on_page_markdown for each page.
"""

import posixpath
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GITHUB = "https://github.com/shashikantdev3/copilot-studio-architect-kit"
LINK = re.compile(r"\]\((?!https?:|mailto:|#|/)([^)#\s]+)(#[^)\s]*)?\)")


def rewrite(markdown: str, page_path: str, on_site: set[str]) -> str:
    """page_path and on_site use the names on the site, where README.md at the top is index.md."""

    def replace(match: re.Match) -> str:
        target = posixpath.normpath(posixpath.join(posixpath.dirname(page_path), match[1]))
        anchor = match[2] or ""
        if target == "README.md":
            return f"]({posixpath.relpath('index.md', posixpath.dirname(page_path) or '.')}{anchor})"
        if target in on_site or target.startswith("..") or not (ROOT / target).exists():
            return match[0]
        kind = "tree" if (ROOT / target).is_dir() else "blob"
        return f"]({GITHUB}/{kind}/main/{target}{anchor})"

    return LINK.sub(replace, markdown)


def on_page_markdown(markdown, page, config, files, **_):
    return rewrite(markdown, page.file.src_uri, {f.src_uri for f in files})
