# Tasks – Clarivo

Mỗi task là một file trong thư mục này, tên dạng `<ID>-<slug>.md`. File task là nguồn mô tả chính; Jira (project **CLV**) dùng để theo dõi trạng thái.

- `A-xx`: Member A (Huỳnh Hậu) · `B-xx`: Member B (Hồ Văn Dinh) · `J-xx`: làm chung
- Trạng thái: **To Do → In Progress → Review → Done**

## Quy trình nhận và đóng task
1. **Nhận:** chọn task có trạng thái To Do và các task phụ thuộc đã Done. Trên Jira: tự giao cho mình, chuyển sang In Progress. Sửa dòng **Trạng thái** trong file task.
2. **Làm:** theo checklist trong file task. Code dùng chung đặt trong `shared/clarivo/`, không nhồi logic vào notebook.
3. **Báo cáo:** viết báo cáo theo `docs/reports/_template.md`, lưu đúng đường dẫn ghi ở cuối file task.
4. **Review:** chuyển Jira sang Review, nhờ người còn lại xem báo cáo + kết quả.
5. **Đóng:** tick hết Definition of Done, chuyển Jira sang Done, cập nhật bảng dưới.

Không chuyển Done khi chưa có báo cáo.

## Epic

| Epic | Tên | Label Jira | Jira key |
|---|---|---|---|
| E1 | Setup & Docs | `e1-setup-docs` | CLV-? (chưa tạo) |
| E2 | Thu thập dữ liệu | `e2-data-collection` | CLV-? (chưa tạo) |
| E3 | Xử lý dữ liệu UIT-ViSFD | `e3-uit-data` | CLV-? (chưa tạo) |
| E4 | Xử lý dữ liệu Tiki | `e4-tiki-data` | CLV-? (chưa tạo) |
| E5 | Gắn nhãn | `e5-labeling` | CLV-? (chưa tạo) |
| E6 | Mô hình | `e6-model` | CLV-? (chưa tạo) |
| E7 | API | `e7-api` | CLV-? (chưa tạo) |
| E8 | Dashboard | `e8-dashboard` | CLV-? (chưa tạo) |
| E9 | Tự động hoá | `e9-automation` | CLV-? (chưa tạo) |
| E10 | Báo cáo & Demo | `e10-report-demo` | CLV-? (chưa tạo) |

## Bảng tổng hợp

