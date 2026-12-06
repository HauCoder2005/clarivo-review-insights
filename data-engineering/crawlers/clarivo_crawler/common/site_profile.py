from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from clarivo_crawler.core.enums import Platform
from clarivo_crawler.core.utils import read_lines, unique


@dataclass(frozen=True)
class SiteProfile:
    """Cấu hình cho một sàn được lưu HTML bằng trình duyệt (Shopee, Lazada)."""

    platform: Platform
    home_url: str
    urls_file: Path
    # Có một trong các selector này xuất hiện là coi như trang đã tải xong nội dung chính.
    wait_selectors: tuple[str, ...] = ()
    # Chuỗi nằm trong URL cho biết trang bị chuyển sang đăng nhập / xác minh.
    block_markers: tuple[str, ...] = ()
    scroll_steps: int = 8
    scroll_pause_ms: int = 800

    def load_urls(self, path: Path | None = None) -> list[str]:
        return unique(read_lines(path or self.urls_file))
