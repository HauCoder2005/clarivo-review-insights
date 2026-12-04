"""Đọc dữ liệu Tiki do crawler sinh ra (storage/tiki/*.jsonl) và làm sạch về UnifiedReview.

Lưu ý: file gốc có thể chứa dòng trùng (khi nhiều tiến trình crawler cùng ghi);
các hàm load_* mặc định bỏ trùng theo id, không sửa file gốc.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from clarivo.config import get_path
from clarivo.schemas import UNIFIED_COLUMNS
from clarivo.text.normalize import EMAIL_RE, PHONE_RE, PII_TOKEN, URL_RE

MIN_WORDS = 3
MAX_WORDS = 250  # giống ngưỡng độ dài của UIT-ViSFD


def load_tiki_reviews(path: Path | None = None, dedupe: bool = True) -> pd.DataFrame:
    df = pd.read_json(path or get_path("tiki.reviews"), lines=True, dtype={"review_id": str, "product_id": str})
    if dedupe:
        df = df.drop_duplicates("review_id", keep="first")
    df["created_at"] = pd.to_datetime(df["created_at"], utc=True, errors="coerce")
    df["content"] = df["content"].fillna("").astype(str)
    df["n_words"] = df["content"].str.split().str.len()
    return df.reset_index(drop=True)


def load_tiki_products(path: Path | None = None, dedupe: bool = True) -> pd.DataFrame:
    df = pd.read_json(path or get_path("tiki.products"), lines=True, dtype={"product_id": str, "category_id": str, "spid": str})
    if dedupe:
        df = df.drop_duplicates("product_id", keep="first")
    return df.reset_index(drop=True)


def load_categories(path: Path | None = None) -> dict[str, str]:
    data = json.loads(Path(path or get_path("tiki.categories")).read_text(encoding="utf-8-sig"))
    return {str(c["id"]): c["name"] for c in data}


def load_tiki_joined() -> pd.DataFrame:
    """Review kèm thông tin sản phẩm (tên, thương hiệu, danh mục, giá)."""
    reviews = load_tiki_reviews()
    products = load_tiki_products()[["product_id", "name", "brand", "category_id", "price", "rating_average"]]
    df = reviews.merge(products.rename(columns={"name": "product_name"}), on="product_id", how="left")
    names = load_categories()
    df["category_name"] = df["category_id"].map(names)
    return df


def raw_line_counts() -> dict[str, int]:
    """Số dòng trong file gốc (chưa bỏ trùng), để đối chiếu."""
    out = {}
    for key in ("tiki.reviews", "tiki.products"):
        with open(get_path(key), encoding="utf-8") as fh:
            out[key] = sum(1 for _ in fh)
    return out


def scrub_pii(text: str) -> str:
    text = EMAIL_RE.sub(PII_TOKEN, text)
    text = PHONE_RE.sub(PII_TOKEN, text)
    return URL_RE.sub(" ", text).strip()


def clean_reviews(df: pd.DataFrame, min_words: int = MIN_WORDS, max_words: int = MAX_WORDS) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Lọc rỗng, quá ngắn, quá dài, trùng nội dung; che PII. Trả về (df_sạch, bảng thống kê số dòng bị loại)."""
    steps = [("ban đầu", len(df))]
    df = df[df["content"].str.strip() != ""]
    steps.append(("bỏ review rỗng", len(df)))
    df = df[df["n_words"] >= min_words]
    steps.append((f"bỏ < {min_words} từ", len(df)))
    df = df[df["n_words"] <= max_words]
    steps.append((f"bỏ > {max_words} từ", len(df)))
    df = df.assign(content=df["content"].map(scrub_pii))
    key = df["content"].str.lower().str.replace(r"\s+", " ", regex=True).str.strip()
    df = df[~key.duplicated(keep="first")]
    steps.append(("bỏ trùng nội dung", len(df)))
    report = pd.DataFrame(steps, columns=["bước", "còn lại"])
    report["bị loại"] = (-report["còn lại"].diff()).fillna(0).astype(int)
    return df.reset_index(drop=True), report


def to_unified(df: pd.DataFrame) -> pd.DataFrame:
    """Chuyển review Tiki (đã join sản phẩm) sang các cột của UnifiedReview. Không giữ tên người viết."""
    out = pd.DataFrame(
        {
            "review_id": "tiki:" + df["review_id"].astype(str),
            "source": "tiki",
            "text": df["content"],
            "rating": df["rating"].astype("Int64"),
            "created_at": df["created_at"].dt.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "product_id": df["product_id"],
            "product_name": df.get("product_name"),
            "brand": df.get("brand"),
            "category_id": df.get("category_id"),
            "split": None,
        }
    )
    return out[UNIFIED_COLUMNS]
