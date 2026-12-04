# Notebooks

| Thư mục | Người làm | Nội dung |
|---|---|---|
| `uit/` | **Member B** | Xử lý và phân tích UIT-ViSFD, xây tập huấn luyện, baseline |
| `tiki/` | **Member A** | EDA, làm sạch và chọn mẫu gắn nhãn từ dữ liệu Tiki |

Mỗi notebook có ô đầu tiên ghi rõ **Owner, Jira, Input, Output, Definition of Done** và nơi viết báo cáo. Logic xử lý nằm trong `src/clarivo/`; notebook chỉ gọi hàm, hiển thị và giải thích. Ô `# TODO (Member B)` / `# TODO (Member A)` là chỗ bạn tự phân tích.

## Thứ tự chạy

**Member B (UIT-ViSFD)**, chạy lần lượt vì notebook sau dùng output của notebook trước:

| # | Notebook | Task | Output |
|---|---|---|---|
| 1 | `uit/01_load_and_inspect.ipynb` | B-01 | `storage/uit/raw/{train,dev,test}.parquet` |
| 2 | `uit/02_eda.ipynb` | B-02 | hình trong `docs/reports/member-b/figures/` |
| 3 | `uit/03_label_parsing.ipynb` | B-03 | `storage/uit/processed/labels_{long,wide}.parquet` |
| 4 | `uit/04_text_normalization.ipynb` | B-04 | `storage/uit/processed/text_normalized.parquet` |
| 5 | `uit/05_build_training_sets.ipynb` | B-05 | `qwen_*.jsonl`, `cls_*.parquet`, data card |
| 6 | `uit/06_baseline_tfidf.ipynb` | B-06 | `baseline_tfidf_metrics.csv`, hình F1 |

**Member A (Tiki):** `tiki/01_tiki_eda` (A-08) → `tiki/02_tiki_cleaning` (A-09) → `tiki/03_select_for_labeling` (A-10). Cần có `storage/tiki/*.jsonl` (do crawler sinh ra).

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

`pip install -e .` cài package `clarivo` (thư mục `src/clarivo`) ở chế độ editable: sửa code trong `src/` là notebook thấy ngay sau khi Restart Kernel.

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
| `Thiếu [...] trong storage/uit/raw` | Chạy notebook `uit/01` trước |
| Không tải được Hugging Face | Notebook tự chuyển sang GitHub; nếu vẫn lỗi, kiểm tra mạng / proxy |
| Hình không lưu | Kiểm tra đang mở notebook từ trong repo (đường dẫn tính từ `configs/paths.yaml`) |

## Quy ước
- Không viết đường dẫn tuyệt đối; dùng `get_path("...")`.
- Trước khi commit: **Restart & Run All** để notebook chạy được từ đầu, rồi xoá output nếu file quá nặng.
- Dữ liệu trong `storage/` không commit (đã có trong `.gitignore`).
