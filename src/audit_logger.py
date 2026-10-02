from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import json
from typing import Dict, Any


def append_audit_record(record: Dict[str, Any], log_path: str | Path) -> None:
    """Append one prediction decision as JSON Lines."""
    path = Path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = dict(record)
    payload.setdefault("timestamp_utc", datetime.now(timezone.utc).isoformat())
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=False) + "\n")
