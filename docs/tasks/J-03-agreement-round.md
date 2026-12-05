# J-03 – Vòng luyện 200 câu chung, đo Cohen's Kappa (mục tiêu ≥ 0.8)

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Cả hai (A + B) | E5 – Gắn nhãn (CLV-? (chưa tạo)) | High | 1 ngày | [J-02](J-02-label-studio-setup.md), [J-01](J-01-labeling-guideline.md) |

**Trạng thái:** To Do · **Labels:** `joint`, `e5-labeling` · **Mở khoá cho:** [J-04](J-04-label-1500.md)

## Bối cảnh
UIT-ViSFD đạt độ đồng thuận ≥ 0,8. Cần đạt mức tương tự trước khi gắn nhãn hàng loạt.

## Việc cần làm (checklist)
- [ ] Cả hai gắn độc lập 200 câu `assignee = both`
- [ ] Tính Cohen's Kappa theo từng khía cạnh (viết hàm trong `shared/clarivo/`)
- [ ] Họp thống nhất các câu lệch, cập nhật guideline
- [ ] Lặp lại nếu Kappa < 0,8

## Input / Output (đường dẫn cụ thể)
- **Input:** 200 câu chung
- **Output:** Bảng Kappa theo khía cạnh

## Definition of Done
- [ ] Kappa trung bình ≥ 0,8 (hoặc ghi rõ lý do và kế hoạch nếu chưa đạt)
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/joint/J-03-agreement-round.md`
