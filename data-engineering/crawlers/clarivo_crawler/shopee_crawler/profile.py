from pathlib import Path

from clarivo_crawler.common.site_profile import SiteProfile
from clarivo_crawler.core.enums import Platform

SHOPEE_PROFILE = SiteProfile(
    platform=Platform.SHOPEE,
    home_url="https://shopee.vn/",
    urls_file=Path(__file__).with_name("urls.txt"),
    wait_selectors=(".product-briefing", ".product-ratings", "[class*='product-rating']"),
    block_markers=("/buyer/login", "/verify/", "captcha"),
)
