from __future__ import annotations

from pathlib import Path

from clarivo_crawler.common.site_profile import SiteProfile
from clarivo_crawler.core.base_crawler import BaseCrawler
from clarivo_crawler.core.enums import OutputFormat
from clarivo_crawler.core.links import parse_link
from clarivo_crawler.core.settings import Settings
from clarivo_crawler.core.utils import now_iso, short_hash, slugify, unique
from clarivo_crawler.core.writers import open_writer


class HtmlSaver(BaseCrawler):
    """Mở từng URL bằng Chromium (profile riêng, giữ đăng nhập) và lưu HTML ra data/<sàn>/html/."""

    def __init__(
        self,
        settings: Settings,
        profile: SiteProfile,
        urls: list[str] | None = None,
        limit: int | None = None,
        fresh: bool = False,
    ):
        self.platform = profile.platform
        super().__init__(settings, fresh=fresh)
        self.profile = profile
        self.urls = unique(urls or [])
        self.limit = limit
        self.html_dir = self.out_dir / "html"
        self.profile_dir = settings.browser_profile_dir / profile.platform.value

    # ---------- trình duyệt ----------
    def _launch(self, playwright):
        self.profile_dir.mkdir(parents=True, exist_ok=True)
        return playwright.chromium.launch_persistent_context(
            user_data_dir=str(self.profile_dir),
            headless=self.settings.headless,
            locale="vi-VN",
            viewport={"width": 1366, "height": 900},
        )

    def login(self) -> None:
        """Mở trang chủ để bạn tự đăng nhập; cookie được giữ trong .browser-profile/<sàn>."""
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            ctx = self._launch(p)
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            page.goto(self.profile.home_url, wait_until="domcontentloaded")
            input(f"Đăng nhập {self.platform.value} trong cửa sổ trình duyệt, xong thì nhấn Enter ở đây... ")
            ctx.close()
        self.log.info("Đã lưu phiên đăng nhập vào %s", self.profile_dir)

    # ---------- chạy ----------
    def run(self) -> None:
        urls = self.urls or self.profile.load_urls()
        if not urls:
            self.log.warning(
                "Không có URL nào. Thêm URL sản phẩm (mỗi dòng một URL) vào %s hoặc dùng --url.",
                self.profile.urls_file,
            )
            return

        pending = [u for u in urls if not self.state.is_done("html", u)]
        if self.limit:
            pending = pending[: self.limit]
        self.log.info("%d URL, %d đã lưu trước đó, sẽ xử lý %d.", len(urls), len(urls) - len(pending), len(pending))
        if not pending:
            return

        from playwright.sync_api import Error as PlaywrightError
        from playwright.sync_api import sync_playwright

        self.html_dir.mkdir(parents=True, exist_ok=True)
        saved = 0
        with sync_playwright() as p, open_writer(self.out_dir / "pages", OutputFormat.JSONL) as index:
            ctx = self._launch(p)
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            try:
                for i, url in enumerate(pending, 1):
                    try:
                        path, title, blocked = self._save_one(page, url)
                    except PlaywrightError as exc:
                        self.log.error("[%d/%d] Lỗi khi mở %s: %s", i, len(pending), url, exc)
                        continue
                    index.write(
                        {
                            "platform": self.platform.value,
                            "url": url,
                            "file": path.relative_to(self.settings.data_dir).as_posix(),
                            "title": title,
                            "blocked": blocked,
                            "saved_at": now_iso(),
                        }
                    )
                    if blocked:
                        self.log.warning("[%d/%d] Trang vẫn bị chặn/yêu cầu đăng nhập, đã lưu nhưng chưa đánh dấu xong: %s", i, len(pending), url)
                    else:
                        self.state.mark_done("html", url)
                        saved += 1
                        self.log.info("[%d/%d] Đã lưu %s", i, len(pending), path.name)
                    if i < len(pending):
                        self.sleep()
            finally:
                ctx.close()
        self.log.info("Xong: lưu %d/%d trang vào %s", saved, len(pending), self.html_dir)

    def _is_blocked(self, page) -> bool:
        return any(marker in page.url for marker in self.profile.block_markers)

    def _save_one(self, page, url: str) -> tuple[Path, str, bool]:
        from playwright.sync_api import TimeoutError as PlaywrightTimeout

        timeout_ms = int(self.settings.timeout * 1000 * 2)
        page.goto(url, wait_until="domcontentloaded", timeout=timeout_ms)

        if self._is_blocked(page) and not self.settings.headless:
            input(
                "Trang yêu cầu đăng nhập/xác minh. Hãy tự xử lý trong cửa sổ trình duyệt, "
                "xong nhấn Enter để tiếp tục... "
            )
            page.goto(url, wait_until="domcontentloaded", timeout=timeout_ms)

        if self.profile.wait_selectors:
            try:
                page.wait_for_selector(", ".join(self.profile.wait_selectors), timeout=15000)
            except PlaywrightTimeout:
                self.log.debug("Không thấy selector nội dung chính trên %s", url)

        # Cuộn dần xuống để các phần tải lười (đánh giá, mô tả) hiện ra.
        for _ in range(self.profile.scroll_steps):
            page.mouse.wheel(0, 1200)
            page.wait_for_timeout(self.profile.scroll_pause_ms)

        path = self.html_dir / f"{self._file_stem(url)}.html"
        path.write_text(page.content(), encoding="utf-8")
        return path, page.title(), self._is_blocked(page)

    def _file_stem(self, url: str) -> str:
        try:
            link = parse_link(url)
        except ValueError:
            link = None
        if link and link.product_id:
            parts = [self.platform.value, link.shop_id, link.product_id, link.sku_id]
            return "_".join(p for p in parts if p)
        return f"{slugify(url, 60)}_{short_hash(url)}"
