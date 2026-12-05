from __future__ import annotations

import csv
import json
from abc import ABC, abstractmethod
from pathlib import Path

from clarivo_crawler.core.enums import OutputFormat


class BaseWriter(ABC):
    def __init__(self, path: Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.count = 0

    @abstractmethod
    def write(self, record: dict) -> None: ...

    @abstractmethod
    def close(self) -> None: ...

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


class JsonlWriter(BaseWriter):
    def __init__(self, path: Path):
        super().__init__(path)
        self._fh = self.path.open("a", encoding="utf-8")

    def write(self, record: dict) -> None:
        self._fh.write(json.dumps(record, ensure_ascii=False) + "\n")
        self._fh.flush()
        self.count += 1

    def close(self) -> None:
        self._fh.close()


class CsvWriter(BaseWriter):
    """Ghi CSV (utf-8-sig để Excel đọc đúng tiếng Việt). List được nối bằng ' | '."""

    def __init__(self, path: Path):
        super().__init__(path)
        self._has_header = self.path.exists() and self.path.stat().st_size > 0
        self._fh = self.path.open("a", encoding="utf-8-sig", newline="")
        self._writer: csv.DictWriter | None = None

    def write(self, record: dict) -> None:
        row = {k: " | ".join(map(str, v)) if isinstance(v, list) else v for k, v in record.items()}
        if self._writer is None:
            self._writer = csv.DictWriter(self._fh, fieldnames=list(row), extrasaction="ignore")
            if not self._has_header:
                self._writer.writeheader()
        self._writer.writerow(row)
        self._fh.flush()
        self.count += 1

    def close(self) -> None:
        self._fh.close()


def open_writer(base_path: Path, fmt: OutputFormat) -> BaseWriter:
    """base_path không có đuôi, ví dụ data/tiki/reviews -> reviews.jsonl / reviews.csv."""
    fmt = OutputFormat(fmt)
    path = Path(base_path).with_suffix("." + fmt.value)
    if fmt is OutputFormat.CSV:
        return CsvWriter(path)
    return JsonlWriter(path)
