# A-13 – Thử Qwen3.5-4B (QLoRA) — tuỳ VRAM

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E6 – Mô hình (CLV-? (chưa tạo)) | Low | 2 ngày | [A-12](A-12-qwen-2b-lora.md) |

**Trạng thái:** To Do · **Labels:** `member-a`, `e6-model` · **Mở khoá cho:** —

## Bối cảnh
`Qwen/Qwen3.5-4B` với QLoRA 4-bit có thể vừa 8GB VRAM với batch nhỏ + gradient checkpointing.

## Việc cần làm (checklist)
- [ ] Thử QLoRA 4-bit, đo VRAM đỉnh
- [ ] So sánh với 2B về F1 và độ trễ

## Input / Output (đường dẫn cụ thể)
- **Input:** Như A-12
- **Output:** Adapter + metrics

## Definition of Done
- [ ] Kết luận rõ có dùng 4B hay không (kèm số liệu VRAM, F1, độ trễ)
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-13-qwen-4b-qlora.md`
