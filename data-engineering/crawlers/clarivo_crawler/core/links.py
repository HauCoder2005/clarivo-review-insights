from __future__ import annotations

import re
from dataclasses import dataclass
from urllib.parse import parse_qs, urlparse

from clarivo_crawler.core.enums import Platform

_HOSTS = {
    "tiki.vn": Platform.TIKI,
    "shopee.vn": Platform.SHOPEE,
    "lazada.vn": Platform.LAZADA,
}

_TIKI_RE = re.compile(r"-p(\d+)\.html")
_SHOPEE_RE = re.compile(r"-i\.(\d+)\.(\d+)")
_SHOPEE_ALT_RE = re.compile(r"/product/(\d+)/(\d+)")
_LAZADA_RE = re.compile(r"-i(\d+)(?:-s(\d+))?\.html")


@dataclass(frozen=True)
class ProductLink:
    platform: Platform
    url: str
    product_id: str | None = None
    shop_id: str | None = None
    sku_id: str | None = None


def detect_platform(url: str) -> Platform | None:
    host = (urlparse(url).hostname or "").lower()
    for domain, platform in _HOSTS.items():
        if host == domain or host.endswith("." + domain):
            return platform
    return None


def parse_link(url: str) -> ProductLink:
    """Nhận diện sàn và các id sản phẩm từ một URL. Raise ValueError nếu không phải sàn hỗ trợ."""
    url = url.strip()
    platform = detect_platform(url)
    if platform is None:
        raise ValueError(f"Không nhận diện được sàn từ URL: {url}")

    parsed = urlparse(url)
    path = parsed.path

    if platform is Platform.TIKI:
        m = _TIKI_RE.search(path)
        spid = (parse_qs(parsed.query).get("spid") or [None])[0]
        return ProductLink(platform, url, product_id=m.group(1) if m else None, sku_id=spid)

    if platform is Platform.SHOPEE:
        m = _SHOPEE_RE.search(path) or _SHOPEE_ALT_RE.search(path)
        if m:
            return ProductLink(platform, url, product_id=m.group(2), shop_id=m.group(1))
        return ProductLink(platform, url)

    m = _LAZADA_RE.search(path)
    if m:
        return ProductLink(platform, url, product_id=m.group(1), sku_id=m.group(2))
    return ProductLink(platform, url)
