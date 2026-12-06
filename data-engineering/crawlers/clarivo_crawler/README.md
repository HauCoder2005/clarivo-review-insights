# clarivo_crawler

Thu thập sản phẩm và review từ Tiki, Shopee, Lazada cho `clarivo-review-insights`.

| Sàn | Cách lấy | Kết quả |
|---|---|---|
| Tiki | Gọi API JSON công khai của tiki.vn | `data/tiki/products.jsonl`, `data/tiki/reviews.jsonl` |
| Shopee, Lazada | Mở trang bằng Chromium (Playwright) và lưu HTML | `data/<sàn>/html/*.html`, `data/<sàn>/pages.jsonl` |

Mọi lệnh chạy từ **thư mục gốc repo**, trong venv:

```powershell
.venv\Scripts\Activate.ps1
python -m clarivo_crawler --help
```

## Tiki

```powershell
# Các danh mục "enabled": true trong tiki_crawler/categories.json
python -m clarivo_crawler tiki

# Chỉ định danh mục, số trang, xuất CSV
python -m clarivo_crawler tiki -c 1789 --max-pages 2 --max-review-pages 3 --format csv   # giới hạn số trang (mặc định lấy hết)

# Theo URL sản phẩm
python -m clarivo_crawler tiki --url "https://tiki.vn/...-p123456.html?spid=789"

# Chạy thử nhanh
python -m clarivo_crawler tiki --limit 3 --max-review-pages 1
```

## Shopee / Lazada

1. Thêm URL sản phẩm vào `shopee_crawler/urls.txt` hoặc `lazada_crawler/urls.txt` (mỗi dòng một URL).
2. (Nên làm) Đăng nhập một lần, phiên được giữ trong `.browser-profile/<sàn>`:
   ```powershell
   python -m clarivo_crawler login shopee
   ```
3. Lưu HTML:
   ```powershell
   python -m clarivo_crawler shopee
   python -m clarivo_crawler lazada --limit 5
   ```

Nếu trang yêu cầu đăng nhập hoặc xác minh, crawler tạm dừng để bạn tự xử lý trong cửa sổ trình duyệt rồi nhấn Enter.
Crawler không vượt captcha tự động.

## Tùy chọn chung

- `--delay MIN MAX`: nghỉ ngẫu nhiên giữa các request (mặc định 1–2.5 giây).
- `--limit N`: chỉ xử lý N sản phẩm/trang.
- `--fresh`: xóa `state.json`, crawl lại từ đầu. Mặc định chạy lại sẽ bỏ qua mục đã xong.
- `--data-dir DIR`: đổi thư mục lưu kết quả.
- `-v`: log chi tiết.

## Cấu trúc

- `core/`: phần dùng chung (settings, model, HTTP client có retry, writer JSONL/CSV, state để resume).
- `common/`: `SiteProfile` và `HtmlSaver` cho các sàn cần trình duyệt.
- `tiki_crawler/`: API, mapper JSON → model, crawler.
- `shopee_crawler/`, `lazada_crawler/`: profile (selector, dấu hiệu bị chặn) và `urls.txt`.
- `factory.py`: chọn crawler theo sàn. `cli.py`: dòng lệnh.
