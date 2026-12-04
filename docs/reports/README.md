# Báo cáo – Clarivo

Mỗi task khi xong phải có một báo cáo **trước khi** chuyển Jira sang Done.

## Quy tắc
- Viết bằng **tiếng Việt**, theo mẫu [`_template.md`](_template.md).
- Tên file: `<ID>-<slug>.md`, đúng như dòng "Báo cáo:" ở cuối file task. Ví dụ: `B-02-eda-uit.md`.
- Vị trí:
  - `member-a/`: task `A-xx`
  - `member-b/`: task `B-xx`
  - `joint/`: task `J-xx` (người tổng hợp ghi tên ở đầu báo cáo)
- Hình đặt trong `figures/` cạnh báo cáo (ví dụ `member-b/figures/uit_length.png`), chèn bằng đường dẫn tương đối: `![Độ dài câu](figures/uit_length.png)`.
- Mọi con số phải lấy từ notebook/code đã chạy; ghi rõ notebook nào, chạy ngày nào.
- Không dán dữ liệu cá nhân (tên người viết review, số điện thoại...) vào báo cáo.

## Nộp ở đâu
1. Lưu file vào đúng thư mục trên, commit cùng notebook đã chạy.
2. Dán link file báo cáo vào comment của issue Jira tương ứng.
3. Chuyển Jira sang **Review**, người còn lại đọc và góp ý, xong thì chuyển **Done**.
