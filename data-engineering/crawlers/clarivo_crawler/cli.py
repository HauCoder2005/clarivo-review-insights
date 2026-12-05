from __future__ import annotations

import argparse
import logging
from pathlib import Path

from clarivo_crawler.core.enums import OutputFormat, Platform
from clarivo_crawler.core.settings import Settings
from clarivo_crawler.core.utils import read_lines, unique
from clarivo_crawler.factory import PROFILES, create_crawler
from clarivo_crawler.tiki_crawler.crawler import CATEGORIES_FILE, load_category_ids

log = logging.getLogger("clarivo_crawler")


def _add_common(p: argparse.ArgumentParser) -> None:
    p.add_argument("--url", action="append", dest="urls", default=[], help="URL sản phẩm (lặp lại được)")
    p.add_argument("--urls-file", type=Path, help="File danh sách URL, mỗi dòng một URL")
    p.add_argument("--limit", type=int, help="Chỉ xử lý tối đa N sản phẩm/trang")
    p.add_argument("--delay", type=float, nargs=2, metavar=("MIN", "MAX"), help="Thời gian nghỉ ngẫu nhiên giữa các request (giây)")
    p.add_argument("--fresh", action="store_true", help="Xóa state, crawl lại từ đầu")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m clarivo_crawler", description="Crawler review sản phẩm Tiki / Shopee / Lazada")
    parser.add_argument("-v", "--verbose", action="store_true", help="In log chi tiết")
    parser.add_argument("--data-dir", "--storage", dest="data_dir", type=Path, help="Thư mục lưu kết quả (mặc định: data/ ở gốc repo)")
    sub = parser.add_subparsers(dest="command", required=True)

    tiki = sub.add_parser("tiki", help="Lấy sản phẩm + review từ API Tiki")
    tiki.add_argument(
        "-c", "--category", type=int, action="append", dest="categories", default=[],
        help=f"ID danh mục Tiki (lặp lại được). Mặc định: các mục enabled trong {CATEGORIES_FILE.name}",
    )
    tiki.add_argument("--max-pages", type=int, default=0, help="Số trang mỗi danh mục, 40 sp/trang (mặc định 0 = lấy hết)")
    tiki.add_argument("--max-review-pages", type=int, default=0, help="Số trang review mỗi sản phẩm, 20 review/trang (mặc định 0 = lấy hết)")
    tiki.add_argument("--format", choices=[f.value for f in OutputFormat], default=OutputFormat.JSONL.value)
    _add_common(tiki)

    for platform in PROFILES:
        site = sub.add_parser(platform.value, help=f"Lưu HTML trang sản phẩm {platform.value.capitalize()} bằng trình duyệt")
        site.add_argument("--headless", action="store_true", help="Chạy ẩn trình duyệt")
        _add_common(site)

    login = sub.add_parser("login", help="Mở trình duyệt để tự đăng nhập Shopee/Lazada (lưu phiên)")
    login.add_argument("site", choices=[p.value for p in PROFILES])
    return parser


def _collect_urls(args) -> list[str]:
    return unique(list(args.urls) + read_lines(args.urls_file))


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s %(levelname)-7s %(name)s: %(message)s",
        datefmt="%H:%M:%S",
    )
    logging.getLogger("urllib3").setLevel(logging.WARNING)

    settings = Settings()
    if args.data_dir:
        settings.data_dir = args.data_dir
    if getattr(args, "delay", None):
        settings.delay_min, settings.delay_max = args.delay

    try:
        if args.command == "login":
            settings.headless = False
            create_crawler(args.site, settings).login()
            return 0

        urls = _collect_urls(args)
        if args.command == Platform.TIKI.value:
            settings.output_format = OutputFormat(args.format)
            categories = args.categories or ([] if urls else load_category_ids())
            if not categories and not urls:
                log.error("Chưa có danh mục hay URL nào. Dùng --category, --url, hoặc bật danh mục trong %s", CATEGORIES_FILE)
                return 2
            crawler = create_crawler(
                Platform.TIKI, settings,
                category_ids=categories, product_urls=urls,
                max_pages=args.max_pages, max_review_pages=args.max_review_pages,
                limit=args.limit, fresh=args.fresh,
            )
        else:
            settings.headless = args.headless
            crawler = create_crawler(args.command, settings, urls=urls, limit=args.limit, fresh=args.fresh)

        crawler.run()
        return 0
    except KeyboardInterrupt:
        log.warning("Đã dừng theo yêu cầu. Chạy lại sẽ tiếp tục từ chỗ dừng.")
        return 130
