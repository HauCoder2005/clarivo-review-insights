"""Schema dữ liệu dùng chung giữa các nguồn (Tiki, UIT-ViSFD, Shopee, Lazada...)."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field

from clarivo.aspects import ASPECT_ORDER, Aspect, Polarity


@dataclass(frozen=True)
class AspectLabel:
    aspect: Aspect
    polarity: Polarity

    def to_dict(self) -> dict:
        return {"aspect": self.aspect.value, "polarity": self.polarity.value}

    @classmethod
    def from_dict(cls, d: dict) -> "AspectLabel":
        return cls(Aspect.parse(d["aspect"]), Polarity.parse(d["polarity"]))


def sort_labels(labels: list[AspectLabel]) -> list[AspectLabel]:
    order = {a: i for i, a in enumerate(ASPECT_ORDER)}
    return sorted(set(labels), key=lambda l: (order[l.aspect], l.polarity.value))


@dataclass
class UnifiedReview:
    """Một review sau chuẩn hoá, bất kể đến từ nguồn nào."""

    review_id: str            # duy nhất trong toàn dự án: "<source>:<id gốc>"
    source: str               # tiki | uit | shopee | lazada ...
    text: str                 # nội dung review (đã làm sạch cơ bản, chưa lowercase)
    rating: int | None = None
    created_at: str | None = None   # ISO 8601, UTC nếu có
    product_id: str | None = None
    product_name: str | None = None
    brand: str | None = None
    category_id: str | None = None
    split: str | None = None        # train/dev/test (UIT) hoặc None
    labels: list[AspectLabel] = field(default_factory=list)

    def to_dict(self) -> dict:
        d = asdict(self)
        d["labels"] = [l.to_dict() for l in self.labels]
        return d


UNIFIED_COLUMNS: list[str] = [
    "review_id", "source", "text", "rating", "created_at",
    "product_id", "product_name", "brand", "category_id", "split",
]
