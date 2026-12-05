# A-19 – Airflow DAG: crawl Tiki → clean → predict → cập nhật dashboard

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E9 – Tự động hoá (CLV-? (chưa tạo)) | Low | 3 ngày | [A-09](A-09-tiki-cleaning.md), [A-16](A-16-fastapi.md) |

**Trạng thái:** To Do · **Labels:** `member-a`, `e9-automation` · **Mở khoá cho:** —

## Bối cảnh
Tự động cập nhật dữ liệu mới định kỳ. Lưu ý: chỉ một tiến trình crawler ghi vào cùng thư mục tại một thời điểm.

## Việc cần làm (checklist)
- [ ] DAG với các task: crawl (resume), clean, predict qua API, ghi kết quả cho dashboard
- [ ] Chạy Airflow bằng Docker Compose
- [ ] Cảnh báo khi task lỗi

## Input / Output (đường dẫn cụ thể)
- **Input:** `data-engineering/crawlers/clarivo_crawler/`, `clarivo.data`, API
- **Output:** `airflow/dags/`

## Definition of Done
- [ ] DAG chạy end-to-end một lần thành công
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-19-airflow-dag.md`
