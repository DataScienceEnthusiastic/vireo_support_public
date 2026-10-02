"""Reusable Stage 3 text-classification utilities."""

import re
import numpy as np


def clean_text(text):
    """Light normalization without deleting domain words."""
    if text is None:
        return ""
    text = str(text).lower()
    text = re.sub(r"\s+", " ", text).strip()
    return text


def normalize_label(label):
    """Map the legacy raw 'Other' label to the v1 taxonomy name."""
    if label == "Other":
        return "Other / General"
    return label


def prediction_confidence(probabilities):
    """Return max class probability for a single prediction row."""
    if probabilities is None or len(probabilities) == 0:
        return np.nan
    return float(np.max(probabilities))
