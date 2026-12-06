from __future__ import annotations

from clarivo_crawler.common.html_saver import HtmlSaver
from clarivo_crawler.common.site_profile import SiteProfile
from clarivo_crawler.core.base_crawler import BaseCrawler
from clarivo_crawler.core.enums import Platform
from clarivo_crawler.core.settings import Settings
from clarivo_crawler.lazada_crawler.profile import LAZADA_PROFILE
from clarivo_crawler.shopee_crawler.profile import SHOPEE_PROFILE
from clarivo_crawler.tiki_crawler.crawler import TikiCrawler

PROFILES: dict[Platform, SiteProfile] = {
    Platform.SHOPEE: SHOPEE_PROFILE,
    Platform.LAZADA: LAZADA_PROFILE,
}


def create_crawler(platform: Platform | str, settings: Settings, **options) -> BaseCrawler:
    platform = Platform(platform)
    if platform is Platform.TIKI:
        return TikiCrawler(settings, **options)
    return HtmlSaver(settings, PROFILES[platform], **options)
