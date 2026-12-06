# B-06 – Baseline TF-IDF + LR

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member B (Hồ Văn Dinh) | E3 – Xử lý dữ liệu UIT-ViSFD (CLV-? (chưa tạo)) | Medium | 1 ngày | [B-05](B-05-training-sets.md) |

**Trạng thái:** To Do · **Labels:** `member-b`, `e3-uit-data` · **Mở khoá cho:** —

**Notebook:** `data-science/notebooks/uit/06_baseline_tfidf.ipynb`

## Bối cảnh
Mốc so sánh đơn giản cho Qwen. Lần chạy thử ban đầu cho macro F1 ≈ 0,54 trên test (để tham khảo, cần chạy lại sau khi bổ sung teencode).

## Việc cần làm (checklist)
- [ ] Chạy `data-science/notebooks/uit/06_baseline_tfidf.ipynb`
- [ ] Phân tích ≥ 20 câu dự đoán sai
- [ ] Thử 1–2 cải tiến (n-gram ký tự, tách từ underthesea nếu cài được)

## Input / Output (đường dẫn cụ thể)
- **Input:** `data/uit/processed/cls_*.parquet`
- **Output:** `data/uit/processed/baseline_tfidf_metrics.csv`, hình F1

## Definition of Done
- [ ] Bảng P/R/F1 từng khía cạnh + macro F1 trên test trong báo cáo
- [ ] Số liệu được điền vào bảng kết quả của README
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-b/B-06-baseline-tfidf.md`
