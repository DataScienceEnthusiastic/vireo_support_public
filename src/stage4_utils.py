"""Small reusable helpers for Stage 4 experiments."""

from pathlib import Path
import json
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC

def normalize_label(series: pd.Series) -> pd.Series:
    return series.fillna("Other / General").replace({"Other": "Other / General"})

def build_candidate(name: str):
    if name == "word_tfidf_logistic_v1":
        return Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=60000, sublinear_tf=True)),
            ("clf", LogisticRegression(C=2.0, class_weight="balanced", max_iter=1000, random_state=42)),
        ])
    if name == "char_wb_tfidf_logistic_v2":
        return Pipeline([
            ("tfidf", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=2, max_features=30000, sublinear_tf=True)),
            ("clf", LogisticRegression(C=2.0, class_weight="balanced", max_iter=500, random_state=42)),
        ])
    if name == "word_tfidf_linearsvc_v3":
        return Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=60000, sublinear_tf=True)),
            ("clf", LinearSVC(C=1.0, class_weight="balanced", random_state=42)),
        ])
    raise ValueError(f"Unknown candidate: {name}")

def load_json(path: Path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
