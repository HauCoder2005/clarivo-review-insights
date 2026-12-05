<a id="readme-top"></a>

<div align="center">

<img src="docs/assets/banner.svg" alt="Clarivo – Turn thousands of reviews into crystal-clear insights" width="100%">

<br>

<p>
  <a href="#quick-start"><img src="https://img.shields.io/badge/python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+"></a>
  <a href="https://huggingface.co/Qwen/Qwen3.5-2B"><img src="https://img.shields.io/badge/model-Qwen3.5--2B-6D28D9?style=for-the-badge&logo=huggingface&logoColor=white" alt="Model Qwen3.5-2B"></a>
  <a href="https://huggingface.co/datasets/visolex/ViSFD"><img src="https://img.shields.io/badge/dataset-UIT--ViSFD-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Dataset UIT-ViSFD"></a>
  <img src="https://img.shields.io/badge/status-in%20development-F59E0B?style=for-the-badge" alt="Status: in development">
  <img src="https://img.shields.io/badge/license-TBD-64748B?style=for-the-badge" alt="License TBD">
</p>

<p>
  <a href="#why-clarivo"><b>Why</b></a> ·
  <a href="#features"><b>Features</b></a> ·
  <a href="#architecture"><b>Architecture</b></a> ·
  <a href="#quick-start"><b>Quick start</b></a> ·
  <a href="docs/"><b>Docs</b></a> ·
  <a href="docs/tasks/README.md"><b>Tasks</b></a> ·
  <a href="#tom-tat-tieng-viet"><b>Tiếng Việt</b></a>
</p>

</div>

<br>

<table align="center">
  <tr>
    <td align="center" width="25%"><h3>11,122</h3><sub>labeled phone reviews<br>(UIT-ViSFD)</sub></td>
    <td align="center" width="25%"><h3>38,274</h3><sub>Tiki reviews collected<br>(unique)</sub></td>
    <td align="center" width="25%"><h3>10</h3><sub>product aspects</sub></td>
    <td align="center" width="25%"><h3>3</h3><sub>sentiment polarities</sub></td>
  </tr>
</table>

<br>

**Clarivo** is an **aspect-based sentiment analysis (ABSA)** platform for Vietnamese e-commerce reviews. Feed it product reviews and it tells you what customers praise or complain about, aspect by aspect (battery, camera, price, delivery...), per brand, over time.

---

<a id="why-clarivo"></a>

## <img src="docs/assets/icons/lightbulb.svg" width="28" height="28" alt=""> Why Clarivo

> A phone shop on Tiki has **3,000 reviews** and a **4.6★** average, yet sales of one model keep dropping.
> Nobody can read 3,000 reviews, and the star rating hides the details: *"great screen, but the battery dies by noon"* is still a 4★ review.

Clarivo reads every review and turns it into structured opinions:

<table>
<tr>
<th width="45%"><img src="docs/assets/icons/message-square-text.svg" width="18" height="18" alt=""> Review in</th>
<th width="55%"><img src="docs/assets/icons/chart-column.svg" width="18" height="18" alt=""> Insight out</th>
</tr>
<tr>
<td>
<p><i>"Màn hình đẹp, nhưng pin tụt nhanh quá, giao hàng thì nhanh"</i></p>
<p><sub>"Beautiful screen, but the battery drains way too fast; delivery was quick"</sub></p>
</td>
<td>

```json
[
  {"aspect": "SCREEN",  "polarity": "positive"},
  {"aspect": "BATTERY", "polarity": "negative"},
  {"aspect": "SER&ACC", "polarity": "positive"}
]
```

</td>
</tr>
</table>

Aggregated over thousands of reviews, the shop owner sees at a glance: **battery complaints for model X doubled since last month.**

<p align="right"><a href="#readme-top">↑ back to top</a></p>

<a id="features"></a>

## <img src="docs/assets/icons/sparkles.svg" width="28" height="28" alt=""> Features

