# Data dictionary

Số liệu khảo sát ngày 2026-12-04 trên máy của Member A. Chạy lại `data-science/notebooks/tiki/01_tiki_eda.ipynb` và `data-science/notebooks/uit/01_load_and_inspect.ipynb` để cập nhật.

## 1. Tiki (dữ liệu thô do crawler sinh ra)

### Tổng quan

| | Dòng trong file | Sau bỏ trùng theo id |
|---|---|---|
| `data/tiki/reviews.jsonl` | 67.415 | **38.274** review |
| `data/tiki/products.jsonl` | 1.145 | **783** sản phẩm (372 sản phẩm có review) |

**Dòng trùng:** 362 sản phẩm được ghi 2 lần, cách nhau 1–2 giây, do hai tiến trình crawler cùng ghi vào một thư mục. `clarivo.data.tiki_loader` bỏ trùng khi đọc, không sửa file gốc.

**Phạm vi đã cào:**

| Danh mục | Tên | Sản phẩm | Review (sau bỏ trùng) | Có nội dung | ≥ 3 từ |
|---|---|---|---|---|---|
| 1789 | Điện Thoại - Máy Tính Bảng | 112 / 112 | 531 | 204 | 160 |
| 1846 | Laptop - Máy Vi Tính - Linh kiện | 671 / 2000 (API giới hạn 2000) | 37.743 | 17.380 | 14.318 |
| 1882 | Điện Gia Dụng | chưa cào | | | |
| 1815 | Thiết Bị Số - Phụ Kiện Số | chưa cào | | | |

Danh mục 1789 chủ yếu là điện thoại bàn (Panasonic), máy đọc sách (Kindle) và vài điện thoại di động; API danh mục chỉ trả về sản phẩm đang bán.

**Phân bố (38.274 review):**
- Số sao: 1★ 1.053 · 2★ 442 · 3★ 1.022 · 4★ 4.809 · 5★ 30.948 (80,9% là 5★)
- Có nội dung chữ: 17.584 (45,9%); phần còn lại chỉ chấm sao
- Thời gian `created_at`: 2014-12-17 → 2026-12-01; nhiều nhất 2020 (7.858), 2021 (14.231), 2022 (8.164)
- Độ dài (review có nội dung): trung vị 10 từ, p90 35 từ, lớn nhất 663 từ; 3.106 review < 3 từ; 14 review > 250 từ
- 149 thương hiệu; nhiều sản phẩm nhất: TP-Link, Samsung, Xiaomi

**Sau làm sạch** (`data-science/notebooks/tiki/02_tiki_cleaning.ipynb`): 38.274 → bỏ rỗng 17.584 → bỏ < 3 từ 14.478 → bỏ > 250 từ 14.464 → bỏ trùng nội dung **13.762**. Trong đó danh mục 1789 còn **154** review.

### Schema `reviews.jsonl`

| Trường | Kiểu | Ý nghĩa |
|---|---|---|
| `platform` | str | Luôn là `tiki` |
| `review_id` | str | Id review trên Tiki |
| `product_id` | str | Id sản phẩm (khóa nối với `products.jsonl`) |
| `rating` | int | Số sao 1–5 |
| `title` | str | Tiêu đề Tiki tự sinh theo số sao ("Cực kì hài lòng"), **không dùng làm văn bản** |
| `content` | str | Nội dung review (có thể rỗng) |
| `author` | str \| null | Tên người viết, **thông tin cá nhân: không đưa vào dữ liệu đã xử lý** |
| `created_at` | str (ISO 8601, UTC) | Thời điểm viết review |
| `thank_count` | int | Số lượt "cảm ơn" |
| `images` | list[str] | URL ảnh đính kèm |
| `attributes` | list[str] | Phân loại đã mua, ví dụ `"Màu sắc: Đen"`, `"Bộ nhớ: 256GB"` |
| `crawled_at` | str | Thời điểm cào |

### Schema `products.jsonl`

