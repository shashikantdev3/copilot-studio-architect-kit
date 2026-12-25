"""The website hook sends links to files outside the site to GitHub, and leaves all other links alone."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts"))

from site_links import GITHUB, rewrite

SITE = {"index.md", "SECURITY.md", "docs/glossary.md", "modules/14-alm/README.md"}
PAGE = "modules/14-alm/README.md"


def test_a_file_outside_the_site_goes_to_github():
    assert rewrite("[x](../../scripts/check_repo.py)", PAGE, SITE) == f"[x]({GITHUB}/blob/main/scripts/check_repo.py)"
    assert rewrite("[x](../../src/data/)", PAGE, SITE) == f"[x]({GITHUB}/tree/main/src/data)"


def test_the_readme_is_the_home_page():
    assert rewrite("[x](../../README.md#labels)", PAGE, SITE) == "[x](../../index.md#labels)"
    assert rewrite("[x](README.md#labels)", "COSTS-AND-LICENCES.md", SITE) == "[x](index.md#labels)"


def test_other_links_do_not_change():
    for link in ("[x](../../docs/glossary.md#adr)", "[x](#section)", "[x](https://example.com/a.md)", "[x](../../no-such-file.md)"):
        assert rewrite(link, PAGE, SITE) == link