<table>
<tr>
<td width="33%" valign="top">

<h3><img src="docs/assets/icons/target.svg" width="22" height="22" alt=""> Aspect-level sentiment</h3>
<p>Positive / neutral / negative for 10 aspects in every review, not one score per review.</p>
</td>
<td width="33%" valign="top">

<h3><img src="docs/assets/icons/tag.svg" width="22" height="22" alt=""> Brand comparison</h3>
<p>See how customers perceive each brand on battery, camera, price and service.</p>
</td>
<td width="33%" valign="top">

<h3><img src="docs/assets/icons/trending-up.svg" width="22" height="22" alt=""> Time trends</h3>
<p>Aspect sentiment by week and month, so changes are visible early.</p>
</td>
</tr>
<tr>
<td valign="top">

<h3><img src="docs/assets/icons/siren.svg" width="22" height="22" alt=""> Complaint spike alerts</h3>
<p>Flag aspects whose share of negative reviews jumps suddenly.</p>
</td>
<td valign="top">

<h3><img src="docs/assets/icons/git-compare.svg" width="22" height="22" alt=""> Product & source comparison</h3>
<p>Product vs product, Tiki vs Shopee vs Lazada.</p>
</td>
<td valign="top">

<h3><img src="docs/assets/icons/lock.svg" width="22" height="22" alt=""> Privacy by design</h3>
<p>Reviewer names dropped, phone numbers and emails masked before analysis.</p>
</td>
</tr>
</table>

<a id="architecture"></a>

## <img src="docs/assets/icons/network.svg" width="28" height="28" alt=""> Architecture

```mermaid
flowchart TB
  subgraph DATA["① Data pipeline"]
    direction LR
    T["Tiki API"] --> C["Crawler<br/>python -m clarivo_crawler"]
    SL["Shopee / Lazada HTML"] --> C
    C --> R[("data/ (raw)")]
    U["UIT-ViSFD<br/>Hugging Face"] --> R
    R --> P["Processing &<br/>Normalization"] --> L["Label Studio"]
  end
  subgraph MODEL["② Model"]
    direction LR
    TR["Training<br/>Qwen3.5 LoRA / QLoRA<br/>+ baselines"] --> M[("MLflow<br/>registry")]
  end
  subgraph PRODUCT["③ Product"]
    direction LR
    API["FastAPI<br/>/predict /batch"] --> D["Next.js<br/>Dashboard"]
  end
  AF{{"Airflow"}}
  DATA ==> MODEL ==> PRODUCT
  AF -. schedules .-> DATA
  AF -. calls .-> PRODUCT
```

<details>
<summary><b>How each step works</b> (input → output, current status)</summary>

<br>

| Step | What happens | Input → Output | Status |
|---|---|---|:---:|
| **Crawl** | `data-engineering/crawlers/clarivo_crawler/` calls Tiki's public JSON API; saves Shopee/Lazada pages with Playwright | category ids / URLs → `data/tiki/*.jsonl`, `data/<site>/html/` | <img src="docs/assets/icons/status-done.svg" width="18" height="18" alt=""> Tiki · <img src="docs/assets/icons/status-progress.svg" width="18" height="18" alt=""> Shopee/Lazada |
| **Load labeled data** | `clarivo.data.uit_loader` downloads UIT-ViSFD | Hugging Face → `data/uit/raw/*.parquet` | <img src="docs/assets/icons/status-done.svg" width="18" height="18" alt=""> |
| **Process** | Dedupe, filter empty/short/long reviews, mask PII, NFC, teencode, map to `UnifiedReview` | raw → `data/processed/`, `data/uit/processed/` | <img src="docs/assets/icons/status-done.svg" width="18" height="18" alt=""> |
| **Label** | ~1,500 new reviews in Label Studio, 200 shared items for Cohen's κ | sampled reviews → labeled set | <img src="docs/assets/icons/status-planned.svg" width="18" height="18" alt=""> |
| **Train** | Qwen3.5 + LoRA generates the JSON; TF-IDF and PhoBERT baselines | `qwen_*.jsonl`, `cls_*.parquet` → adapters, metrics | <img src="docs/assets/icons/status-progress.svg" width="18" height="18" alt=""> baseline only |
| **Register** | Track runs and models | runs → registered model | <img src="docs/assets/icons/status-planned.svg" width="18" height="18" alt=""> |
| **Serve** | FastAPI `/predict`, `/batch`, `/health` | text → `[{"aspect", "polarity"}]` | <img src="docs/assets/icons/status-planned.svg" width="18" height="18" alt=""> |
| **Visualize** | Next.js dashboard | API → aspect / brand / time reports | <img src="docs/assets/icons/status-planned.svg" width="18" height="18" alt=""> |
| **Automate** | Airflow: crawl → clean → predict → refresh | schedule → fresh insights | <img src="docs/assets/icons/status-planned.svg" width="18" height="18" alt=""> |

