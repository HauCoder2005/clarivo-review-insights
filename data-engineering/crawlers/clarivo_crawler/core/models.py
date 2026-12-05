from __future__ import annotations

from dataclasses import asdict, dataclass, field

from clarivo_crawler.core.utils import now_iso


@dataclass
class Product:
    platform: str
    product_id: str
    name: str
    url: str | None = None
    price: int | None = None
    original_price: int | None = None
    rating_average: float | None = None
    review_count: int | None = None
    brand: str | None = None
    seller: str | None = None
    category_id: str | None = None
    spid: str | None = None
    crawled_at: str = field(default_factory=now_iso)

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Review:
    platform: str
    review_id: str
    product_id: str
    rating: int | None = None
    title: str = ""
    content: str = ""
    author: str | None = None
    created_at: str | None = None
    thank_count: int | None = None
    images: list[str] = field(default_factory=list)
    attributes: list[str] = field(default_factory=list)
    crawled_at: str = field(default_factory=now_iso)

    def to_dict(self) -> dict:
        return asdict(self)
