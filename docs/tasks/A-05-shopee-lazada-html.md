# A-05 – Lưu HTML Shopee/Lazada + kiểm tra selector

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E2 – Thu thập dữ liệu (CLV-? (chưa tạo)) | Medium | 1,5 ngày | — |

**Trạng thái:** To Do · **Labels:** `member-a`, `e2-data-collection` · **Mở khoá cho:** [A-06](A-06-shopee-lazada-parser.md)

## Bối cảnh
`python -m clarivo_crawler shopee|lazada` mở Chromium (profile riêng) và lưu HTML. `urls.txt` đang rỗng, selector chưa thử trên trang thật.

## Việc cần làm (checklist)
- [ ] Đăng nhập một lần: `python -m clarivo_crawler login shopee` / `lazada`
- [ ] Thêm 20–50 URL điện thoại vào `data-engineering/crawlers/clarivo_crawler/shopee_crawler/urls.txt`, `data-engineering/crawlers/clarivo_crawler/lazada_crawler/urls.txt`
- [ ] Chạy lưu HTML, kiểm tra phần review có trong HTML không (review tải lười)
- [ ] Cập nhật `wait_selectors` trong `profile.py` nếu cần

## Input / Output (đường dẫn cụ thể)
- **Input:** Danh sách URL
- **Output:** `data/shopee/html/`, `data/lazada/html/`, `pages.jsonl`

## Definition of Done
- [ ] Ít nhất 20 trang mỗi sàn có phần review trong HTML
- [ ] Không vượt captcha tự động; trang bị chặn được ghi nhận
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-05-shopee-lazada-html.md`
