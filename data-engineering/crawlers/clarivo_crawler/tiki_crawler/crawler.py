from __future__ import annotations

import json
from collections.abc import Iterator
from itertools import count
from pathlib import Path

import requests

from clarivo_crawler.core.base_crawler import BaseCrawler
from clarivo_crawler.core.enums import Platform
from clarivo_crawler.core.http_client import HttpClient
from clarivo_crawler.core.links import parse_link
from clarivo_crawler.core.models import Product
from clarivo_crawler.core.settings import Settings
from clarivo_crawler.core.writers import open_writer
from clarivo_crawler.tiki_crawler.api import TikiApi
from clarivo_crawler.tiki_crawler.mapper import map_listing_item, map_product_detail, map_review

CATEGORIES_FILE = Path(__file__).with_name("categories.json")


def load_category_ids(path: Path = CATEGORIES_FILE) -> list[int]:
    """Đọc các danh mục có "enabled": true trong categories.json."""
    if not path.exists() or path.stat().st_size == 0:
        return []
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    return [int(c["id"]) for c in data if c.get("enabled", True)]


MAX_CONSECUTIVE_ERRORS = 3


def _pages(max_pages: int):
    """1, 2, 3, ... tới max_pages; max_pages <= 0 nghĩa là không giới hạn."""
    return range(1, max_pages + 1) if max_pages > 0 else count(1)


class TikiCrawler(BaseCrawler):
    """Lấy sản phẩm (theo danh mục hoặc theo URL) và review của từng sản phẩm qua API của Tiki.

    max_pages / max_review_pages = 0 (mặc định) nghĩa là lấy hết.
    """

    platform = Platform.TIKI

    def __init__(
        self,
        settings: Settings,
        category_ids: list[int] | None = None,
        product_urls: list[str] | None = None,
        max_pages: int = 0,
        max_review_pages: int = 0,
        limit: int | None = None,
        fresh: bool = False,
    ):
        super().__init__(settings, fresh=fresh)
        self.category_ids = category_ids or []
        self.product_urls = product_urls or []
        self.max_pages = max_pages
        self.max_review_pages = max_review_pages
        self.limit = limit
        self.http = HttpClient(settings)
        self.api = TikiApi(self.http)

    def run(self) -> None:
        fmt = self.settings.output_format
        done = 0
        total_reviews = 0
        with self.http, open_writer(self.out_dir / "products", fmt) as products, open_writer(
            self.out_dir / "reviews", fmt
        ) as reviews:
            for product in self._iter_products():
                if self.limit and done >= self.limit:
                    break
                if self.state.is_done("product", product.product_id):
                    self.log.debug("Bỏ qua %s (đã crawl)", product.product_id)
                    continue
                try:
                    rows = self._fetch_reviews(product)
                except requests.RequestException as exc:
                    self.log.error("Lỗi lấy review sản phẩm %s, lần chạy sau sẽ thử lại: %s", product.product_id, exc)
                    continue
                # Ghi một lượt sau khi lấy đủ review, để dừng giữa chừng không tạo review trùng khi chạy lại.
                for row in rows:
                    reviews.write(row)
                n = len(rows)
                products.write(product.to_dict())
                self.state.mark_done("product", product.product_id)
                done += 1
                total_reviews += n
                self.log.info("[%d] %s | %d review", done, product.name[:70], n)

            self.log.info(
                "Xong: %d sản phẩm, %d review -> %s, %s",
                done,
                total_reviews,
                products.path,
                reviews.path,
            )

    # ---------- sản phẩm ----------
    def _iter_products(self) -> Iterator[Product]:
        for url in self.product_urls:
            product = self._product_from_url(url)
            if product:
                yield product
                self.sleep()

        for category_id in self.category_ids:
            yield from self._iter_category(category_id)

    def _product_from_url(self, url: str) -> Product | None:
        try:
            link = parse_link(url)
        except ValueError as exc:
            self.log.error("%s", exc)
            return None
        if link.platform is not Platform.TIKI or not link.product_id:
            self.log.error("Không phải URL sản phẩm Tiki hợp lệ (cần dạng ...-p123456.html): %s", url)
            return None
        try:
            return map_product_detail(self.api.product(link.product_id, link.sku_id))
        except requests.RequestException as exc:
            self.log.error("Lỗi lấy sản phẩm %s: %s", link.product_id, exc)
            return None

    def _iter_category(self, category_id: int) -> Iterator[Product]:
        errors = 0
        for page in _pages(self.max_pages):
            try:
                data = self.api.list_category(category_id, page)
            except requests.RequestException as exc:
                errors += 1
                self.log.error("Lỗi lấy danh mục %s trang %d (%d/%d): %s", category_id, page, errors, MAX_CONSECUTIVE_ERRORS, exc)
                if errors >= MAX_CONSECUTIVE_ERRORS:
                    self.log.error("Bỏ danh mục %s sau %d lỗi liên tiếp. Chạy lại để thử tiếp.", category_id, errors)
                    return
                self.sleep()
                continue
            errors = 0
            items = data.get("data") or []
            last_page = (data.get("paging") or {}).get("last_page") or page
            self.log.info("Danh mục %s, trang %d/%s: %d sản phẩm", category_id, page, last_page, len(items))
            for item in items:
                if item.get("id"):
                    yield map_listing_item(item, category_id)
            if not items or page >= last_page:
                return
            self.sleep()

    # ---------- review ----------
    def _fetch_reviews(self, product: Product) -> list[dict]:
        if product.review_count == 0:
            return []
        rows: list[dict] = []
        for page in _pages(self.max_review_pages):
            self.sleep()
            data = self.api.reviews(product.product_id, page, product.spid)
            items = data.get("data") or []
            for raw in items:
                if raw.get("id"):
                    rows.append(map_review(raw, product.product_id).to_dict())
            last_page = (data.get("paging") or {}).get("last_page") or page
            if not items or page >= last_page:
                break
        return rows
