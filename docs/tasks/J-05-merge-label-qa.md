# J-05 – Gộp & kiểm tra chất lượng tập nhãn Tiki

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Cả hai (A + B) | E5 – Gắn nhãn (CLV-? (chưa tạo)) | High | 1 ngày | [J-04](J-04-label-1500.md) |

**Trạng thái:** To Do · **Labels:** `joint`, `e5-labeling` · **Mở khoá cho:** [A-14](A-14-old-vs-new-data.md), [B-07](B-07-error-analysis.md)

## Bối cảnh
Tập nhãn Tiki là tập test 'dữ liệu mới' cho thí nghiệm A-14.

## Việc cần làm (checklist)
- [ ] Chuyển export Label Studio sang dạng long/wide giống UIT (`clarivo.data`)
- [ ] Kiểm tra phân bố nhãn, câu thiếu nhãn
- [ ] Chia train/test cho Tiki (giữ test cố định)
- [ ] Viết data card cho tập Tiki

## Input / Output (đường dẫn cụ thể)
- **Input:** Export Label Studio
- **Output:** `storage/tiki_labeled/` (thêm vào paths.yaml)

## Definition of Done
- [ ] Data card tập Tiki
- [ ] Tập test cố định, có seed
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/joint/J-05-merge-label-qa.md`
