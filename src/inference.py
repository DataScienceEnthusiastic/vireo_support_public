from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

import joblib


def load_model(model_path: str | Path):
    """Load a saved sklearn text-classification pipeline."""
    path = Path(model_path)
    if not path.exists():
        raise FileNotFoundError(f"Model file not found: {path}")
    return joblib.load(path)


def predict_ticket(model: Any, message: str) -> Dict[str, Any]:
    """Predict category and expose the top-class confidence signal."""
    text = "" if message is None else str(message)
    prediction = model.predict([text])[0]
    result: Dict[str, Any] = {
        "category": str(prediction),
        "confidence": None,
    }
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba([text])[0]
        result["confidence"] = float(max(probabilities))
    return result
