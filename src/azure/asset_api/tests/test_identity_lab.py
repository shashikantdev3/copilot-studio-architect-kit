"""The module 09 lab must show what the page says it shows."""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(ROOT / "scripts")]

import identity_lab


def test_shared_key_returns_the_devices_of_another_person(capsys):
    assert identity_lab.main(["key", "--user", "daniel.kowal", "--ask-for", "malik.osei"]) == 0
    out = capsys.readouterr().out
    assert "FHW-110402" in out and "another person's data" in out


def test_token_returns_only_the_users_own_devices(capsys):
    assert identity_lab.main(["token", "--user", "daniel.kowal", "--ask-for", "malik.osei"]) == 0
    out = capsys.readouterr().out
    assert "FHW-110402" not in out and "of daniel.kowal@" in out


@pytest.mark.parametrize(
    ("extra", "reason"),
    [
        (["--change-user-to", "malik.osei"], "signature"),
        (["--meant-for", "another-api"], "another-api"),
        (["--minutes-old", "90"], "too old"),
    ],
)
def test_bad_tokens_are_refused(extra, reason, capsys):
    assert identity_lab.main(["token", "--user", "daniel.kowal", *extra]) == 1
    out = capsys.readouterr().out
    assert "401" in out and reason in out and "API returns" not in out
