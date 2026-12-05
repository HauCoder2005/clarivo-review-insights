# B-05 – Xây tập huấn luyện Qwen + classification, data card

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member B (Hồ Văn Dinh) | E3 – Xử lý dữ liệu UIT-ViSFD (CLV-? (chưa tạo)) | High | 1 ngày | [B-03](B-03-label-parsing.md), [B-04](B-04-text-normalization.md) |

**Trạng thái:** To Do · **Labels:** `member-b`, `e3-uit-data` · **Mở khoá cho:** [B-06](B-06-baseline-tfidf.md), [A-11](A-11-baseline-phobert.md), [A-12](A-12-qwen-2b-lora.md)

**Notebook:** `data-science/notebooks/uit/05_build_training_sets.ipynb`

## Bối cảnh
Tạo đúng định dạng đầu vào cho Qwen (instruction JSONL) và PhoBERT/baseline (wide), giữ split gốc để so sánh công bằng với bài báo.

## Việc cần làm (checklist)
- [ ] Chạy `data-science/notebooks/uit/05_build_training_sets.ipynb`
- [ ] Chọn cột văn bản cho Qwen (`comment` hay `text`) và giải thích
- [ ] Hoàn thiện `docs/reports/member-b/data_card_uit.md`

## Input / Output (đường dẫn cụ thể)
- **Input:** `data/uit/processed/` (text_normalized, labels_long, labels_wide)
- **Output:** `data/uit/processed/qwen_*.jsonl`, `cls_*.parquet`, data card

## Definition of Done
- [ ] 6 file đầu ra qua cell kiểm tra
- [ ] Data card không còn TODO
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-b/B-05-training-sets.md`
