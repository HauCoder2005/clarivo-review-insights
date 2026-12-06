# Notebooks

Toàn bộ notebook do **Hồ Văn Dinh** phụ trách. Mỗi notebook ứng với một task Jira (dự án CODESER), đánh số theo thứ tự công việc.

| Thư mục | Nội dung |
|---|---|
| `uit/` | Xử lý và phân tích UIT-ViSFD, xây tập huấn luyện, baseline |
| `tiki/` | Nhận bàn giao, EDA, làm sạch, chọn mẫu gắn nhãn, thống kê nhãn, chia tập dữ liệu Tiki |
| `compare/` | Đối chiếu UIT ↔ Tiki: map trường, nhiễu văn bản, domain shift |

Ô đầu tiên của mỗi notebook ghi **mã task, link Jira, người phụ trách, Mục tiêu, Đầu vào / Đầu ra, Các bước, Definition of Done** và nơi viết báo cáo (`docs/reports/ho-van-dinh/`). Logic xử lý nằm trong `shared/clarivo/`; notebook chỉ gọi hàm, hiển thị và giải thích. Ô `# TODO` là chỗ bạn tự làm.

## Nguyên tắc chung

- `rating` và `title` **không** dùng làm đầu vào mô hình (`title` do Tiki tự sinh theo số sao).
- Chia tập Tiki theo `product_id` (`GroupShuffleSplit` 60/20/20, seed 42); 200 câu vàng chỉ chọn từ sản phẩm thuộc tập test.
- Quy tắc làm sạch (D-08) áp dụng giống hệt cho UIT và Tiki.
- Không sửa file gốc trong `data/`; mọi bước ghi ra file khác. Đường dẫn đọc qua `get_path(...)` (`configs/paths.yaml`).

## Notebook ↔ task Jira

Chạy theo thứ tự trong từng bảng: notebook sau dùng đầu ra của notebook trước.

**UIT-ViSFD**

| # | Notebook | Task | Jira | Đầu ra chính |
|---|---|---|---|---|
| 1 | `uit/01_load_and_inspect.ipynb` | D-06 | [CODESER-21](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-21) | `data/uit/raw/{train,dev,test}.parquet` |
| 2 | `uit/02_eda.ipynb` | E-02 | [CODESER-22](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-22) | hình EDA UIT |
| 3 | `uit/03_label_parsing.ipynb` | P-02 | [CODESER-27](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-27) | `data/uit/processed/labels_{long,wide}.parquet` |
| 4 | `uit/04_text_normalization.ipynb` | P-01 | [CODESER-26](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-26) | `data/uit/processed/text_normalized.parquet` |
| 5 | `uit/05_build_training_sets.ipynb` | S-01 | [CODESER-34](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-34) | `qwen_*.jsonl`, `cls_*.parquet`, data card (phần UIT) |
| 6 | `uit/06_baseline_tfidf.ipynb` | M-01 | [CODESER-35](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-35) | `baseline_tfidf_metrics.csv`, hình F1 |

**Tiki** (cần `data/tiki/*.jsonl`, tải bằng `python scripts/data_sync.py pull tiki-raw`)

| # | Notebook | Task | Jira | Đầu ra chính |
|---|---|---|---|---|
| 1 | `tiki/01_intake.ipynb` | D-07 | [CODESER-61](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-61) | báo cáo kiểm tra toàn vẹn (không ghi dữ liệu) |
| 2 | `tiki/02_eda.ipynb` | E-03 | [CODESER-23](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-23) | hình EDA Tiki, kết luận về `title` |
| 3 | `tiki/03_cleaning_unified.ipynb` | P-03 | [CODESER-28](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-28) | `data/processed/tiki_reviews.parquet` |
| 4 | `tiki/04_select_for_labeling.ipynb` | L-02 | [CODESER-30](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-30) | `data/labeling/tiki_labeling_tasks.{json,csv}` |
| 5 | `tiki/05_label_stats.ipynb` | L-05b | [CODESER-57](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-57) | thống kê nhãn Tiki vs UIT |
| 6 | `tiki/06_build_training_sets.ipynb` | S-01 | [CODESER-34](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-34) | `data/splits/tiki_*.txt`, `data/training/tiki_*.{parquet,jsonl}` |

**So sánh UIT ↔ Tiki** (cần D-06 và D-07 xong)

| # | Notebook | Task | Jira | Đầu ra chính |
|---|---|---|---|---|
| 1 | `compare/01_field_mapping.ipynb` | D-08 | [CODESER-62](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-62) | bảng map trường → `UnifiedReview` |
| 2 | `compare/02_text_noise_audit.ipynb` | D-08 | [CODESER-62](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-62) | bảng nhiễu cả 2 nguồn, `D-08-cleaning-rules.md`, `configs/teencode.json` |
| 3 | `compare/03_domain_shift.ipynb` | E-04 | [CODESER-24](https://haucoderfullstack05-1794643953776.atlassian.net/browse/CODESER-24) | số liệu domain shift, danh sách từ mới cho P-01 |

## Cài đặt lần đầu

Mở terminal ở **thư mục gốc repo** (`clarivo-review-insights/`).

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
```

**Linux / macOS:**
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

`pip install -e .` cài package `clarivo` (thư mục `shared/clarivo`) ở chế độ editable: sửa code trong `shared/` là notebook thấy ngay sau khi Restart Kernel.

> **Python 3.15:** `underthesea` (tách từ tiếng Việt) chưa có bản cài sẵn cho 3.15 nên `requirements.txt` bỏ qua nó trên 3.15. Các notebook hiện tại không cần `underthesea`. Nếu muốn dùng, tạo venv bằng Python 3.13 hoặc 3.14.

## Mở notebook

```bash
jupyter lab
```
Hoặc mở file `.ipynb` trong VS Code và chọn kernel `.venv`.

## Gặp lỗi thường gặp

| Lỗi | Cách xử lý |
|---|---|
| `No module named 'clarivo'` | Chạy `pip install -e .` trong venv, rồi Restart Kernel |
| `Thiếu [...] trong data/uit/raw` | Chạy notebook `uit/01` trước |
| Không tải được Hugging Face | Notebook tự chuyển sang GitHub; nếu vẫn lỗi, kiểm tra mạng / proxy |
| Hình không lưu | Kiểm tra đang mở notebook từ trong repo (đường dẫn tính từ `configs/paths.yaml`) |

## Quy ước
- Không viết đường dẫn tuyệt đối; dùng `get_path("...")`.
- Trước khi commit: **Restart & Run All** để notebook chạy được từ đầu, rồi xoá output nếu file quá nặng.
- Dữ liệu trong `data/` không commit (đã có trong `.gitignore`).
