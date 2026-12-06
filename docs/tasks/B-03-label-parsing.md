# B-03 – Parse nhãn long/wide

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member B (Hồ Văn Dinh) | E3 – Xử lý dữ liệu UIT-ViSFD (CLV-? (chưa tạo)) | High | 0,5 ngày | [B-02](B-02-eda-uit.md) |

**Trạng thái:** To Do · **Labels:** `member-b`, `e3-uit-data` · **Mở khoá cho:** [B-05](B-05-training-sets.md), [J-01](J-01-labeling-guideline.md)

**Notebook:** `data-science/notebooks/uit/03_label_parsing.ipynb`

## Bối cảnh
Nhãn gốc dạng chuỗi `{BATTERY#Negative};` cần chuyển sang bảng để huấn luyện.

## Việc cần làm (checklist)
- [ ] Chạy `data-science/notebooks/uit/03_label_parsing.ipynb`
- [ ] Xác nhận danh sách khía cạnh khớp `clarivo.aspects`
- [ ] Xem các ca OTHERS, ghi lại câu nhãn đáng ngờ

## Input / Output (đường dẫn cụ thể)
- **Input:** `data/uit/raw/*.parquet`
- **Output:** `data/uit/processed/labels_long.parquet`, `labels_wide.parquet`

## Definition of Done
- [ ] 2 file parquet qua được cell kiểm tra
- [ ] Danh sách câu nhãn đáng ngờ chuyển cho J-01
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-b/B-03-label-parsing.md`
