# J-02 – Cài Label Studio + import dữ liệu

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Cả hai (A + B) | E5 – Gắn nhãn (CLV-? (chưa tạo)) | High | 0,5 ngày | [A-10](A-10-select-for-labeling.md) |

**Trạng thái:** To Do · **Labels:** `joint`, `e5-labeling` · **Mở khoá cho:** [J-03](J-03-agreement-round.md)

## Bối cảnh
Gắn nhãn bằng Label Studio chạy local, cấu hình theo 10 khía cạnh × 3 cực.

## Việc cần làm (checklist)
- [ ] `pip install label-studio` (môi trường riêng)
- [ ] Tạo labeling config: mỗi khía cạnh một nhóm Choices (none/positive/neutral/negative)
- [ ] Import `storage/labeling/tiki_labeling_tasks.json`
- [ ] Tạo 2 tài khoản, chia task theo cột `assignee`

## Input / Output (đường dẫn cụ thể)
- **Input:** `storage/labeling/tiki_labeling_tasks.json`
- **Output:** Project Label Studio, file config XML lưu tại `configs/label_studio.xml`

## Definition of Done
- [ ] Cả hai đăng nhập và thấy đúng task của mình
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/joint/J-02-label-studio-setup.md`
