# A-06 – Parser Shopee/Lazada → UnifiedReview

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E2 – Thu thập dữ liệu (CLV-? (chưa tạo)) | Medium | 2 ngày | [A-05](A-05-shopee-lazada-html.md) |

**Trạng thái:** To Do · **Labels:** `member-a`, `e2-data-collection` · **Mở khoá cho:** —

## Bối cảnh
HTML đã lưu cần được tách thành review theo schema `UnifiedReview` để dùng chung với Tiki/UIT.

## Việc cần làm (checklist)
- [ ] Viết `src/clarivo/data/shopee_parser.py`, `lazada_parser.py`
- [ ] Tách: nội dung, số sao, ngày, phân loại sản phẩm; bỏ tên người viết
- [ ] Notebook kiểm tra trên 20 trang mẫu
- [ ] Lưu `storage/processed/shopee_reviews.parquet`, `lazada_reviews.parquet` (thêm vào paths.yaml)

## Input / Output (đường dẫn cụ thể)
- **Input:** `storage/shopee/html/`, `storage/lazada/html/`
- **Output:** `storage/processed/{shopee,lazada}_reviews.parquet`

## Definition of Done
- [ ] Parser chạy trên toàn bộ HTML đã lưu không lỗi
- [ ] Kiểm tra tay 30 review khớp trang gốc
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-06-shopee-lazada-parser.md`
