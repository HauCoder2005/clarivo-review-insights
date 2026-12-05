"""Kiểm tra nhanh: hai package import được và đường dẫn trỏ đúng cấu trúc repo."""

from pathlib import Path

import clarivo
import clarivo_crawler
from clarivo.config import get_path
from clarivo_crawler.core.enums import Platform
from clarivo_crawler.core.links import parse_link
from clarivo_crawler.core.settings import PROJECT_ROOT, Settings

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_packages_import_from_new_locations():
    assert Path(clarivo.__file__).resolve().is_relative_to(REPO_ROOT / "shared")
    assert Path(clarivo_crawler.__file__).resolve().is_relative_to(REPO_ROOT / "data-engineering" / "crawlers")


def test_paths_point_to_data_dir():
    assert get_path("tiki.reviews") == REPO_ROOT / "data" / "tiki" / "reviews.jsonl"
    assert get_path("uit.raw_dir") == REPO_ROOT / "data" / "uit" / "raw"
    assert get_path("tiki.categories").is_file()


def test_crawler_settings_use_repo_data_dir():
    assert PROJECT_ROOT == REPO_ROOT
    assert Settings().data_dir == REPO_ROOT / "data"


def test_parse_tiki_link():
    link = parse_link("https://tiki.vn/dien-thoai-abc-p123456.html?spid=789")
    assert link.platform is Platform.TIKI
    assert link.product_id == "123456"
    assert link.sku_id == "789"