<img src="docs/assets/icons/status-done.svg" width="16" height="16" alt=""> done · <img src="docs/assets/icons/status-progress.svg" width="16" height="16" alt=""> in progress · <img src="docs/assets/icons/status-planned.svg" width="16" height="16" alt=""> planned — full detail in [docs/architecture.md](docs/architecture.md)

</details>

<a id="aspect-schema"></a>

## <img src="docs/assets/icons/tags.svg" width="28" height="28" alt=""> Aspect & label schema

Labels follow **UIT-ViSFD** (verified against the dataset). Each aspect gets one of `positive` · `neutral` · `negative`; a review that mentions none of them maps to `[]`.

| | Aspect | Covers | | Aspect | Covers |
|:---:|---|---|:---:|---|---|
| <img src="docs/assets/icons/smartphone.svg" width="20" height="20" alt=""> | `SCREEN` | display, brightness, touch | <img src="docs/assets/icons/palette.svg" width="20" height="20" alt=""> | `DESIGN` | look, build, colors |
| <img src="docs/assets/icons/camera.svg" width="20" height="20" alt=""> | `CAMERA` | photo & video quality | <img src="docs/assets/icons/badge-dollar-sign.svg" width="20" height="20" alt=""> | `PRICE` | price, value for money |
| <img src="docs/assets/icons/settings-2.svg" width="20" height="20" alt=""> | `FEATURES` | fingerprint, Face ID, Wi-Fi, signal, speakers | <img src="docs/assets/icons/star.svg" width="20" height="20" alt=""> | `GENERAL` | overall opinion |
| <img src="docs/assets/icons/battery-charging.svg" width="20" height="20" alt=""> | `BATTERY` | battery life, charging | <img src="docs/assets/icons/truck.svg" width="20" height="20" alt=""> | `SER&ACC` | service, delivery, warranty, accessories |
| <img src="docs/assets/icons/gauge.svg" width="20" height="20" alt=""> | `PERFORMANCE` | speed, gaming, lag, heat | <img src="docs/assets/icons/hard-drive.svg" width="20" height="20" alt=""> | `STORAGE` | internal storage, memory card |

<details>
<summary><b>Training example</b> (instruction format)</summary>

```json
{
  "instruction": "Phân tích cảm xúc theo khía cạnh cho review sản phẩm dưới đây. Trả về một mảng JSON ...",
  "input": "Pin kém còn lại miễn chê mua 8/3/2019 tình trạng pin còn 88%",
  "output": "[{\"aspect\":\"BATTERY\",\"polarity\":\"negative\"},{\"aspect\":\"GENERAL\",\"polarity\":\"positive\"}]"
}
```

Labeling rules: [data-science/labeling/labeling_guideline.md](data-science/labeling/labeling_guideline.md)

</details>

