import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from assets import (  # noqa: E402
    Asset,
    assets_for_owner,
    find_asset,
    is_valid_tag,
    load_assets,
    normalise_tag,
)

ASSETS = load_assets()


def test_sample_data_loads_and_tags_are_valid():
    assert len(ASSETS) >= 5
    assert all(is_valid_tag(tag) for tag in ASSETS)


def test_normalise_accepts_lowercase_spaces_and_bare_digits():
    assert normalise_tag(" fhw-104233 ") == "FHW-104233"
    assert normalise_tag("104233") == "FHW-104233"


def test_invalid_tags_are_rejected():
    for bad in ["", "FHW-1", "ABC-104233", "FHW-1042334", "FHW-10423A"]:
        assert not is_valid_tag(normalise_tag(bad))


def test_find_asset_by_tag():
    asset = find_asset(ASSETS, "fhw-104233")
    assert asset is not None
    assert asset.device_type == "Rugged tablet"


def test_unknown_tag_returns_none():
    assert find_asset(ASSETS, "FHW-999999") is None


def test_warranty_is_three_years_from_purchase():
    asset = ASSETS["FHW-104233"]  # bought 2024-03-12
    assert asset.warranty_end() == date(2027, 3, 12)
    assert asset.to_response(date(2027, 3, 12))["under_warranty"] is True
    assert asset.to_response(date(2027, 3, 13))["under_warranty"] is False


def test_leap_day_purchase_does_not_crash():
    asset = Asset("FHW-000001", "Laptop", "X", "", "North", "2024-02-29", "In use")
    assert asset.warranty_end() == date(2027, 2, 28)


def test_assets_for_owner_is_case_insensitive_and_sorted():
    found = assets_for_owner(ASSETS, "AINO.VIRTANEN@fernhollow.example")
    assert [a.asset_tag for a in found] == ["FHW-104233", "FHW-104871"]


def test_assets_for_unknown_owner_is_empty():
    assert assets_for_owner(ASSETS, "nobody@fernhollow.example") == []
