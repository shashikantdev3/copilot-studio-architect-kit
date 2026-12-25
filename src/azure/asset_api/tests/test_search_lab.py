"""The search documents and the module 11 lab. The numbers here are the ones the page tells the reader."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts"))

import search_lab
from index_knowledge import INDEX_FIELDS, KNOWLEDGE_DIR, build_documents


def test_documents_fit_the_index_and_point_to_real_files():
    docs = build_documents()
    assert len({d["id"] for d in docs}) == len(docs) == 37
    for doc in docs:
        assert set(doc) == {field["name"] for field in INDEX_FIELDS}
        assert doc["url"].startswith("https://") and doc["url"].endswith(doc["source"])
        assert (KNOWLEDGE_DIR / doc["source"]).is_file()


def test_sections_beat_whole_files(capsys):
    search_lab.main(["score"])
    assert "29 of 29 (100%)" in capsys.readouterr().out
    search_lab.main(["score", "--chunk", "file"])
    assert "28 of 29 (97%)" in capsys.readouterr().out
    search_lab.main(["score", "--top", "1"])
    assert "24 of 29 (83%)" in capsys.readouterr().out


def test_keyword_search_does_not_know_that_holiday_means_leave():
    docs = build_documents()
    assert "hr-leave-policy.md" not in {d["source"] for _, d in search_lab.search("Can I take my holiday later?", docs)}
    best = search_lab.search("Can I carry leave into next year?", docs)[0][1]
    assert best["source"] == "hr-leave-policy.md"


def test_no_common_word_finds_nothing(capsys):
    search_lab.main(["ask", "zzz qqq"])
    assert "Nothing found" in capsys.readouterr().out
