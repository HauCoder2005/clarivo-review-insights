# B-04 – Chuẩn hoá văn bản + từ điển teencode

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member B (Hồ Văn Dinh) | E3 – Xử lý dữ liệu UIT-ViSFD (CLV-? (chưa tạo)) | Medium | 1 ngày | [B-01](B-01-load-uit.md) |

**Trạng thái:** To Do · **Labels:** `member-b`, `e3-uit-data` · **Mở khoá cho:** [B-05](B-05-training-sets.md)

**Notebook:** `data-science/notebooks/uit/04_text_normalization.ipynb`

## Bối cảnh
Review có teencode, emoji, ký tự kéo dài. Baseline TF-IDF cần văn bản chuẩn hoá; teencode dùng chung cho cả Tiki.

## Việc cần làm (checklist)
- [ ] Chạy `data-science/notebooks/uit/04_text_normalization.ipynb`
- [ ] Bổ sung ≥ 30 mục teencode vào `shared/clarivo/text/teencode.py` (đọc ngữ cảnh trước)
- [ ] Kiểm tra trên cả mẫu Tiki

## Input / Output (đường dẫn cụ thể)
- **Input:** `data/uit/raw/*.parquet`
- **Output:** `data/uit/processed/text_normalized.parquet`, `shared/clarivo/text/teencode.py`

## Definition of Done
- [ ] Bảng trước/sau 30 câu trong báo cáo
- [ ] Teencode mới không làm sai nghĩa câu (kiểm tra 20 ví dụ)
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-b/B-04-text-normalization.md`
