# A-12 – Fine-tune Qwen3.5-2B (LoRA) trên UIT

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E6 – Mô hình (CLV-? (chưa tạo)) | High | 3 ngày | [B-05](B-05-training-sets.md) |

**Trạng thái:** To Do · **Labels:** `member-a`, `e6-model` · **Mở khoá cho:** [A-13](A-13-qwen-4b-qlora.md), [A-14](A-14-old-vs-new-data.md), [B-07](B-07-error-analysis.md), [A-15](A-15-mlflow-tracking.md)

## Bối cảnh
Mô hình chính: `Qwen/Qwen3.5-2B` (Apache 2.0), fine-tune LoRA để sinh JSON `[{"aspect", "polarity"}]`.

## Việc cần làm (checklist)
- [ ] Cài torch, transformers, peft, trl
- [ ] Huấn luyện LoRA trên `qwen_train.jsonl`, chọn checkpoint theo dev
- [ ] Viết hàm parse output JSON + đếm tỉ lệ output sai định dạng
- [ ] Đánh giá trên UIT test bằng cùng metric với baseline

## Input / Output (đường dẫn cụ thể)
- **Input:** `storage/uit/processed/qwen_*.jsonl`
- **Output:** Adapter LoRA trong `models/` (gitignored), metrics

## Definition of Done
- [ ] Macro F1 trên UIT test được ghi vào README
- [ ] Tỉ lệ JSON hỏng < 1%
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-12-qwen-2b-lora.md`
