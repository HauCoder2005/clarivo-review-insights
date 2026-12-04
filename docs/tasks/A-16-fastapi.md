# A-16 – FastAPI: /predict, /batch, /health; Docker

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E7 – API (CLV-? (chưa tạo)) | Medium | 2 ngày | [A-15](A-15-mlflow-tracking.md) |

**Trạng thái:** To Do · **Labels:** `member-a`, `e7-api` · **Mở khoá cho:** [A-17](A-17-inference-optimization.md), [A-18](A-18-nextjs-dashboard.md), [A-19](A-19-airflow-dag.md)

## Bối cảnh
Dashboard và Airflow gọi mô hình qua API.

## Việc cần làm (checklist)
- [ ] `/predict` (1 review), `/batch` (nhiều review), `/health`
- [ ] Schema request/response dùng `AspectLabel`
- [ ] Dockerfile, test bằng pytest

## Input / Output (đường dẫn cụ thể)
- **Input:** Model từ MLflow
- **Output:** `api/`, `Dockerfile`

## Definition of Done
- [ ] `docker run` lên được, `/predict` trả JSON đúng schema
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-16-fastapi.md`
