# B-04 – Chuẩn hoá văn bản + từ điển teencode

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member B (Hồ Văn Dinh) | E3 – Xử lý dữ liệu UIT-ViSFD (CLV-? (chưa tạo)) | Medium | 1 ngày | [B-01](B-01-load-uit.md) |

**Trạng thái:** To Do · **Labels:** `member-b`, `e3-uit-data` · **Mở khoá cho:** [B-05](B-05-training-sets.md)

**Notebook:** `notebooks/uit/04_text_normalization.ipynb`

## Bối cảnh
Review có teencode, emoji, ký tự kéo dài. Baseline TF-IDF cần văn bản chuẩn hoá; teencode dùng chung cho cả Tiki.

## Việc cần làm (checklist)
- [ ] Chạy `notebooks/uit/04_text_normalization.ipynb`
- [ ] Bổ sung ≥ 30 mục teencode vào `src/clarivo/text/teencode.py` (đọc ngữ cảnh trước)
- [ ] Kiểm tra trên cả mẫu Tiki

## Input / Output (đường dẫn cụ thể)
- **Input:** `storage/uit/raw/*.parquet`
- **Output:** `storage/uit/processed/text_normalized.parquet`, `src/clarivo/text/teencode.py`

## Definition of Done
- [ ] Bảng trước/sau 30 câu trong báo cáo
- [ ] Teencode mới không làm sai nghĩa câu (kiểm tra 20 ví dụ)
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-b/B-04-text-normalization.md`
