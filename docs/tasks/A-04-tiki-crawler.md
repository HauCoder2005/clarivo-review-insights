# A-04 – Crawler Tiki API (đã xong – ghi nhận kết quả)

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E2 – Thu thập dữ liệu (CLV-? (chưa tạo)) | High | 2 ngày | — |

**Trạng thái:** Done · **Labels:** `member-a`, `e2-data-collection` · **Mở khoá cho:** [A-08](A-08-tiki-eda.md)

## Bối cảnh
Crawler `python -m clarivo_crawler tiki` đã chạy. Ghi nhận kết quả thật để các task sau dùng đúng số liệu.

## Việc cần làm (checklist)
- [x] Ghi nhận số liệu: 67.415 dòng review, sau bỏ trùng còn **38.274 review / 783 sản phẩm**
- [x] Ghi nhận nguyên nhân trùng: 2 tiến trình crawler ghi cùng file cùng lúc (cần tránh lần sau)
- [x] Ghi nhận phạm vi: danh mục 1789 đủ 112/112 sản phẩm, 1846 mới 671/2000, 1882 và 1815 chưa cào
- [x] Viết báo cáo

## Input / Output (đường dẫn cụ thể)
- **Input:** `data-engineering/crawlers/clarivo_crawler/`
- **Output:** `data/tiki/reviews.jsonl`, `products.jsonl`, `state.json`

## Definition of Done
- [x] Báo cáo A-04 có bảng số liệu và hạn chế
- [x] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-04-tiki-crawler.md`
