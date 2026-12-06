"""Tải bộ dữ liệu UIT-ViSFD (Luc Phan et al., 2021).

Nguồn chính: Hugging Face `visolex/ViSFD` (một split, cột `type` = train/dev/test).
Dự phòng: GitHub `LuongPhan/UIT-ViSFD` (file UIT-ViSFD.zip chứa Train.csv, Dev.csv, Test.csv).
"""

from __future__ import annotations

import io
import logging
import zipfile
from pathlib import Path

import pandas as pd

HF_DATASET = "visolex/ViSFD"
GITHUB_ZIP_URL = "https://raw.githubusercontent.com/LuongPhan/UIT-ViSFD/main/UIT-ViSFD.zip"
SPLITS = ("train", "dev", "test")
COLUMNS = ["comment_id", "split", "index", "comment", "n_star", "date_time", "label"]
PAPER_COUNTS = {"train": 7786, "dev": 1112, "test": 2224}  # theo bài báo gốc, tổng 11.122

CITATION = (
    "Luc Phan, L., Huynh Pham, P., Thi-Thanh Nguyen, K., Khai Huynh, S., Thi Nguyen, T., "
    "Thanh Nguyen, L., Van Huynh, T., & Van Nguyen, K. (2021). SA2SL: From Aspect-Based "
    "Sentiment Analysis to Social Listening System for Business Intelligence. In Knowledge "
    "Science, Engineering and Management (KSEM 2021), LNCS 12816, pp. 647–658. Springer."
)

log = logging.getLogger(__name__)


def _finalize(df: pd.DataFrame, split: str) -> pd.DataFrame:
    df = df.copy()
    df["split"] = split
    df["index"] = df["index"].astype(int)
    df["comment_id"] = df["split"] + "_" + df["index"].astype(str)
    df["n_star"] = pd.to_numeric(df["n_star"], errors="coerce").astype("Int64")
    for col in ("comment", "label", "date_time"):
        df[col] = df[col].astype("string")
    return df[COLUMNS].reset_index(drop=True)


def load_from_huggingface() -> dict[str, pd.DataFrame]:
    from datasets import load_dataset

    full = load_dataset(HF_DATASET, split="train").to_pandas()
    out = {}
    for split in SPLITS:
        part = full[full["type"].str.lower() == split]
        if part.empty:
            raise ValueError(f"Không thấy split '{split}' trong cột 'type' của {HF_DATASET}")
        out[split] = _finalize(part, split)
    return out


def load_from_github() -> dict[str, pd.DataFrame]:
    import requests

    resp = requests.get(GITHUB_ZIP_URL, timeout=60)
    resp.raise_for_status()
    out = {}
    with zipfile.ZipFile(io.BytesIO(resp.content)) as zf:
        for split in SPLITS:
            with zf.open(f"{split.capitalize()}.csv") as fh:
                out[split] = _finalize(pd.read_csv(fh, encoding="utf-8"), split)
    return out


def load_uit(source: str = "auto") -> tuple[dict[str, pd.DataFrame], str]:
    """Trả về ({split: DataFrame}, tên nguồn đã dùng). source: auto | huggingface | github."""
    if source in ("auto", "huggingface"):
        try:
            return load_from_huggingface(), f"huggingface:{HF_DATASET}"
        except Exception as exc:  # mạng, thư viện, đổi schema...
            if source == "huggingface":
                raise
            log.warning("Tải từ Hugging Face lỗi (%s), chuyển sang GitHub.", exc)
    return load_from_github(), f"github:{GITHUB_ZIP_URL}"


def save_raw(splits: dict[str, pd.DataFrame], raw_dir: Path) -> list[Path]:
    raw_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for split, df in splits.items():
        path = raw_dir / f"{split}.parquet"
        df.to_parquet(path, index=False)
        paths.append(path)
    return paths


def load_raw(raw_dir: Path) -> dict[str, pd.DataFrame]:
    missing = [s for s in SPLITS if not (raw_dir / f"{s}.parquet").exists()]
    if missing:
        raise FileNotFoundError(
            f"Thiếu {missing} trong {raw_dir}. Hãy chạy data-science/notebooks/uit/01_load_and_inspect.ipynb trước."
        )
    return {s: pd.read_parquet(raw_dir / f"{s}.parquet") for s in SPLITS}


def concat_splits(splits: dict[str, pd.DataFrame]) -> pd.DataFrame:
    return pd.concat([splits[s] for s in SPLITS if s in splits], ignore_index=True)
