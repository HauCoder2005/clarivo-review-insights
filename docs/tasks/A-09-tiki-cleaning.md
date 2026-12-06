# A-09 – Làm sạch & hợp nhất schema

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E4 – Xử lý dữ liệu Tiki (CLV-? (chưa tạo)) | High | 1 ngày | [A-08](A-08-tiki-eda.md) |

**Trạng thái:** To Do · **Labels:** `member-a`, `e4-tiki-data` · **Mở khoá cho:** [A-10](A-10-select-for-labeling.md), [A-19](A-19-airflow-dag.md)

**Notebook:** `data-science/notebooks/tiki/03_cleaning_unified.ipynb`

## Bối cảnh
Lọc rỗng/trùng/quá ngắn/quá dài, che PII, đưa về `UnifiedReview`. Lần chạy thử: 38.274 → 13.762 review.

## Việc cần làm (checklist)
- [ ] Chạy `data-science/notebooks/tiki/03_cleaning_unified.ipynb`
- [ ] Quyết định giữ hay bỏ review ngắn có thông tin
- [ ] Kiểm tra tay 30 review sau làm sạch

## Input / Output (đường dẫn cụ thể)
- **Input:** `data/tiki/*.jsonl`
- **Output:** `data/processed/tiki_reviews.parquet`

## Definition of Done
- [ ] File parquet qua cell kiểm tra
- [ ] Báo cáo có bảng số dòng bị loại từng bước
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-09-tiki-cleaning.md`
