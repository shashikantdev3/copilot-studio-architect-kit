"""Asset lookup logic for the Fernhollow asset API.

Kept free of Azure Functions imports so it can be unit tested on any machine.
All data is fictional.
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path

ASSET_TAG_PATTERN = re.compile(r"^FHW-\d{6}$")
WARRANTY_YEARS = 3  # see src/knowledge/it-devices-and-access-policy.md
DATA_FILE = Path(__file__).with_name("sample_assets.json")


@dataclass(frozen=True)
class Asset:
    asset_tag: str
    device_type: str
    model: str
    owner_email: str
    region: str
    purchase_date: str  # ISO date
    status: str

    def warranty_end(self) -> date:
        bought = date.fromisoformat(self.purchase_date)
        try:
            return bought.replace(year=bought.year + WARRANTY_YEARS)
        except ValueError:  # bought on 29 February
            return bought.replace(year=bought.year + WARRANTY_YEARS, day=28)

    def to_response(self, today: date) -> dict:
        body = asdict(self)
        end = self.warranty_end()
        body["warranty_end"] = end.isoformat()
        body["under_warranty"] = today <= end
        return body


def normalise_tag(raw: str) -> str:
    """Turn inputs such as "fhw-104233", " FHW-104233 " or "104233" into "FHW-104233"."""
    tag = raw.strip().upper()
    if tag.isdigit() and len(tag) == 6:
        tag = f"FHW-{tag}"
    return tag


def is_valid_tag(tag: str) -> bool:
    return bool(ASSET_TAG_PATTERN.match(tag))


def load_assets(path: Path = DATA_FILE) -> dict[str, Asset]:
    rows = json.loads(path.read_text(encoding="utf-8"))
    return {row["asset_tag"]: Asset(**row) for row in rows}


def find_asset(assets: dict[str, Asset], raw_tag: str) -> Asset | None:
    return assets.get(normalise_tag(raw_tag))


def assets_for_owner(assets: dict[str, Asset], owner_email: str) -> list[Asset]:
    wanted = owner_email.strip().lower()
    return sorted(
        (a for a in assets.values() if a.owner_email.lower() == wanted),
        key=lambda a: a.asset_tag,
    )
