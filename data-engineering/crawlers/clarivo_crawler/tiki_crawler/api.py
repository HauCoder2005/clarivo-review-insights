from __future__ import annotations

from clarivo_crawler.core.http_client import HttpClient

BASE_URL = "https://tiki.vn/api"


class TikiApi:
    """Các endpoint JSON công khai mà trang tiki.vn dùng."""

    def __init__(self, http: HttpClient):
        self.http = http

    def list_category(self, category_id: int | str, page: int = 1, limit: int = 40) -> dict:
        return self.http.get_json(
            f"{BASE_URL}/personalish/v1/blocks/listings",
            params={"limit": limit, "category": category_id, "page": page},
        )

    def product(self, product_id: int | str, spid: int | str | None = None) -> dict:
        params = {"platform": "web"}
        if spid:
            params["spid"] = spid
        return self.http.get_json(f"{BASE_URL}/v2/products/{product_id}", params=params)

    def reviews(
        self,
        product_id: int | str,
        page: int = 1,
        spid: int | str | None = None,
        limit: int = 20,
    ) -> dict:
        params = {
            "limit": limit,
            "include": "comments,contribute_info,attribute_vote_summary",
            "sort": "score|desc,id|desc,stars|all",
            "page": page,
            "product_id": product_id,
        }
        if spid:
            params["spid"] = spid
        return self.http.get_json(f"{BASE_URL}/v2/reviews", params=params)
