from __future__ import annotations

from clarivo_crawler.core.enums import Platform
from clarivo_crawler.core.models import Product, Review
from clarivo_crawler.core.utils import clean_text, ts_to_iso

TIKI = Platform.TIKI.value


def _url(url_path: str | None) -> str | None:
    if not url_path:
        return None
    if url_path.startswith("http"):
        return url_path
    return f"https://tiki.vn/{url_path.lstrip('/')}"


def _str(value) -> str | None:
    return str(value) if value not in (None, "", 0) else None


def map_listing_item(item: dict, category_id: int | str | None = None) -> Product:
    return Product(
        platform=TIKI,
        product_id=str(item["id"]),
        name=clean_text(item.get("name")),
        url=_url(item.get("url_path")),
        price=item.get("price"),
        original_price=item.get("original_price") or item.get("list_price"),
        rating_average=item.get("rating_average"),
        review_count=item.get("review_count"),
        brand=item.get("brand_name"),
        seller=item.get("seller_name"),
        category_id=_str(category_id),
        spid=_str(item.get("seller_product_id")),
    )


def map_product_detail(data: dict) -> Product:
    seller = data.get("current_seller") or {}
    categories = data.get("categories") or {}
    return Product(
        platform=TIKI,
        product_id=str(data["id"]),
        name=clean_text(data.get("name")),
        url=data.get("short_url") or _url(data.get("url_path")),
        price=data.get("price"),
        original_price=data.get("original_price") or data.get("list_price"),
        rating_average=data.get("rating_average"),
        review_count=data.get("review_count"),
        brand=(data.get("brand") or {}).get("name"),
        seller=seller.get("name"),
        category_id=_str(categories.get("id")),
        spid=_str(seller.get("product_id")),
    )


def _attributes(raw) -> list[str]:
    out = []
    for attr in raw or []:
        if isinstance(attr, dict):
            out.append(clean_text(f"{attr.get('name', '')}: {attr.get('value', '')}"))
        else:
            out.append(clean_text(str(attr)))
    return [a for a in out if a]


def map_review(r: dict, product_id: str) -> Review:
    author = r.get("created_by") or {}
    images = [img.get("full_path") for img in r.get("images") or [] if isinstance(img, dict) and img.get("full_path")]
    return Review(
        platform=TIKI,
        review_id=str(r["id"]),
        product_id=str(product_id),
        rating=r.get("rating"),
        title=clean_text(r.get("title")),
        content=clean_text(r.get("content")),
        author=author.get("full_name") or author.get("name"),
        created_at=ts_to_iso(r.get("created_at")),
        thank_count=r.get("thank_count"),
        images=images,
        attributes=_attributes(r.get("product_attributes")),
    )
