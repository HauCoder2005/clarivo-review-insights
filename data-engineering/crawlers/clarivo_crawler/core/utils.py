from __future__ import annotations

import hashlib
import random
import re
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path


def polite_sleep(min_s: float, max_s: float) -> None:
    """Nghỉ ngẫu nhiên giữa các request để không dồn tải lên server."""
    if max_s <= 0:
        return
    time.sleep(random.uniform(max(0.0, min_s), max_s))


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def ts_to_iso(ts: int | float | str | None) -> str | None:
    if ts in (None, "", 0):
        return None
    try:
        return datetime.fromtimestamp(int(ts), tz=timezone.utc).isoformat(timespec="seconds")
    except (TypeError, ValueError, OSError):
        return None


def clean_text(text: str | None) -> str:
    if not text:
        return ""
    return re.sub(r"\s+", " ", text).strip()


def slugify(text: str, max_len: int = 80) -> str:
    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-").lower()
    return text[:max_len].rstrip("-") or "item"


def short_hash(text: str, length: int = 8) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:length]


def read_lines(path: Path | str | None) -> list[str]:
    """Đọc file danh sách (mỗi dòng một mục), bỏ dòng trống và dòng bắt đầu bằng #."""
    if not path:
        return []
    path = Path(path)
    if not path.exists():
        return []
    lines = []
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if line and not line.startswith("#"):
            lines.append(line)
    return lines


def unique(items):
    seen = set()
    out = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out
