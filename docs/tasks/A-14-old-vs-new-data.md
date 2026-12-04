# A-14 – Thí nghiệm 'dữ liệu cũ vs mới': train UIT → test Tiki; train UIT + Tiki → test Tiki

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E6 – Mô hình (CLV-? (chưa tạo)) | High | 2 ngày | [A-12](A-12-qwen-2b-lora.md), [J-05](J-05-merge-label-qa.md) |

**Trạng thái:** To Do · **Labels:** `member-a`, `e6-model` · **Mở khoá cho:** [J-06](J-06-final-report.md)

## Bối cảnh
Câu hỏi nghiên cứu chính: mô hình học trên UIT (2019–2020, Thế Giới Di Động) có dùng tốt cho review Tiki hiện nay không, và thêm dữ liệu mới cải thiện bao nhiêu.

## Việc cần làm (checklist)
- [ ] Đánh giá mô hình A-12 trên tập test Tiki
- [ ] Train lại với UIT + Tiki train, đánh giá trên cùng tập test Tiki
- [ ] Phân tích khác biệt theo khía cạnh

## Input / Output (đường dẫn cụ thể)
- **Input:** Mô hình A-12, tập nhãn Tiki (J-05)
- **Output:** Bảng so sánh

## Definition of Done
- [ ] Bảng kết quả 2 cấu hình × (UIT test, Tiki test)
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-14-old-vs-new-data.md`
