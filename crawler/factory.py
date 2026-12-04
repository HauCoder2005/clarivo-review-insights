from __future__ import annotations

from crawler.common.html_saver import HtmlSaver
from crawler.common.site_profile import SiteProfile
from crawler.core.base_crawler import BaseCrawler
from crawler.core.enums import Platform
from crawler.core.settings import Settings
from crawler.lazada_crawler.profile import LAZADA_PROFILE
from crawler.shopee_crawler.profile import SHOPEE_PROFILE
from crawler.tiki_crawler.crawler import TikiCrawler

PROFILES: dict[Platform, SiteProfile] = {
    Platform.SHOPEE: SHOPEE_PROFILE,
    Platform.LAZADA: LAZADA_PROFILE,
}


def create_crawler(platform: Platform | str, settings: Settings, **options) -> BaseCrawler:
    platform = Platform(platform)
    if platform is Platform.TIKI:
        return TikiCrawler(settings, **options)
    return HtmlSaver(settings, PROFILES[platform], **options)
