# A-11 – Baseline PhoBERT

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E6 – Mô hình (CLV-? (chưa tạo)) | Medium | 2 ngày | [B-05](B-05-training-sets.md) |

**Trạng thái:** To Do · **Labels:** `member-a`, `e6-model` · **Mở khoá cho:** —

## Bối cảnh
PhoBERT là mốc so sánh mạnh hơn TF-IDF cho tiếng Việt.

## Việc cần làm (checklist)
- [ ] Cài torch/transformers (CUDA cho RTX 5050)
- [ ] Fine-tune `vinai/phobert-base` multi-head (10 khía cạnh × 4 lớp)
- [ ] Đánh giá cùng cách với B-06

## Input / Output (đường dẫn cụ thể)
- **Input:** `storage/uit/processed/cls_*.parquet`
- **Output:** Model + metrics trong MLflow

## Definition of Done
- [ ] Bảng kết quả trên UIT test cùng định dạng B-06
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-11-baseline-phobert.md`
