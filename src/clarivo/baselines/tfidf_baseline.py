"""Baseline TF-IDF + Logistic Regression, 2 bước cho mỗi khía cạnh:
(1) câu có nhắc khía cạnh không (none vs khác), (2) nếu có thì polarity nào.
"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_recall_fscore_support

from clarivo.aspects import ASPECT_ORDER, NONE_LABEL
from clarivo.config import SEED


@dataclass
class AspectModel:
    detector: LogisticRegression
    classifier: LogisticRegression | None
    only_polarity: str | None  # khi tập train chỉ có 1 cực


def _vectorizer() -> TfidfVectorizer:
    return TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=50000, sublinear_tf=True)


def train(train_df: pd.DataFrame, text_col: str = "text"):
    vec = _vectorizer()
    X = vec.fit_transform(train_df[text_col])
    models: dict[str, AspectModel] = {}
    for aspect in ASPECT_ORDER:
        y = train_df[aspect.value]
        mentioned = (y != NONE_LABEL).astype(int)
        det = LogisticRegression(max_iter=2000, class_weight="balanced", random_state=SEED).fit(X, mentioned)
        pos = y[y != NONE_LABEL]
        if pos.nunique() >= 2:
            clf = LogisticRegression(max_iter=2000, class_weight="balanced", random_state=SEED).fit(X[(y != NONE_LABEL).values], pos)
            models[aspect.value] = AspectModel(det, clf, None)
        else:
            models[aspect.value] = AspectModel(det, None, pos.iloc[0] if len(pos) else None)
    return vec, models


def predict(vec, models, df: pd.DataFrame, text_col: str = "text") -> pd.DataFrame:
    X = vec.transform(df[text_col])
    out = pd.DataFrame({"comment_id": df["comment_id"].values})
    for aspect, m in models.items():
        mentioned = m.detector.predict(X).astype(bool)
        pred = pd.Series(NONE_LABEL, index=range(X.shape[0]), dtype=object)
        if mentioned.any():
            pred[mentioned] = m.classifier.predict(X[mentioned]) if m.classifier is not None else m.only_polarity
        out[aspect] = pred.values
    return out


def evaluate(gold: pd.DataFrame, pred: pd.DataFrame) -> pd.DataFrame:
    """Mỗi khía cạnh: P/R/F1 (macro trên 3 cực, bỏ 'none') cho bài toán đầy đủ, và F1 phát hiện khía cạnh."""
    rows = []
    for aspect in ASPECT_ORDER:
        a = aspect.value
        g, p = gold[a].values, pred[a].values
        labels = [l for l in ("positive", "neutral", "negative") if l in set(g) | set(p)]
        prec, rec, f1, _ = precision_recall_fscore_support(g, p, labels=labels, average="macro", zero_division=0)
        det_f1 = f1_score(g != NONE_LABEL, p != NONE_LABEL, zero_division=0)
        rows.append({"aspect": a, "support": int((g != NONE_LABEL).sum()), "detect_f1": det_f1, "precision": prec, "recall": rec, "f1": f1})
    report = pd.DataFrame(rows)
    macro = {"aspect": "MACRO", "support": int(report["support"].sum()), **report[["detect_f1", "precision", "recall", "f1"]].mean().to_dict()}
    return pd.concat([report, pd.DataFrame([macro])], ignore_index=True)
