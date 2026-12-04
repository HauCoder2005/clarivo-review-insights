from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from crawler.core.enums import OutputFormat, Platform

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
PROJECT_ROOT = PACKAGE_ROOT.parent

DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"
)


@dataclass
class Settings:
    storage_dir: Path = PROJECT_ROOT / "storage"
    browser_profile_dir: Path = PROJECT_ROOT / ".browser-profile"
    user_agent: str = DEFAULT_USER_AGENT
    timeout: float = 20.0
    max_retries: int = 3
    delay_min: float = 1.0
    delay_max: float = 2.5
    headless: bool = False
    output_format: OutputFormat = OutputFormat.JSONL

    def platform_dir(self, platform: Platform) -> Path:
        path = self.storage_dir / platform.value
        path.mkdir(parents=True, exist_ok=True)
        return path
