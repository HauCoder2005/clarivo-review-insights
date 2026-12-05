# Kiến trúc hệ thống Clarivo

## Luồng tổng thể

```mermaid
flowchart LR
  subgraph Sources[Nguồn dữ liệu]
    T[Tiki API]
    SL[Shopee / Lazada HTML]
    U[UIT-ViSFD<br/>Hugging Face]
  end

  subgraph Collect[Thu thập]
    C["data-engineering/crawlers/clarivo_crawler/<br/>python -m clarivo_crawler"]
  end

  subgraph Store[Lưu trữ thô]
    R["data/tiki/*.jsonl<br/>data/&lt;sàn&gt;/html/<br/>data/uit/raw/"]
  end

  subgraph Process[Xử lý & chuẩn hoá]
    P["shared/clarivo/data + text<br/>data-science/notebooks/uit, data-science/notebooks/tiki"]
    PR["data/processed/<br/>data/uit/processed/"]
  end

  subgraph Label[Gắn nhãn]
    LS[Label Studio]
  end

  subgraph Train[Huấn luyện]
    Q["Qwen3.5-2B / 4B<br/>LoRA / QLoRA"]
    B["Baselines<br/>TF-IDF + LR, PhoBERT"]
  end

  REG[(MLflow<br/>tracking + registry)]
  API[FastAPI<br/>/predict /batch /health]
  UI[Next.js Dashboard]
  AF{{Airflow}}

  T --> C
  SL --> C
  C --> R
  U --> R
  R --> P --> PR
  PR --> LS --> PR
  PR --> Q
  PR --> B
  Q --> REG
  B --> REG
  REG --> API --> UI

  AF -. lên lịch .-> C
  AF -. lên lịch .-> P
  AF -. gọi .-> API
```

## Các bước

| Bước | Thành phần | Input | Output | Trạng thái |
|---|---|---|---|---|
| 1. Thu thập | `data-engineering/crawlers/clarivo_crawler/` (Tiki: API JSON; Shopee/Lazada: Playwright lưu HTML) | Danh mục / URL sản phẩm | `data/tiki/*.jsonl`, `data/<sàn>/html/` | Tiki: đã chạy · Shopee/Lazada: chưa có URL |
| 2. Tải tập có nhãn | `clarivo.data.uit_loader` | Hugging Face `visolex/ViSFD` | `data/uit/raw/*.parquet` | Có code + notebook |
| 3. Xử lý | `clarivo.data.*`, `clarivo.text.normalize` | Dữ liệu thô | `data/processed/tiki_reviews.parquet`, `data/uit/processed/*` | Có code + notebook |
| 4. Gắn nhãn | Label Studio | ~1.500 review đã chọn | Tập nhãn Tiki | Chưa làm (thiếu review điện thoại, xem A-10) |
| 5. Huấn luyện | Qwen3.5 LoRA/QLoRA; TF-IDF, PhoBERT | `qwen_*.jsonl`, `cls_*.parquet` | Adapter, metrics | Mới có baseline TF-IDF |
| 6. Quản lý model | MLflow | Run huấn luyện | Model đã đăng ký | Chưa làm |
| 7. Phục vụ | FastAPI + Docker | Review | `[{"aspect", "polarity"}]` | Chưa làm |
| 8. Hiển thị | Next.js | API | Báo cáo theo khía cạnh, thương hiệu, thời gian | Chưa làm |
| 9. Tự động hoá | Airflow | Lịch chạy | Dữ liệu và dự đoán mới | Chưa làm |

## Nguyên tắc
- **Code dùng chung ở `shared/clarivo/`**, notebook chỉ gọi hàm, hiển thị và giải thích.
- **Đường dẫn chỉ khai báo trong `configs/paths.yaml`**, đọc bằng `clarivo.config.get_path()`.
- **Dữ liệu thô chỉ đọc**: không sửa tay file trong `data/tiki/`; mọi bước làm sạch ghi ra thư mục khác.
- **Một tiến trình crawler cho một thư mục tại một thời điểm**: chạy song song sẽ ghi trùng dòng (đã xảy ra, xem `docs/data_dictionary.md`).
- **Schema chung `UnifiedReview`** để gộp nhiều nguồn; nhãn luôn là danh sách `AspectLabel(aspect, polarity)`.
