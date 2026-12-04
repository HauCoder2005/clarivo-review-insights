# A-17 – Tối ưu suy luận (quantize / vLLM hoặc llama.cpp) + đo độ trễ

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E7 – API (CLV-? (chưa tạo)) | Low | 2 ngày | [A-16](A-16-fastapi.md) |

**Trạng thái:** To Do · **Labels:** `member-a`, `e7-api` · **Mở khoá cho:** —

## Bối cảnh
Chạy local trên 8GB VRAM cần tối ưu để dashboard phản hồi nhanh.

## Việc cần làm (checklist)
- [ ] Thử quantize (GGUF/llama.cpp hoặc AWQ/vLLM)
- [ ] Đo độ trễ p50/p95 và throughput
- [ ] So sánh F1 trước/sau quantize

## Input / Output (đường dẫn cụ thể)
- **Input:** Model A-15
- **Output:** Bảng benchmark

## Definition of Done
- [ ] Chọn cấu hình serving có số liệu chứng minh
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-17-inference-optimization.md`
