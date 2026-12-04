"""Parse nhãn UIT-ViSFD dạng '{BATTERY#Negative};{GENERAL#Positive};{OTHERS};'."""

from __future__ import annotations

import re
from collections import Counter

import pandas as pd

from clarivo.aspects import ASPECT_ORDER, NONE_LABEL, OTHERS_TAG, Aspect, Polarity
from clarivo.schemas import AspectLabel, sort_labels

LABEL_RE = re.compile(r"\{\s*([^}#]+?)\s*(?:#\s*([^}]+?)\s*)?\}")


def parse_label_string(label: str | None) -> tuple[list[AspectLabel], bool]:
    """Trả về (danh sách AspectLabel, có thẻ OTHERS hay không). Raise ValueError nếu gặp nhãn lạ."""
    labels: list[AspectLabel] = []
    has_others = False
    for aspect, polarity in LABEL_RE.findall(label or ""):
        if aspect.upper() == OTHERS_TAG:
            has_others = True
            continue
        labels.append(AspectLabel(Aspect.parse(aspect), Polarity.parse(polarity)))
    return sort_labels(labels), has_others


def discover_tags(labels: pd.Series) -> pd.DataFrame:
    """Đếm mọi cặp (aspect, polarity) xuất hiện trong dữ liệu gốc, không ép theo Enum."""
    counter: Counter = Counter()
    for label in labels.fillna(""):
        for aspect, polarity in LABEL_RE.findall(label):
            counter[(aspect, polarity or "")] += 1
    rows = [{"aspect": a, "polarity": p, "count": c} for (a, p), c in counter.items()]
    return pd.DataFrame(rows).sort_values(["aspect", "polarity"]).reset_index(drop=True)


def to_long(df: pd.DataFrame) -> pd.DataFrame:
    """Mỗi dòng = một (comment, aspect, polarity). Câu chỉ có OTHERS không xuất hiện."""
    rows = []
    for comment_id, split, label in df[["comment_id", "split", "label"]].itertuples(index=False):
        labels, _ = parse_label_string(label)
        for l in labels:
            rows.append({"comment_id": comment_id, "split": split, "aspect": l.aspect.value, "polarity": l.polarity.value})
    return pd.DataFrame(rows, columns=["comment_id", "split", "aspect", "polarity"])


def to_wide(df: pd.DataFrame) -> pd.DataFrame:
    """Mỗi dòng = một comment, mỗi khía cạnh một cột: none / positive / neutral / negative.

    Nếu một câu có 2 cực khác nhau cho cùng khía cạnh (hiếm), giữ cực xuất hiện đầu tiên
    theo thứ tự negative > neutral > positive và đánh dấu cột `conflict`.
    """
    priority = {Polarity.NEGATIVE: 0, Polarity.NEUTRAL: 1, Polarity.POSITIVE: 2}
    records = []
    for comment_id, split, label in df[["comment_id", "split", "label"]].itertuples(index=False):
        labels, has_others = parse_label_string(label)
        row = {"comment_id": comment_id, "split": split, "others": has_others, "conflict": False}
        row.update({a.value: NONE_LABEL for a in ASPECT_ORDER})
        chosen: dict[Aspect, Polarity] = {}
        for l in labels:
            if l.aspect in chosen and chosen[l.aspect] != l.polarity:
                row["conflict"] = True
                if priority[l.polarity] < priority[chosen[l.aspect]]:
                    chosen[l.aspect] = l.polarity
            else:
                chosen.setdefault(l.aspect, l.polarity)
        for aspect, polarity in chosen.items():
            row[aspect.value] = polarity.value
        records.append(row)
    return pd.DataFrame(records)