| ID | Tên | Owner | Epic | Jira key | Trạng thái | File báo cáo |
|---|---|---|---|---|---|---|
| [A-01](A-01-repo-structure.md) | Chuẩn hoá cấu trúc repo, shared/clarivo, configs, pyproject | Member A | E1 | CLV-? (chưa tạo) | Review | `docs/reports/member-a/A-01-repo-structure.md` |
| [A-02](A-02-core-docs.md) | Viết README, architecture.md, data_dictionary.md | Member A | E1 | CLV-? (chưa tạo) | Review | `docs/reports/member-a/A-02-core-docs.md` |
| [A-03](A-03-env-guide-member-b.md) | Hướng dẫn môi trường cho Member B (venv, pip install -e ., Jupyter) | Member A | E1 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-03-env-guide-member-b.md` |
| [A-04](A-04-tiki-crawler.md) | Crawler Tiki API (đã xong – ghi nhận kết quả) | Member A | E2 | CLV-? (chưa tạo) | Done | `docs/reports/member-a/A-04-tiki-crawler.md` |
| [A-05](A-05-shopee-lazada-html.md) | Lưu HTML Shopee/Lazada + kiểm tra selector | Member A | E2 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-05-shopee-lazada-html.md` |
| [A-06](A-06-shopee-lazada-parser.md) | Parser Shopee/Lazada → UnifiedReview | Member A | E2 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-06-shopee-lazada-parser.md` |
| [A-07](A-07-new-sources-survey.md) | Khảo sát nguồn mới (Thế Giới Di Động, CellphoneS, FPT Shop, YouTube Data API) | Member A | E2 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-07-new-sources-survey.md` |
| [B-01](B-01-load-uit.md) | Tải & kiểm tra UIT-ViSFD | Member B | E3 | CLV-? (chưa tạo) | To Do | `docs/reports/member-b/B-01-load-uit.md` |
| [B-02](B-02-eda-uit.md) | EDA UIT-ViSFD | Member B | E3 | CLV-? (chưa tạo) | To Do | `docs/reports/member-b/B-02-eda-uit.md` |
| [B-03](B-03-label-parsing.md) | Parse nhãn long/wide | Member B | E3 | CLV-? (chưa tạo) | To Do | `docs/reports/member-b/B-03-label-parsing.md` |
| [B-04](B-04-text-normalization.md) | Chuẩn hoá văn bản + từ điển teencode | Member B | E3 | CLV-? (chưa tạo) | To Do | `docs/reports/member-b/B-04-text-normalization.md` |
| [B-05](B-05-training-sets.md) | Xây tập huấn luyện Qwen + classification, data card | Member B | E3 | CLV-? (chưa tạo) | To Do | `docs/reports/member-b/B-05-training-sets.md` |
| [B-06](B-06-baseline-tfidf.md) | Baseline TF-IDF + LR | Member B | E3 | CLV-? (chưa tạo) | To Do | `docs/reports/member-b/B-06-baseline-tfidf.md` |
| [A-08](A-08-tiki-eda.md) | EDA Tiki | Member A | E4 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-08-tiki-eda.md` |
| [A-09](A-09-tiki-cleaning.md) | Làm sạch & hợp nhất schema | Member A | E4 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-09-tiki-cleaning.md` |
| [A-10](A-10-select-for-labeling.md) | Chọn ~1.500 review điện thoại để gắn nhãn | Member A | E4 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-10-select-for-labeling.md` |
| [J-01](J-01-labeling-guideline.md) | Viết hướng dẫn gắn nhãn | Cả hai | E5 | CLV-? (chưa tạo) | To Do | `docs/reports/joint/J-01-labeling-guideline.md` |
| [J-02](J-02-label-studio-setup.md) | Cài Label Studio + import dữ liệu | Cả hai | E5 | CLV-? (chưa tạo) | To Do | `docs/reports/joint/J-02-label-studio-setup.md` |
| [J-03](J-03-agreement-round.md) | Vòng luyện 200 câu chung, đo Cohen's Kappa (mục tiêu ≥ 0.8) | Cả hai | E5 | CLV-? (chưa tạo) | To Do | `docs/reports/joint/J-03-agreement-round.md` |
| [J-04](J-04-label-1500.md) | Gắn nhãn ~1.500 câu (mỗi người ~750), dùng model pre-label rồi sửa | Cả hai | E5 | CLV-? (chưa tạo) | To Do | `docs/reports/joint/J-04-label-1500.md` |
| [J-05](J-05-merge-label-qa.md) | Gộp & kiểm tra chất lượng tập nhãn Tiki | Cả hai | E5 | CLV-? (chưa tạo) | To Do | `docs/reports/joint/J-05-merge-label-qa.md` |
| [A-11](A-11-baseline-phobert.md) | Baseline PhoBERT | Member A | E6 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-11-baseline-phobert.md` |
| [A-12](A-12-qwen-2b-lora.md) | Fine-tune Qwen3.5-2B (LoRA) trên UIT | Member A | E6 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-12-qwen-2b-lora.md` |
| [A-13](A-13-qwen-4b-qlora.md) | Thử Qwen3.5-4B (QLoRA) — tuỳ VRAM | Member A | E6 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-13-qwen-4b-qlora.md` |
| [A-14](A-14-old-vs-new-data.md) | Thí nghiệm 'dữ liệu cũ vs mới': train UIT → test Tiki; train UIT + Tiki → test Tiki | Member A | E6 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-14-old-vs-new-data.md` |
| [B-07](B-07-error-analysis.md) | Đánh giá & phân tích lỗi trên UIT test + Tiki test | Member B | E6 | CLV-? (chưa tạo) | To Do | `docs/reports/member-b/B-07-error-analysis.md` |
| [A-15](A-15-mlflow-tracking.md) | Theo dõi thí nghiệm bằng MLflow, xuất model cho serving | Member A | E6 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-15-mlflow-tracking.md` |
| [A-16](A-16-fastapi.md) | FastAPI: /predict, /batch, /health; Docker | Member A | E7 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-16-fastapi.md` |
| [A-17](A-17-inference-optimization.md) | Tối ưu suy luận (quantize / vLLM hoặc llama.cpp) + đo độ trễ | Member A | E7 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-17-inference-optimization.md` |
| [A-18](A-18-nextjs-dashboard.md) | Next.js dashboard | Member A | E8 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-18-nextjs-dashboard.md` |
| [A-19](A-19-airflow-dag.md) | Airflow DAG: crawl Tiki → clean → predict → cập nhật dashboard | Member A | E9 | CLV-? (chưa tạo) | To Do | `docs/reports/member-a/A-19-airflow-dag.md` |
| [J-06](J-06-final-report.md) | Báo cáo tổng kết dự án | Cả hai | E10 | CLV-? (chưa tạo) | To Do | `docs/reports/joint/J-06-final-report.md` |
| [J-07](J-07-demo-readme.md) | Video demo + README hoàn thiện (GIF, kết quả thật) | Cả hai | E10 | CLV-? (chưa tạo) | To Do | `docs/reports/joint/J-07-demo-readme.md` |

## Phụ thuộc chính

```mermaid
flowchart LR
  B01[B-01] --> B02[B-02] --> B03[B-03] --> B05[B-05] --> B06[B-06]
  B01 --> B04[B-04] --> B05
  A08[A-08] --> A09[A-09] --> A10[A-10] --> J02[J-02] --> J03[J-03] --> J04[J-04] --> J05[J-05]
  A07[A-07] --> A10
  J01[J-01] --> J03
  B05 --> A12[A-12] --> A14[A-14]
  J05 --> A14
  A12 --> B07[B-07]
  J05 --> B07
  A12 --> A15[A-15] --> A16[A-16] --> A18[A-18]
```
