"""Chuyển file Parquet sang CSV (dùng cho dữ liệu UIT-ViSFD và các file đã xử lý).

Ví dụ (chạy từ thư mục gốc repo):
    # Một file
    python scripts/parquet_to_csv.py data/uit/raw/train.parquet

    # Cả thư mục (quét cả thư mục con), xuất ra chỗ khác, giữ nguyên cấu trúc
    python scripts/parquet_to_csv.py data/uit --out-dir data/processed/csv/uit

Quy tắc:
- Không có --out-dir: file .csv nằm cạnh file .parquet.
- Có --out-dir và đầu vào là thư mục: giữ cấu trúc con, ví dụ
  data/uit/raw/train.parquet -> <out-dir>/raw/train.csv
- Cột dạng list/array/dict được ghi thành chuỗi JSON trong một ô.
- Ghi UTF-8 có BOM để Excel đọc đúng tiếng Việt.

Cần: pandas + pyarrow (pip install pandas pyarrow).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd


def _to_jsonable(value):
    if isinstance(value, np.ndarray):
        return [_to_jsonable(v) for v in value.tolist()]
    if isinstance(value, (list, tuple)):
        return [_to_jsonable(v) for v in value]
    if isinstance(value, dict):
        return {str(k): _to_jsonable(v) for k, v in value.items()}
    if isinstance(value, np.generic):
        return value.item()
    return value


def _serialize_nested(df: pd.DataFrame) -> pd.DataFrame:
    """Đổi các ô list/array/dict thành chuỗi JSON để CSV không bị méo."""
    for col in df.columns:
        if df[col].dtype != object:
            continue
        sample = df[col].dropna()
        if sample.empty:
            continue
        if sample.map(lambda v: isinstance(v, (list, tuple, dict, np.ndarray))).any():
            df[col] = df[col].map(
                lambda v: json.dumps(_to_jsonable(v), ensure_ascii=False)
                if isinstance(v, (list, tuple, dict, np.ndarray)) else v
            )
    return df


def parquet_to_csv(src: Path | str, dst: Path | str | None = None) -> Path:
    """Chuyển một file Parquet sang CSV, trả về đường dẫn file CSV."""
    src = Path(src)
    dst = Path(dst) if dst else src.with_suffix(".csv")
    df = pd.read_parquet(src)
    df = _serialize_nested(df)
    dst.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(dst, index=False, encoding="utf-8-sig")
    print(f"[OK] {src} -> {dst}: {len(df):,} dòng, {df.shape[1]} cột")
    return dst


def _collect(inputs: list[Path], out_dir: Path | None):
    """Sinh các cặp (file nguồn, file đích)."""
    for item in inputs:
        if item.is_dir():
            for src in sorted(item.rglob("*.parquet")):
                if out_dir:
                    dst = out_dir / src.relative_to(item).with_suffix(".csv")
                else:
                    dst = src.with_suffix(".csv")
                yield src, dst
        elif item.is_file() and item.suffix == ".parquet":
            dst = (out_dir / f"{item.stem}.csv") if out_dir else item.with_suffix(".csv")
            yield item, dst
        else:
            print(f"[SKIP] Không phải file .parquet hoặc thư mục: {item}", file=sys.stderr)


def main() -> int:
    p = argparse.ArgumentParser(description="Chuyển Parquet sang CSV.")
    p.add_argument("inputs", nargs="+", type=Path, help="File .parquet hoặc thư mục")
    p.add_argument("--out-dir", type=Path, default=None,
                   help="Thư mục xuất (mặc định: cạnh file gốc)")
    args = p.parse_args()

    pairs = list(_collect(args.inputs, args.out_dir))
    if not pairs:
        print("Không tìm thấy file .parquet nào.", file=sys.stderr)
        return 1

    failed = 0
    for src, dst in pairs:
        try:
            parquet_to_csv(src, dst)
        except Exception as exc:  # noqa: BLE001 - cố ý: một file lỗi không làm dừng cả lô
            print(f"[FAIL] {src}: {exc}", file=sys.stderr)
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
