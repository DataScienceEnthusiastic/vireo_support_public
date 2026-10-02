from __future__ import annotations

from pathlib import Path
import json
from typing import Dict


def load_routing_rules(path: str | Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def route_category(category: str, channel: str, rules: dict) -> str:
    """Map predicted category + channel to a deterministic owning team."""
    category = str(category)
    channel = str(channel).lower()
    if category in rules.get("category_team", {}):
        return rules["category_team"][category]
    frontlines = rules.get("channel_frontline", {})
    if channel not in frontlines:
        raise ValueError(f"Unsupported channel: {channel}")
    return frontlines[channel]