<a id="data-sources"></a>

## <img src="docs/assets/icons/database.svg" width="28" height="28" alt=""> Data sources

| Source | How | Size <sub>(surveyed 2026-12-04)</sub> | Labeled | Purpose |
|---|---|---|:---:|---|
| <img src="https://img.shields.io/badge/-UIT--ViSFD-FFD21E?logo=huggingface&logoColor=black" alt=""> | Hugging Face `visolex/ViSFD` (fallback: GitHub `LuongPhan/UIT-ViSFD`) | **11,122** comments<br><sub>train 7,786 · dev 1,112 · test 2,224</sub> | <img src="docs/assets/icons/status-done.svg" width="18" height="18" alt=""> | Main training set |
| <img src="https://img.shields.io/badge/-Tiki-1A94FF" alt=""> | Public JSON API, `python -m clarivo_crawler tiki` | **38,274** unique reviews, 783 products<br><sub>17,584 with text · 13,762 after cleaning</sub> | <img src="docs/assets/icons/status-no.svg" width="18" height="18" alt=""> | New-domain test, labeling pool, trends |
| <img src="https://img.shields.io/badge/-Shopee-EE4D2D" alt=""> <img src="https://img.shields.io/badge/-Lazada-0F146D" alt=""> | Product pages saved with Playwright | not collected yet | <img src="docs/assets/icons/status-no.svg" width="18" height="18" alt=""> | Cross-source comparison |

> [!NOTE]
> Raw Tiki files contain duplicate lines (67,415 → 38,274 unique) because two crawler processes once wrote to the same folder; loaders dedupe on read. The phone category has only **154** usable reviews after cleaning, so more phone data is needed before labeling — see [A-07](docs/tasks/A-07-new-sources-survey.md) and [A-10](docs/tasks/A-10-select-for-labeling.md). Full schema: [docs/data_dictionary.md](docs/data_dictionary.md).

<a id="model"></a>

## <img src="docs/assets/icons/brain-circuit.svg" width="28" height="28" alt=""> Model

