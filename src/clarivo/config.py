"""Đọc configs/paths.yaml và trả về Path tuyệt đối tính từ thư mục gốc repo."""

from __future__ import annotations

import os
import random
from functools import lru_cache
from pathlib import Path

import yaml

SEED = 42
CONFIG_RELATIVE = Path("configs") / "paths.yaml"


def _find_root() -> Path:
    env = os.environ.get("CLARIVO_ROOT")
    if env:
        return Path(env).resolve()
    candidates = [Path(__file__).resolve(), Path.cwd().resolve()]
    for start in candidates:
        for parent in [start, *start.parents]:
            if (parent / CONFIG_RELATIVE).is_file():
                return parent
    raise FileNotFoundError(
        f"Không tìm thấy {CONFIG_RELATIVE}. Hãy chạy từ trong repo hoặc đặt biến môi trường CLARIVO_ROOT."
    )


@lru_cache(maxsize=1)
def project_root() -> Path:
    return _find_root()


@lru_cache(maxsize=1)
def load_paths() -> dict:
    with open(project_root() / CONFIG_RELATIVE, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def get_path(key: str, mkdir: bool = False) -> Path:
    """get_path("uit.raw_dir") -> <root>/storage/uit/raw.

    mkdir=True tạo thư mục (nếu key là file thì tạo thư mục cha).
    """
    node = load_paths()
    for part in key.split("."):
        if not isinstance(node, dict) or part not in node:
            raise KeyError(f"Không có khóa '{key}' trong {CONFIG_RELATIVE}")
        node = node[part]
    if not isinstance(node, str):
        raise KeyError(f"Khóa '{key}' là một nhóm, không phải đường dẫn")
    path = project_root() / node
    if mkdir:
        (path.parent if path.suffix else path).mkdir(parents=True, exist_ok=True)
    return path


def set_seed(seed: int = SEED) -> int:
    random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)
    try:
        import numpy as np

        np.random.seed(seed)
    except ImportError:
        pass
    return seed
