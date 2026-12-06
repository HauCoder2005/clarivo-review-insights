from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from clarivo_crawler.core.enums import OutputFormat, Platform

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
ROOT_MARKER = Path("configs") / "paths.yaml"


def find_project_root() -> Path:
    """Thư mục gốc repo: CLARIVO_ROOT nếu có, không thì thư mục cha gần nhất chứa configs/paths.yaml."""
    env = os.environ.get("CLARIVO_ROOT")
    if env:
        return Path(env).resolve()
    for start in (PACKAGE_ROOT, Path.cwd().resolve()):
        for parent in (start, *start.parents):
            if (parent / ROOT_MARKER).is_file():
                return parent
    return Path.cwd().resolve()


PROJECT_ROOT = find_project_root()

DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"
)


@dataclass
class Settings:
    data_dir: Path = PROJECT_ROOT / "data"
    browser_profile_dir: Path = PROJECT_ROOT / ".browser-profile"
    user_agent: str = DEFAULT_USER_AGENT
    timeout: float = 20.0
    max_retries: int = 3
    delay_min: float = 1.0
    delay_max: float = 2.5
    headless: bool = False
    output_format: OutputFormat = OutputFormat.JSONL

    def platform_dir(self, platform: Platform) -> Path:
        path = self.data_dir / platform.value
        path.mkdir(parents=True, exist_ok=True)
        return path
