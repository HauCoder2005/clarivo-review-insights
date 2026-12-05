from pathlib import Path

from clarivo_crawler.common.site_profile import SiteProfile
from clarivo_crawler.core.enums import Platform

LAZADA_PROFILE = SiteProfile(
    platform=Platform.LAZADA,
    home_url="https://www.lazada.vn/",
    urls_file=Path(__file__).with_name("urls.txt"),
    wait_selectors=("#module_product_detail", "#module_product_review", ".pdp-block"),
    block_markers=("/punish", "member.lazada.vn/user/login", "captcha"),
)
