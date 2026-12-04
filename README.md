# Clarivo

**Turn thousands of reviews into crystal-clear insights.**

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-TBD-lightgrey)
![Status](https://img.shields.io/badge/status-in%20development-orange)

Clarivo is an **aspect-based sentiment analysis (ABSA)** platform for Vietnamese e-commerce reviews. Feed it product reviews and it tells you what customers praise or complain about for each aspect (battery, camera, price, delivery...), per brand, over time.

---

## 1. Problem & Solution

**Problem.** A phone shop on Tiki has 3,000 reviews. The average rating is 4.6★, yet sales of one model are dropping. Reading every review is impossible, and the star rating hides the details: "*great screen, but the battery dies by noon*" is still a 4★ review.

**Solution.** Clarivo reads every review and extracts structured opinions:

```text
"Màn hình đẹp, nhưng pin tụt nhanh quá, giao hàng thì nhanh"
→ [{"aspect": "SCREEN",  "polarity": "positive"},
   {"aspect": "BATTERY", "polarity": "negative"},
   {"aspect": "SER&ACC", "polarity": "positive"}]
```

Aggregated over thousands of reviews, the shop owner sees immediately: *battery complaints for model X doubled since last month*.

## 2. Features

- **Aspect-level analysis**: positive / neutral / negative for 10 aspects per review
- **Brand view**: compare how customers perceive brands on each aspect
- **Time trends**: aspect sentiment by week / month
- **Complaint spike alerts**: flag aspects whose negative share jumps suddenly
- **Comparison**: product vs product, source vs source (Tiki, Shopee, Lazada)

## 3. System Architecture

```mermaid
flowchart LR
  subgraph Sources
    T[Tiki API]
    SL[Shopee / Lazada HTML]
    U[UIT-ViSFD<br/>Hugging Face]
  end
  C["Crawler<br/>python -m crawler"]
  R["storage/raw<br/>(jsonl, html, parquet)"]
  P["Processing &<br/>Normalization<br/>src/clarivo"]
  L["Labeling<br/>Label Studio"]
  TR["Training<br/>Qwen3.5 LoRA/QLoRA<br/>+ baselines"]
  M[("Model registry<br/>MLflow")]
  API["FastAPI<br/>/predict /batch /health"]
  D["Next.js<br/>Dashboard"]
  AF{{Airflow}}

  T --> C
  SL --> C
  C --> R
  U --> R
  R --> P --> L --> TR
  P --> TR
  TR --> M --> API --> D
  AF -. schedules .-> C
  AF -. schedules .-> P
  AF -. calls .-> API
```

More detail: [docs/architecture.md](docs/architecture.md).

## 4. How it works

| Step | Input | Output | Status |
|---|---|---|---|
| **Crawl**: `crawler/` calls Tiki's public JSON API; for Shopee/Lazada it saves product pages with Playwright | Category ids / product URLs | `storage/tiki/*.jsonl`, `storage/<site>/html/` | Tiki ✅ · Shopee/Lazada 🟡 |
| **Load labeled data**: `clarivo.data.uit_loader` downloads UIT-ViSFD | Hugging Face `visolex/ViSFD` | `storage/uit/raw/*.parquet` | ✅ |
| **Process & normalize**: dedupe, filter empty/short/long reviews, mask PII, NFC, teencode, map to `UnifiedReview` | Raw data | `storage/processed/`, `storage/uit/processed/` | ✅ code + notebooks |
| **Label**: annotate ~1,500 new Tiki reviews in Label Studio, 200 shared items for Cohen's κ | Sampled reviews | Labeled Tiki set | ⏳ |
| **Train**: fine-tune Qwen3.5 with LoRA to generate JSON; train baselines | `qwen_*.jsonl`, `cls_*.parquet` | Adapters, metrics | 🟡 TF-IDF baseline only |
| **Register**: log runs and models in MLflow | Training runs | Registered model | ⏳ |
| **Serve**: FastAPI wraps the model | Review text | `[{"aspect", "polarity"}]` | ⏳ |
| **Visualize**: Next.js dashboard | API results | Aspect / brand / time reports | ⏳ |
| **Automate**: Airflow DAG crawl → clean → predict → refresh dashboard | Schedule | Fresh insights | ⏳ |

## 5. Data sources

| Source | How | Size (surveyed 2026-12-04) | Labeled | Purpose |
|---|---|---|---|---|
| **UIT-ViSFD** | Hugging Face `visolex/ViSFD` (fallback: GitHub `LuongPhan/UIT-ViSFD`) | 11,122 phone comments (train 7,786 / dev 1,112 / test 2,224) | ✅ 10 aspects × 3 polarities | Main training set |
| **Tiki** | Public JSON API via `python -m crawler tiki` | 38,274 unique reviews, 783 products (17,584 with text; 13,762 after cleaning) | ❌ | New-domain evaluation, labeling pool, trends |
| **Shopee / Lazada** | Product pages saved with Playwright | Not collected yet | ❌ | Cross-source comparison |

Notes on the Tiki data: the raw files contain duplicate lines (67,415 review lines → 38,274 unique) because two crawler processes once wrote to the same folder; loaders dedupe on read. Most reviews come from the laptop/accessories category; the phone category has only 154 usable reviews after cleaning, so additional phone data is needed for labeling (task [A-07](docs/tasks/A-07-new-sources-survey.md), [A-10](docs/tasks/A-10-select-for-labeling.md)). Full schema: [docs/data_dictionary.md](docs/data_dictionary.md).

## 6. Aspect & label schema

Labels follow UIT-ViSFD (verified against the dataset):

| Aspect | Covers |
|---|---|
| `SCREEN` | Display quality, brightness, touch |
| `CAMERA` | Photo / video quality |
| `FEATURES` | Fingerprint, Face ID, Wi-Fi, signal, speakers, software features |
| `BATTERY` | Battery life, charging |
| `PERFORMANCE` | Speed, gaming, lag, heat during use |
| `STORAGE` | Internal storage, memory card |
| `DESIGN` | Look, build, materials, colors |
| `PRICE` | Price, value for money |
| `GENERAL` | Overall opinion |
| `SER&ACC` | Service, store staff, delivery, warranty, accessories |

Polarities: `positive`, `neutral`, `negative`. A review that mentions none of the aspects maps to `[]` (tagged `OTHERS` in the original data).

**Model input/output (instruction format):**

```json
{
  "instruction": "Phân tích cảm xúc theo khía cạnh cho review sản phẩm dưới đây. Trả về một mảng JSON ...",
  "input": "Pin kém còn lại miễn chê mua 8/3/2019 tình trạng pin còn 88%",
  "output": "[{\"aspect\":\"BATTERY\",\"polarity\":\"negative\"},{\"aspect\":\"GENERAL\",\"polarity\":\"positive\"}]"
}
```

Labeling rules: [docs/labeling_guideline.md](docs/labeling_guideline.md).

## 7. Model

**Main model: [`Qwen/Qwen3.5-2B`](https://huggingface.co/Qwen/Qwen3.5-2B)** fine-tuned with LoRA; [`Qwen/Qwen3.5-4B`](https://huggingface.co/Qwen/Qwen3.5-4B) with QLoRA if it fits in VRAM (target machine: RTX 5050, 8 GB).

Why Qwen:
- **Structured output**: generates the JSON list directly, no per-aspect classifier heads
- **Multiple aspects per sentence**: handled naturally by generation (UIT-ViSFD averages ~3 aspects per comment)
- **Easy to extend**: adding a new aspect or product category means changing the instruction and data, not the architecture
- **Apache 2.0** license
- **Runs locally**: 2B with LoRA (or 4B with 4-bit QLoRA) fits in 8 GB VRAM

**Baselines:** TF-IDF + Logistic Regression (two steps per aspect: mentioned? → polarity) and PhoBERT (`vinai/phobert-base`).

| Model | UIT test macro F1 | Tiki test macro F1 | Notes |
|---|---|---|---|
| TF-IDF + LR | 0.538 (preliminary) | TBD | First run of `notebooks/uit/06`, before teencode extension |
| PhoBERT-base | TBD | TBD | |
| Qwen3.5-2B + LoRA | TBD | TBD | |
| Qwen3.5-4B + QLoRA | TBD | TBD | If VRAM allows |

## 8. Repository structure

```text
clarivo-review-insights/
├── crawler/                  # Data collection (Tiki API, Shopee/Lazada HTML). python -m crawler
│   ├── core/                 #   settings, models, HTTP client with retry, writers, resume state
│   ├── common/               #   site profiles + Playwright HTML saver
│   ├── tiki_crawler/         #   Tiki API, mapper, crawler, categories.json
│   ├── shopee_crawler/       #   profile + urls.txt
│   └── lazada_crawler/       #   profile + urls.txt
├── src/clarivo/              # Shared library (pip install -e .)
│   ├── config.py             #   reads configs/paths.yaml → absolute paths
│   ├── aspects.py            #   Aspect / Polarity enums (UIT-ViSFD)
│   ├── schemas.py            #   UnifiedReview, AspectLabel
│   ├── text/                 #   normalize.py, teencode.py
│   ├── data/                 #   uit_loader, uit_labels, tiki_loader, sampling, export
│   └── baselines/            #   TF-IDF + LR baseline
├── configs/paths.yaml        # Every data path in one place
├── notebooks/
│   ├── uit/                  # Member B: UIT-ViSFD pipeline (01 → 06)
│   └── tiki/                 # Member A: Tiki EDA, cleaning, sampling for labeling
├── docs/
│   ├── architecture.md
│   ├── data_dictionary.md
│   ├── labeling_guideline.md
│   ├── tasks/                # One file per task (A-xx, B-xx, J-xx) + summary table
│   └── reports/              # Task reports (member-a, member-b, joint) + template
├── storage/                  # Data (gitignored): tiki/, uit/, processed/, labeling/
├── pyproject.toml
└── requirements.txt
```

## 9. Getting started

```bash
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1   |   Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
playwright install chromium        # only needed for Shopee/Lazada
```

> Python 3.15: `underthesea` has no wheel yet and is skipped automatically; current notebooks do not need it.

**Crawl data** (run from the repo root, one crawler process per output folder at a time):

```bash
python -m crawler --help
python -m crawler tiki -c 1789                       # one Tiki category, all pages and reviews
python -m crawler tiki --limit 5 --max-review-pages 1  # quick test
python -m crawler login shopee                       # log in once, session kept in .browser-profile/
python -m crawler shopee                             # save HTML for URLs in crawler/shopee_crawler/urls.txt
```

See [crawler/README.md](crawler/README.md) for all options.

**Run notebooks:**

```bash
jupyter lab
```

Open `notebooks/uit/01_load_and_inspect.ipynb` first. Order and setup details: [notebooks/README.md](notebooks/README.md).

## 10. Team workflow

| Member | Responsibilities |
|---|---|
| **Member A** (Huỳnh Hậu) | Data collection, data engineering, Tiki processing, model training, API, dashboard, Airflow |
| **Member B** | UIT-ViSFD processing and analysis, text normalization, train/dev/test sets, baselines |
| **Both** | Labeling guideline, labeling ~1,500 Tiki reviews, model evaluation, final report |

- Tasks: [docs/tasks/](docs/tasks/README.md), one Markdown file per task, mirrored in Jira project **CLV**
- Reports: [docs/reports/](docs/reports/README.md), every task needs a report before it is marked Done
- Flow: To Do → In Progress → Review → Done

## 11. Data ethics

- For **research and education only**; no commercial use of collected reviews.
- **Anonymization**: reviewer names are dropped during processing; phone numbers, emails and URLs are masked.
- **Respect sources**: polite request rates with random delays, no CAPTCHA bypassing, follow each site's terms of service.
- **Raw data is not redistributed**: `storage/` is gitignored.
- **Citation**: UIT-ViSFD must be cited when used:

> Luc Phan, L., Huynh Pham, P., Thi-Thanh Nguyen, K., Khai Huynh, S., Thi Nguyen, T., Thanh Nguyen, L., Van Huynh, T., & Van Nguyen, K. (2021). *SA2SL: From Aspect-Based Sentiment Analysis to Social Listening System for Business Intelligence.* KSEM 2021, LNCS 12816, pp. 647–658. Springer.

## 12. Roadmap

- **E1 Setup & Docs**
  - [x] Repo structure, `src/clarivo`, configs, docs
  - [ ] Environment guide verified on Member B's machine
- **E2 Data collection**
  - [x] Tiki API crawler
  - [ ] Shopee/Lazada HTML + parser
  - [ ] Survey new phone-review sources
- **E3 UIT-ViSFD processing**
  - [x] Pipeline notebooks 01–06 (scaffolded)
  - [ ] Analysis and reports by Member B
- **E4 Tiki processing**
  - [x] EDA / cleaning / sampling notebooks
  - [ ] Enough phone reviews for labeling
- **E5 Labeling**
  - [ ] Guideline, Label Studio, κ ≥ 0.8 on 200 shared items, ~1,500 labeled reviews
- **E6 Modeling**
  - [ ] PhoBERT baseline
  - [ ] Qwen3.5-2B LoRA
  - [ ] Qwen3.5-4B QLoRA
  - [ ] Old vs new data experiment
  - [ ] Error analysis, MLflow
- **E7 API**
  - [ ] FastAPI + Docker, inference optimization
- **E8 Dashboard**
  - [ ] Next.js dashboard
- **E9 Automation**
  - [ ] Airflow DAG
- **E10 Report & demo**
  - [ ] Final report, demo video

## 13. Team & License

- **Huỳnh Hậu**: Member A
- **Member B**: TBD

License: TBD. UIT-ViSFD keeps its own license and citation requirements; Qwen3.5 models are Apache 2.0.

---

## Tóm tắt (Tiếng Việt)

**Clarivo** phân tích cảm xúc theo khía cạnh cho review TMĐT tiếng Việt: cho biết khách khen/chê gì ở pin, camera, giá, giao hàng... theo thương hiệu và theo thời gian.

- **Dữ liệu:** UIT-ViSFD (11.122 bình luận có nhãn) để huấn luyện; 38.274 review Tiki (sau bỏ trùng) để đánh giá trên dữ liệu mới và gắn nhãn thêm.
- **Mô hình chính:** `Qwen/Qwen3.5-2B` fine-tune LoRA, sinh JSON `[{"aspect", "polarity"}]`; baseline TF-IDF + LR và PhoBERT.
- **Nhóm:** Member A lo thu thập dữ liệu, huấn luyện, API, dashboard; Member B lo dữ liệu UIT-ViSFD và baseline. Task ở `docs/tasks/`, báo cáo ở `docs/reports/`, theo dõi trên Jira project CLV.
- **Bắt đầu:** tạo venv → `pip install -r requirements.txt` → `pip install -e .` → mở `notebooks/uit/01_load_and_inspect.ipynb`.