| Trường | Kiểu | Ý nghĩa |
|---|---|---|
| `platform` | str | `tiki` |
| `product_id` | str | Id sản phẩm |
| `name` | str | Tên sản phẩm |
| `url` | str | Link sản phẩm |
| `price`, `original_price` | int | Giá bán, giá gốc (VND) |
| `rating_average` | float/int | Điểm trung bình trên Tiki |
| `review_count` | int | Số review Tiki báo |
| `brand` | str | Thương hiệu |
| `seller` | null | Hiện luôn rỗng khi cào theo danh mục |
| `category_id` | str | Danh mục đã cào (xem `data-engineering/crawlers/clarivo_crawler/tiki_crawler/categories.json`) |
| `spid` | str | Id sản phẩm của người bán |
| `crawled_at` | str | Thời điểm cào |

## 2. UIT-ViSFD

Nguồn: Hugging Face [`visolex/ViSFD`](https://huggingface.co/datasets/visolex/ViSFD) (một split, cột `type` = train/dev/test); dự phòng GitHub [`LuongPhan/UIT-ViSFD`](https://github.com/LuongPhan/UIT-ViSFD). Bình luận về điện thoại từ Thế Giới Di Động.

| Split | Số dòng (thực tế = bài báo) |
|---|---|
| train | 7.786 |
| dev | 1.112 |
| test | 2.224 |
| **tổng** | **11.122** |

Không có bình luận trùng, không rò rỉ giữa các split.

### Schema (sau `clarivo.data.uit_loader`)

| Cột | Kiểu | Ý nghĩa |
|---|---|---|
| `comment_id` | str | `<split>_<index>`, duy nhất |
| `split` | str | train / dev / test |
| `index` | int | Chỉ số gốc trong split |
| `comment` | str | Bình luận |
| `n_star` | int | Số sao |
| `date_time` | str | Thời gian, định dạng không thống nhất ("2 tuần trước", "14/09/2019") |
| `label` | str | Nhãn gốc, ví dụ `{BATTERY#Negative};{GENERAL#Positive};{OTHERS};` |

### Nhãn (đếm trên toàn bộ 11.122 câu)

| Khía cạnh | Positive | Neutral | Negative |
|---|---|---|---|
| BATTERY | 2.884 | 492 | 1.746 |
| CAMERA | 1.749 | 395 | 886 |
| DESIGN | 1.408 | 117 | 438 |
| FEATURES | 1.100 | 283 | 2.351 |
| GENERAL | 5.159 | 407 | 1.370 |
| PERFORMANCE | 3.182 | 552 | 2.160 |
| PRICE | 843 | 1.608 | 431 |
| SCREEN | 712 | 85 | 542 |
| SER&ACC | 1.999 | 147 | 732 |
| STORAGE | 88 | 15 | 29 |

`OTHERS` (không có cực) xuất hiện 2.458 lần. Câu không có khía cạnh nào trong 10 cái: train 115, dev 18, test 37. Trung bình ~3 khía cạnh/câu.

### File đã xử lý (`data/uit/processed/`)

| File | Nội dung |
|---|---|
| `labels_long.parquet` | `comment_id, split, aspect, polarity` |
| `labels_wide.parquet` | `comment_id, split, others, conflict` + 10 cột khía cạnh (`none/positive/neutral/negative`) |
| `text_normalized.parquet` | `comment_id, split, comment, text` (`text` = đã chuẩn hoá) |
| `qwen_{split}.jsonl` | `{"id", "instruction", "input", "output"}`, `output` là chuỗi JSON |
| `cls_{split}.parquet` | `comment_id, split, text` + 10 cột khía cạnh |

## 3. Schema hợp nhất `UnifiedReview` (`clarivo.schemas`)

| Trường | Kiểu | Ghi chú |
|---|---|---|
| `review_id` | str | `<source>:<id gốc>`, duy nhất toàn dự án |
| `source` | str | `tiki`, `uit`, `shopee`, `lazada`... |
| `text` | str | Nội dung đã làm sạch cơ bản (che PII, bỏ URL), chưa chữ thường |
| `rating` | int \| null | |
| `created_at` | str \| null | ISO 8601 UTC |
| `product_id`, `product_name`, `brand`, `category_id` | str \| null | |
| `split` | str \| null | train/dev/test nếu có |
| `labels` | list[`AspectLabel`] | `{"aspect": "BATTERY", "polarity": "negative"}` |

Không lưu tên người viết, số điện thoại, email.
