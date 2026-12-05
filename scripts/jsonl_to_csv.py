"""Chuyển file JSONL (mỗi dòng một JSON) sang CSV.

Ví dụ:
    python scripts/jsonl_to_csv.py storage/tiki/reviews.jsonl
    python scripts/jsonl_to_csv.py storage/tiki/*.jsonl --out-dir storage/processed/csv
    python scripts/jsonl_to_csv.py storage/tiki/reviews.jsonl --drop created_by.name created_by.avatar_url

- Object lồng nhau được làm phẳng: {"created_by": {"id": 1}} -> cột "created_by.id".
- List được giữ nguyên dạng chuỗi JSON trong một ô.
- Cột = hợp của mọi key trong file, theo thứ tự xuất hiện đầu tiên.
- Ghi UTF-8 có BOM để Excel đọc đúng tiếng Việt.
- Dòng JSON hỏng bị bỏ qua và được đếm, không làm dừng chương trình.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path


def flatten(obj: dict, prefix: str = "", sep: str = ".") -> dict:
    out = {}
    for key, value in obj.items():
        name = f"{prefix}{sep}{key}" if prefix else str(key)
        if isinstance(value, dict):
            if value:
                out.update(flatten(value, name, sep))
            else:
                out[name] = ""
        elif isinstance(value, list):
            out[name] = json.dumps(value, ensure_ascii=False)
        elif value is None:
            out[name] = ""
        else:
            out[name] = value
    return out


def iter_records(path: Path, sep: str):
    """Trả về (số dòng, record đã làm phẳng hoặc None nếu dòng hỏng)."""
    with path.open("r", encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                yield lineno, None
                continue
            if not isinstance(obj, dict):
                obj = {"value": obj}
            yield lineno, flatten(obj, sep=sep)


def convert(src: Path, dst: Path, drop: set[str], sep: str) -> None:
    # Lượt 1: gom tên cột (không giữ dữ liệu trong RAM).
    columns: dict[str, None] = {}
    bad_lines: list[int] = []
    for lineno, rec in iter_records(src, sep):
        if rec is None:
            bad_lines.append(lineno)
            continue
        for k in rec:
            if k not in drop and not any(k.startswith(d + sep) for d in drop):
                columns.setdefault(k, None)

    # Lượt 2: ghi CSV.
    dst.parent.mkdir(parents=True, exist_ok=True)
    rows = 0
    with dst.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(columns), extrasaction="ignore")
        writer.writeheader()
        for _, rec in iter_records(src, sep):
            if rec is not None:
                writer.writerow(rec)
                rows += 1

    print(f"[OK] {src} -> {dst}: {rows:,} dòng, {len(columns)} cột")
    if bad_lines:
        preview = ", ".join(map(str, bad_lines[:10]))
        more = " ..." if len(bad_lines) > 10 else ""
        print(f"     bỏ qua {len(bad_lines)} dòng JSON hỏng (dòng {preview}{more})")


def main() -> int:
    p = argparse.ArgumentParser(description="Chuyển JSONL sang CSV.")
    p.add_argument("inputs", nargs="+", type=Path, help="Một hoặc nhiều file .jsonl")
    p.add_argument("--out-dir", type=Path, default=None,
                   help="Thư mục xuất (mặc định: cạnh file gốc)")
    p.add_argument("--drop", nargs="*", default=[],
                   help="Cột cần bỏ, ví dụ created_by.name (bỏ cả cột con)")
    p.add_argument("--sep", default=".", help="Ký tự nối khi làm phẳng (mặc định '.')")
    args = p.parse_args()

    drop = set(args.drop)
    failed = 0
    for src in args.inputs:
        if not src.is_file():
            print(f"[SKIP] Không tìm thấy {src}", file=sys.stderr)
            failed += 1
            continue
        out_dir = args.out_dir or src.parent
        convert(src, out_dir / f"{src.stem}.csv", drop, args.sep)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())