"""Xuất dữ liệu sang định dạng huấn luyện và gắn nhãn."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from clarivo.aspects import ASPECT_ORDER, POLARITY_ORDER
from clarivo.schemas import AspectLabel, sort_labels

ASPECT_LIST = ", ".join(a.value for a in ASPECT_ORDER)
POLARITY_LIST = ", ".join(p.value for p in POLARITY_ORDER)

INSTRUCTION = (
    "Phân tích cảm xúc theo khía cạnh cho review sản phẩm dưới đây. "
    "Trả về một mảng JSON, mỗi phần tử có dạng {\"aspect\": ..., \"polarity\": ...}. "
    f"aspect thuộc: {ASPECT_LIST}. polarity thuộc: {POLARITY_LIST}. "
    "Nếu review không nói về khía cạnh nào trong danh sách, trả về []."
)


def labels_to_json(labels: list[AspectLabel]) -> str:
    return json.dumps([l.to_dict() for l in sort_labels(labels)], ensure_ascii=False, separators=(",", ":"))


def build_qwen_records(texts: pd.DataFrame, long_labels: pd.DataFrame, text_col: str = "text") -> list[dict]:
    """texts: có cột comment_id + text_col. long_labels: comment_id, aspect, polarity."""
    grouped = {
        cid: [AspectLabel.from_dict(r) for r in g[["aspect", "polarity"]].to_dict("records")]
        for cid, g in long_labels.groupby("comment_id")
    }
    return [
        {"id": cid, "instruction": INSTRUCTION, "input": text, "output": labels_to_json(grouped.get(cid, []))}
        for cid, text in texts[["comment_id", text_col]].itertuples(index=False)
    ]


def write_jsonl(records: list[dict], path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        for r in records:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    return path


def read_jsonl(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def build_classification(texts: pd.DataFrame, wide_labels: pd.DataFrame, text_col: str = "text") -> pd.DataFrame:
    """Bảng cho PhoBERT / baseline: comment_id, split, text, <10 cột khía cạnh>."""
    cols = ["comment_id", "split", *[a.value for a in ASPECT_ORDER]]
    df = texts[["comment_id", text_col]].rename(columns={text_col: "text"}).merge(wide_labels[cols], on="comment_id", how="inner")
    return df[["comment_id", "split", "text", *[a.value for a in ASPECT_ORDER]]]


def to_label_studio(df: pd.DataFrame, path: Path, text_col: str = "text", meta_cols: tuple[str, ...] = ()) -> Path:
    """File JSON import vào Label Studio: [{"data": {"id", "text", ...meta}}]."""
    tasks = []
    for row in df.to_dict("records"):
        data = {"id": row["review_id"], "text": row[text_col]}
        data.update({c: (None if pd.isna(row.get(c)) else str(row.get(c))) for c in meta_cols})
        tasks.append({"data": data})
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(tasks, ensure_ascii=False, indent=1), encoding="utf-8")
    return path