**Main model: [`Qwen/Qwen3.5-2B`](https://huggingface.co/Qwen/Qwen3.5-2B)** fine-tuned with LoRA; [`Qwen/Qwen3.5-4B`](https://huggingface.co/Qwen/Qwen3.5-4B) with QLoRA if it fits in VRAM (target: RTX 5050, 8 GB).

| | Why Qwen |
|:---:|---|
| <img src="docs/assets/icons/braces.svg" width="20" height="20" alt=""> | **Structured output**: generates the JSON list directly, no per-aspect classifier heads |
| <img src="docs/assets/icons/layers.svg" width="20" height="20" alt=""> | **Many aspects per sentence**: handled naturally (UIT-ViSFD averages ~3 aspects per comment) |
| <img src="docs/assets/icons/puzzle.svg" width="20" height="20" alt=""> | **Easy to extend**: new aspect or product category = new instruction and data, same architecture |
| <img src="docs/assets/icons/scroll-text.svg" width="20" height="20" alt=""> | **Apache 2.0** license |
| <img src="docs/assets/icons/cpu.svg" width="20" height="20" alt=""> | **Runs locally**: 2B + LoRA (or 4B + 4-bit QLoRA) fits in 8 GB VRAM |

**Results**

| Model | UIT test macro F1 | Tiki test macro F1 | Notes |
|---|:---:|:---:|---|
| Bi-LSTM + fastText <sub>(UIT-ViSFD paper)</sub> | aspect 84.48% · sentiment 63.06% | — | reported by the dataset authors; metric definitions differ from ours |
| TF-IDF + LR | 0.538 <sub>preliminary</sub> | TBD | first run of `data-science/notebooks/uit/06`, before teencode extension |
| PhoBERT-base | TBD | TBD | baseline |
| **Qwen3.5-2B + LoRA** | TBD | TBD | main model |
| Qwen3.5-4B + QLoRA | TBD | TBD | if VRAM allows |

<a id="quick-start"></a>

## <img src="docs/assets/icons/rocket.svg" width="28" height="28" alt=""> Quick start

```bash
# 1. Environment
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\Activate.ps1
make install                         # = pip install -r requirements.txt && pip install -e .

# 2. Check
python -c "import clarivo, clarivo_crawler; print('ok')"
make test                            # pytest
make lint                            # ruff

# 3. Notebooks
jupyter lab                          # open data-science/notebooks/uit/01_load_and_inspect.ipynb first
```

`pip install -e .` installs two packages in editable mode: `clarivo` (from `shared/`) and `clarivo_crawler` (from `data-engineering/crawlers/`). Data lives in `data/` (gitignored); every path is defined in `configs/paths.yaml`.

<details>
<summary><b>Without make</b> (Windows)</summary>

<br>

`make` is not installed on Windows by default. Run the commands behind each target directly:

| Target | Command |
|---|---|
| `make install` | `pip install -r requirements.txt` then `pip install -e .` |
| `make crawl` | `python -m clarivo_crawler tiki` |
| `make lint` | `python -m ruff check shared data-engineering scripts tests` |
| `make test` | `python -m pytest` |

</details>

<details>
<summary><b>Crawling data</b></summary>

<br>

Run from the repo root, **one crawler process per output folder at a time**.

```bash
python -m clarivo_crawler --help
python -m clarivo_crawler tiki -c 1789                         # one Tiki category, all pages and reviews
python -m clarivo_crawler tiki --limit 5 --max-review-pages 1  # quick test
playwright install chromium                                    # once, for Shopee/Lazada
python -m clarivo_crawler login shopee                         # log in once; session kept in .browser-profile/
python -m clarivo_crawler shopee                               # save HTML for URLs in shopee_crawler/urls.txt
make crawl CRAWL_ARGS="tiki -c 1789"                           # same thing through make
```

Output goes to `data/<site>/` (override with `--data-dir`). All options: [data-engineering/crawlers/clarivo_crawler/README.md](data-engineering/crawlers/clarivo_crawler/README.md)

</details>

> [!TIP]
> On Python 3.15, `underthesea` has no wheel yet and is skipped automatically; current notebooks do not need it. Setup details and common errors: [data-science/notebooks/README.md](data-science/notebooks/README.md).

<a id="repository-structure"></a>

## <img src="docs/assets/icons/folder-tree.svg" width="28" height="28" alt=""> Repository structure

<details>
<summary>Show tree</summary>

```text
clarivo-review-insights/
├── data-engineering/
│   ├── crawlers/clarivo_crawler/  # python -m clarivo_crawler (Tiki API, Shopee/Lazada HTML)
│   ├── processing/                # cleaning jobs (planned)
│   └── pipelines/airflow/dags/    # Airflow DAGs (planned)
├── data-science/
│   ├── notebooks/
│   │   ├── uit/                   # UIT-ViSFD pipeline 01 → 06
│   │   ├── tiki/                  # Tiki EDA, cleaning, sampling
│   │   └── compare/               # UIT vs Tiki (planned)
│   └── labeling/                  # labeling_guideline.md
├── machine-learning/
│   ├── training/                  # baselines, Qwen LoRA (planned)
│   └── evaluation/                # metrics, error analysis (planned)
├── applications/
│   ├── clarivo-ml-service/        # inference service (planned)
│   ├── clarivo-core-api/          # business API (planned)
│   └── clarivo-dashboard/         # web dashboard (planned)
├── shared/clarivo/                # shared library: config, aspects, schemas, text, data, baselines
├── platform/
│   ├── docker/                    # Dockerfiles, compose (planned)
│   └── ci/                        # CI config (planned)
├── data/                          # all data, gitignored (tiki/, uit/, processed/, labeling/, logs/)
├── configs/paths.yaml             # every data path in one place
├── docs/                          # architecture, data dictionary, tasks, reports, assets
├── scripts/                       # jsonl_to_csv.py, parquet_to_csv.py
├── tests/                         # pytest smoke tests
├── Makefile                       # install, crawl, lint, test
├── pyproject.toml
└── requirements.txt
```

</details>

<a id="team-workflow"></a>

## <img src="docs/assets/icons/users.svg" width="28" height="28" alt=""> Team workflow

| | Member | Focus |
|:---:|---|---|
| <img src="docs/assets/icons/wrench.svg" width="20" height="20" alt=""> | **Member A** · Huỳnh Hậu | Data collection, data engineering, Tiki processing, model training, API, dashboard, Airflow |
| <img src="docs/assets/icons/flask-conical.svg" width="20" height="20" alt=""> | **Member B** · Hồ Văn Dinh | UIT-ViSFD processing and analysis, text normalization, train/dev/test sets, baselines |
| <img src="docs/assets/icons/handshake.svg" width="20" height="20" alt=""> | **Both** | Labeling guideline, ~1,500 Tiki labels, evaluation, final report |

**To Do → In Progress → Review → Done.** Every task lives in [docs/tasks/](docs/tasks/README.md), is tracked in Jira, and needs a report in [docs/reports/](docs/reports/README.md) before it is closed.

<a id="roadmap"></a>

## <img src="docs/assets/icons/map.svg" width="28" height="28" alt=""> Roadmap

| Epic | Scope | Progress |
|---|---|:---:|
| **E1** Setup & Docs | Repo structure, `shared/clarivo`, configs, docs | <img src="docs/assets/icons/status-progress.svg" width="18" height="18" alt=""> |
| **E2** Data collection | Tiki crawler <img src="docs/assets/icons/status-done.svg" width="18" height="18" alt=""> · Shopee/Lazada · new phone sources | <img src="docs/assets/icons/status-progress.svg" width="18" height="18" alt=""> |
| **E3** UIT-ViSFD | Notebooks 01–06 scaffolded, analysis by Member B | <img src="docs/assets/icons/status-progress.svg" width="18" height="18" alt=""> |
| **E4** Tiki processing | EDA, cleaning, sampling notebooks; more phone data needed | <img src="docs/assets/icons/status-progress.svg" width="18" height="18" alt=""> |
| **E5** Labeling | Guideline, Label Studio, κ ≥ 0.8, ~1,500 labels | <img src="docs/assets/icons/status-planned.svg" width="18" height="18" alt=""> |
| **E6** Modeling | PhoBERT, Qwen3.5-2B LoRA, 4B QLoRA, old vs new data, error analysis, MLflow | <img src="docs/assets/icons/status-planned.svg" width="18" height="18" alt=""> |
| **E7** API | FastAPI + Docker, inference optimization | <img src="docs/assets/icons/status-planned.svg" width="18" height="18" alt=""> |
| **E8** Dashboard | Next.js | <img src="docs/assets/icons/status-planned.svg" width="18" height="18" alt=""> |
| **E9** Automation | Airflow DAG | <img src="docs/assets/icons/status-planned.svg" width="18" height="18" alt=""> |
| **E10** Report & demo | Final report, demo video | <img src="docs/assets/icons/status-planned.svg" width="18" height="18" alt=""> |

<a id="data-ethics"></a>

## <img src="docs/assets/icons/shield-check.svg" width="28" height="28" alt=""> Data ethics

- <img src="docs/assets/icons/graduation-cap.svg" width="18" height="18" alt=""> **Research and education only**, no commercial use of collected reviews
- <img src="docs/assets/icons/eye-off.svg" width="18" height="18" alt=""> **Anonymized**: reviewer names dropped; phone numbers, emails and URLs masked
- <img src="docs/assets/icons/heart-handshake.svg" width="18" height="18" alt=""> **Respect sources**: polite request rates with random delays, no CAPTCHA bypassing, follow each site's terms
- <img src="docs/assets/icons/ban.svg" width="18" height="18" alt=""> **No redistribution** of raw data: `data/` is gitignored

<details>
<summary><img src="docs/assets/icons/book-open.svg" width="18" height="18" alt=""> <b>Citing UIT-ViSFD</b></summary>

> Luc Phan, L., Huynh Pham, P., Thi-Thanh Nguyen, K., Khai Huynh, S., Thi Nguyen, T., Thanh Nguyen, L., Van Huynh, T., & Van Nguyen, K. (2021). *SA2SL: From Aspect-Based Sentiment Analysis to Social Listening System for Business Intelligence.* KSEM 2021, LNCS 12816, pp. 647–658. Springer.

```bibtex
@InProceedings{10.1007/978-3-030-82147-0_53,
  author    = "Luc Phan, Luong and Huynh Pham, Phuc and Thi-Thanh Nguyen, Kim and Khai Huynh, Sieu
               and Thi Nguyen, Tham and Thanh Nguyen, Luan and Van Huynh, Tin and Van Nguyen, Kiet",
  editor    = "Qiu, Han and Zhang, Cheng and Fei, Zongming and Qiu, Meikang and Kung, Sun-Yuan",
  title     = "SA2SL: From Aspect-Based Sentiment Analysis to Social Listening System for Business Intelligence",
  booktitle = "Knowledge Science, Engineering and Management",
  year      = "2021",
  publisher = "Springer International Publishing",
  address   = "Cham",
  pages     = "647--658",
  isbn      = "978-3-030-82147-0",
  doi       = "10.1007/978-3-030-82147-0_53"
}
```

For commercial use of the dataset, contact its authors (see the [dataset repository](https://github.com/LuongPhan/UIT-ViSFD)).

</details>

<a id="team-license"></a>

## <img src="docs/assets/icons/scale.svg" width="28" height="28" alt=""> Team & License

**Huỳnh Hậu** (Member A) · **Hồ Văn Dinh** (Member B)

License: **TBD**. UIT-ViSFD keeps its own license and citation requirements; Qwen3.5 models are Apache 2.0.

---

<a id="tom-tat-tieng-viet"></a>

## <img src="docs/assets/icons/languages.svg" width="28" height="28" alt=""> Tóm tắt tiếng Việt

**Clarivo** phân tích cảm xúc theo khía cạnh cho review TMĐT tiếng Việt: cho biết khách khen/chê gì ở pin, camera, giá, giao hàng... theo thương hiệu và theo thời gian.

- **Dữ liệu:** UIT-ViSFD (11.122 bình luận có nhãn) để huấn luyện; 38.274 review Tiki (sau bỏ trùng) để đánh giá trên dữ liệu mới và gắn nhãn thêm.
- **Mô hình chính:** `Qwen/Qwen3.5-2B` fine-tune LoRA, sinh JSON `[{"aspect", "polarity"}]`; baseline TF-IDF + LR và PhoBERT.
- **Nhóm:** Member A (Huỳnh Hậu) lo thu thập dữ liệu, huấn luyện, API, dashboard; Member B (Hồ Văn Dinh) lo dữ liệu UIT-ViSFD và baseline. Task ở `docs/tasks/`, báo cáo ở `docs/reports/`, theo dõi trên Jira.
- **Bắt đầu:** tạo venv → `pip install -r requirements.txt` → `pip install -e .` → mở `data-science/notebooks/uit/01_load_and_inspect.ipynb`.

<div align="center">
<br>
<img src="docs/assets/logo.svg" alt="Clarivo" width="48">
<br>
<sub><b>Clarivo</b> · Turn thousands of reviews into crystal-clear insights.</sub>
<br>
<sub><a href="#readme-top">↑ back to top</a></sub>
</div>
