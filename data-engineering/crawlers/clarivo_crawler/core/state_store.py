from __future__ import annotations

import json
import os
from pathlib import Path


class StateStore:
    """Lưu các mục đã xử lý xong vào file JSON để chạy lại thì bỏ qua (resume)."""

    def __init__(self, path: Path):
        self.path = Path(path)
        self._done: dict[str, set[str]] = {}
        self._load()

    def _load(self) -> None:
        if not self.path.exists():
            return
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return
        self._done = {kind: set(keys) for kind, keys in data.get("done", {}).items()}

    def _save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(self.path.suffix + ".tmp")
        payload = {"done": {kind: sorted(keys) for kind, keys in self._done.items()}}
        tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp, self.path)

    def is_done(self, kind: str, key: str) -> bool:
        return str(key) in self._done.get(kind, set())

    def mark_done(self, kind: str, key: str) -> None:
        self._done.setdefault(kind, set()).add(str(key))
        self._save()

    def count(self, kind: str) -> int:
        return len(self._done.get(kind, set()))

    def reset(self) -> None:
        self._done = {}
        if self.path.exists():
            self.path.unlink()
