from __future__ import annotations

from typing import Tuple


def route_decision(category: str, confidence: float | None, config: dict) -> Tuple[str, str]:
    """Return decision and reason using configured human-in-the-loop safeguards."""
    mandatory = set(config.get("mandatory_human_review_categories", []))
    if category in mandatory:
        return "human_review", "mandatory_review_category"
    if not config.get("auto_route_enabled", False):
        return "human_review", "assist_only_mode"
    threshold = float(config.get("selected_threshold", config.get("default_threshold", 0.90)))
    if confidence is None or confidence < threshold:
        return "human_review", "low_confidence"
    return "auto_route", "confidence_above_threshold"
