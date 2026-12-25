"""Vendor catalogue logic for the Fernhollow MCP server.

Kept free of Azure Functions and MCP code so it can be unit tested on any machine.
All data is fictional. It is a copy of src/data/vendors.csv, and a test keeps the two equal.
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

VENDOR_CODE_PATTERN = re.compile(r"^V-\d{3}$")
DATA_FILE = Path(__file__).with_name("sample_vendors.json")


@dataclass(frozen=True)
class Vendor:
    vendor_code: str
    category: str
    approved: bool
    safety_critical: bool

    def next_step(self) -> str:
        """What a buyer does next. Follows src/knowledge/procurement-purchasing-policy.md."""
        if self.approved and self.safety_critical:
            return "Approved. Get a certificate of conformity from the vendor before the item is used."
        if self.approved:
            return "Approved. You can raise a procurement request with this vendor."
        if self.safety_critical:
            return "Not approved. Safety-critical items must come from an approved vendor only, whatever the value."
        return "Not approved. Use an approved vendor, or raise a procurement request to have this one checked."

    def to_response(self) -> dict:
        return {**asdict(self), "next_step": self.next_step()}


def normalise_code(raw: str) -> str:
    """Turn inputs such as "v-6", " V-006 " or "6" into "V-006"."""
    digits = re.fullmatch(r"(?:V-?)?(\d{1,3})", raw.strip().upper())
    return f"V-{int(digits.group(1)):03d}" if digits else raw.strip().upper()


def load_vendors(path: Path = DATA_FILE) -> dict[str, Vendor]:
    rows = json.loads(path.read_text(encoding="utf-8"))
    return {row["vendor_code"]: Vendor(**row) for row in rows}


def categories(vendors: dict[str, Vendor]) -> list[str]:
    return sorted({v.category for v in vendors.values()})


def approved_in_category(vendors: dict[str, Vendor], text: str) -> tuple[list[str], list[Vendor]]:
    """Return the categories that contain the text, and the approved vendors in them."""
    wanted = text.strip().lower()
    matches = [c for c in categories(vendors) if wanted and wanted in c.lower()]
    found = [v for v in vendors.values() if v.category in matches and v.approved]
    return matches, sorted(found, key=lambda v: v.vendor_code)
