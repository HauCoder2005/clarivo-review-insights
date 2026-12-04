# A-15 – Theo dõi thí nghiệm bằng MLflow, xuất model cho serving

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E6 – Mô hình (CLV-? (chưa tạo)) | Medium | 1 ngày | [A-12](A-12-qwen-2b-lora.md) |

**Trạng thái:** To Do · **Labels:** `member-a`, `e6-model` · **Mở khoá cho:** [A-16](A-16-fastapi.md)

## Bối cảnh
Mọi lần train cần log tham số, metric, artifact để so sánh và tái lập.

## Việc cần làm (checklist)
- [ ] Chạy MLflow local (`mlruns/` gitignored)
- [ ] Log baseline, PhoBERT, Qwen
- [ ] Đăng ký model tốt nhất, merge LoRA nếu cần cho serving

## Input / Output (đường dẫn cụ thể)
- **Input:** Các script huấn luyện
- **Output:** MLflow tracking + model registry

## Definition of Done
- [ ] Mọi kết quả trong README truy được về một run MLflow
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-15-mlflow-tracking.md`
