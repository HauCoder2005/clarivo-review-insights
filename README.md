<a id="readme-top"></a>

<div align="center">

<img src="docs/assets/banner.svg" alt="Clarivo – Turn thousands of reviews into crystal-clear insights" width="100%">

<br>

<p>
  <a href="#-quick-start"><img src="https://img.shields.io/badge/python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+"></a>
  <a href="https://huggingface.co/Qwen/Qwen3.5-2B"><img src="https://img.shields.io/badge/model-Qwen3.5--2B-6D28D9?style=for-the-badge&logo=huggingface&logoColor=white" alt="Model Qwen3.5-2B"></a>
  <a href="https://huggingface.co/datasets/visolex/ViSFD"><img src="https://img.shields.io/badge/dataset-UIT--ViSFD-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Dataset UIT-ViSFD"></a>
  <img src="https://img.shields.io/badge/status-in%20development-F59E0B?style=for-the-badge" alt="Status: in development">
  <img src="https://img.shields.io/badge/license-TBD-64748B?style=for-the-badge" alt="License TBD">
</p>

<p>
  <a href="#-why-clarivo"><b>Why</b></a> ·
  <a href="#-features"><b>Features</b></a> ·
  <a href="#-architecture"><b>Architecture</b></a> ·
  <a href="#-quick-start"><b>Quick start</b></a> ·
  <a href="docs/"><b>Docs</b></a> ·
  <a href="docs/tasks/README.md"><b>Tasks</b></a> ·
  <a href="#-tóm-tắt-tiếng-việt"><b>Tiếng Việt</b></a>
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

## 💡 Why Clarivo

> A phone shop on Tiki has **3,000 reviews** and a **4.6★** average, yet sales of one model keep dropping.
> Nobody can read 3,000 reviews, and the star rating hides the details: *"great screen, but the battery dies by noon"* is still a 4★ review.

Clarivo reads every review and turns it into structured opinions:

<table>
<tr>
<th width="45%">📝 Review in</th>
<th width="55%">📊 Insight out</th>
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

## ✨ Features

<table>
<tr>
<td width="33%" valign="top">

<h3>🎯 Aspect-level sentiment</h3>
<p>Positive / neutral / negative for 10 aspects in every review, not one score per review.</p>
</td>
<td width="33%" valign="top">

<h3>🏷️ Brand comparison</h3>
<p>See how customers perceive each brand on battery, camera, price and service.</p>
</td>
<td width="33%" valign="top">

<h3>📈 Time trends</h3>
<p>Aspect sentiment by week and month, so changes are visible early.</p>
</td>
</tr>
<tr>
<td valign="top">

<h3>🚨 Complaint spike alerts</h3>
<p>Flag aspects whose share of negative reviews jumps suddenly.</p>
</td>
<td valign="top">

<h3>⚖️ Product & source comparison</h3>
<p>Product vs product, Tiki vs Shopee vs Lazada.</p>
</td>
<td valign="top">

<h3>🔒 Privacy by design</h3>
<p>Reviewer names dropped, phone numbers and emails masked before analysis.</p>
</td>
</tr>
</table>

## 🏗️ Architecture

```mermaid
flowchart TB
  subgraph DATA["① Data pipeline"]
    direction LR
    T["Tiki API"] --> C["🕷️ Crawler<br/>python -m crawler"]
    SL["Shopee / Lazada HTML"] --> C
    C --> R[("🗄️ storage/raw")]
    U["UIT-ViSFD<br/>Hugging Face"] --> R
    R --> P["🧹 Processing &<br/>Normalization"] --> L["🏷️ Label Studio"]
  end
  subgraph MODEL["② Model"]
    direction LR
    TR["🧠 Training<br/>Qwen3.5 LoRA / QLoRA<br/>+ baselines"] --> M[("📦 MLflow<br/>registry")]
  end
  subgraph PRODUCT["③ Product"]
    direction LR
    API["⚡ FastAPI<br/>/predict /batch"] --> D["📊 Next.js<br/>Dashboard"]
  end
  AF{{"⏱️ Airflow"}}
  DATA ==> MODEL ==> PRODUCT
  AF -. schedules .-> DATA
  AF -. calls .-> PRODUCT
```

<details>
<summary><b>How each step works</b> (input → output, current status)</summary>

<br>

| Step | What happens | Input → Output | Status |
|---|---|---|:---:|
| 🕷️ **Crawl** | `crawler/` calls Tiki's public JSON API; saves Shopee/Lazada pages with Playwright | category ids / URLs → `storage/tiki/*.jsonl`, `storage/<site>/html/` | ✅ Tiki · 🟡 Shopee/Lazada |
| 📚 **Load labeled data** | `clarivo.data.uit_loader` downloads UIT-ViSFD | Hugging Face → `storage/uit/raw/*.parquet` | ✅ |
| 🧹 **Process** | Dedupe, filter empty/short/long reviews, mask PII, NFC, teencode, map to `UnifiedReview` | raw → `storage/processed/`, `storage/uit/processed/` | ✅ |
| 🏷️ **Label** | ~1,500 new reviews in Label Studio, 200 shared items for Cohen's κ | sampled reviews → labeled set | ⏳ |
| 🧠 **Train** | Qwen3.5 + LoRA generates the JSON; TF-IDF and PhoBERT baselines | `qwen_*.jsonl`, `cls_*.parquet` → adapters, metrics | 🟡 baseline only |
| 📦 **Register** | Track runs and models | runs → registered model | ⏳ |
| ⚡ **Serve** | FastAPI `/predict`, `/batch`, `/health` | text → `[{"aspect", "polarity"}]` | ⏳ |
| 📊 **Visualize** | Next.js dashboard | API → aspect / brand / time reports | ⏳ |
| ⏱️ **Automate** | Airflow: crawl → clean → predict → refresh | schedule → fresh insights | ⏳ |

✅ done · 🟡 in progress · ⏳ planned — full detail in [docs/architecture.md](docs/architecture.md)

</details>

## 🧬 Aspect & label schema

Labels follow **UIT-ViSFD** (verified against the dataset). Each aspect gets one of `positive` · `neutral` · `negative`; a review that mentions none of them maps to `[]`.

| | Aspect | Covers | | Aspect | Covers |
|:---:|---|---|:---:|---|---|
| 📱 | `SCREEN` | display, brightness, touch | 🎨 | `DESIGN` | look, build, colors |
| 📷 | `CAMERA` | photo & video quality | 💰 | `PRICE` | price, value for money |
| ⚙️ | `FEATURES` | fingerprint, Face ID, Wi-Fi, signal, speakers | ⭐ | `GENERAL` | overall opinion |
| 🔋 | `BATTERY` | battery life, charging | 🚚 | `SER&ACC` | service, delivery, warranty, accessories |
| ⚡ | `PERFORMANCE` | speed, gaming, lag, heat | 💾 | `STORAGE` | internal storage, memory card |

<details>
<summary><b>Training example</b> (instruction format)</summary>

```json
{
  "instruction": "Phân tích cảm xúc theo khía cạnh cho review sản phẩm dưới đây. Trả về một mảng JSON ...",
  "input": "Pin kém còn lại miễn chê mua 8/3/2019 tình trạng pin còn 88%",
  "output": "[{\"aspect\":\"BATTERY\",\"polarity\":\"negative\"},{\"aspect\":\"GENERAL\",\"polarity\":\"positive\"}]"
}
```

Labeling rules: [docs/labeling_guideline.md](docs/labeling_guideline.md)

</details>

## 🗂️ Data sources

| Source | How | Size <sub>(surveyed 2026-12-04)</sub> | Labeled | Purpose |
|---|---|---|:---:|---|
| <img src="https://img.shields.io/badge/-UIT--ViSFD-FFD21E?logo=huggingface&logoColor=black" alt=""> | Hugging Face `visolex/ViSFD` (fallback: GitHub `LuongPhan/UIT-ViSFD`) | **11,122** comments<br><sub>train 7,786 · dev 1,112 · test 2,224</sub> | ✅ | Main training set |
| <img src="https://img.shields.io/badge/-Tiki-1A94FF" alt=""> | Public JSON API, `python -m crawler tiki` | **38,274** unique reviews, 783 products<br><sub>17,584 with text · 13,762 after cleaning</sub> | ❌ | New-domain test, labeling pool, trends |
| <img src="https://img.shields.io/badge/-Shopee-EE4D2D" alt=""> <img src="https://img.shields.io/badge/-Lazada-0F146D" alt=""> | Product pages saved with Playwright | not collected yet | ❌ | Cross-source comparison |

> [!NOTE]
> Raw Tiki files contain duplicate lines (67,415 → 38,274 unique) because two crawler processes once wrote to the same folder; loaders dedupe on read. The phone category has only **154** usable reviews after cleaning, so more phone data is needed before labeling — see [A-07](docs/tasks/A-07-new-sources-survey.md) and [A-10](docs/tasks/A-10-select-for-labeling.md). Full schema: [docs/data_dictionary.md](docs/data_dictionary.md).

## 🧠 Model

**Main model: [`Qwen/Qwen3.5-2B`](https://huggingface.co/Qwen/Qwen3.5-2B)** fine-tuned with LoRA; [`Qwen/Qwen3.5-4B`](https://huggingface.co/Qwen/Qwen3.5-4B) with QLoRA if it fits in VRAM (target: RTX 5050, 8 GB).

| | Why Qwen |
|:---:|---|
| 🧾 | **Structured output**: generates the JSON list directly, no per-aspect classifier heads |
| 🔀 | **Many aspects per sentence**: handled naturally (UIT-ViSFD averages ~3 aspects per comment) |
| 🧩 | **Easy to extend**: new aspect or product category = new instruction and data, same architecture |
| 📜 | **Apache 2.0** license |
| 💻 | **Runs locally**: 2B + LoRA (or 4B + 4-bit QLoRA) fits in 8 GB VRAM |

**Results**

| Model | UIT test macro F1 | Tiki test macro F1 | Notes |
|---|:---:|:---:|---|
| Bi-LSTM + fastText <sub>(UIT-ViSFD paper)</sub> | aspect 84.48% · sentiment 63.06% | — | reported by the dataset authors; metric definitions differ from ours |
| TF-IDF + LR | 0.538 <sub>preliminary</sub> | TBD | first run of `notebooks/uit/06`, before teencode extension |
| PhoBERT-base | TBD | TBD | baseline |
| **Qwen3.5-2B + LoRA** | TBD | TBD | main model |
| Qwen3.5-4B + QLoRA | TBD | TBD | if VRAM allows |

## 🚀 Quick start

```bash
# 1. Environment
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .                     # installs the clarivo package from src/

# 2. Notebooks
jupyter lab                          # open notebooks/uit/01_load_and_inspect.ipynb first
```

<details>
<summary><b>Crawling data</b></summary>

<br>

Run from the repo root, **one crawler process per output folder at a time**.

```bash
python -m crawler --help
python -m crawler tiki -c 1789                         # one Tiki category, all pages and reviews
python -m crawler tiki --limit 5 --max-review-pages 1  # quick test
playwright install chromium                            # once, for Shopee/Lazada
python -m crawler login shopee                         # log in once; session kept in .browser-profile/
python -m crawler shopee                               # save HTML for URLs in crawler/shopee_crawler/urls.txt
```

All options: [crawler/README.md](crawler/README.md)

</details>

> [!TIP]
> On Python 3.15, `underthesea` has no wheel yet and is skipped automatically; current notebooks do not need it. Setup details and common errors: [notebooks/README.md](notebooks/README.md).

## 📁 Repository structure

<details>
<summary>Show tree</summary>

```text
clarivo-review-insights/
├── crawler/                  # 🕷️ Data collection: python -m crawler
│   ├── core/                 #    settings, models, HTTP client with retry, writers, resume state
│   ├── common/               #    site profiles + Playwright HTML saver
│   ├── tiki_crawler/         #    Tiki API, mapper, crawler, categories.json
│   ├── shopee_crawler/       #    profile + urls.txt
│   └── lazada_crawler/       #    profile + urls.txt
├── src/clarivo/              # 📦 Shared library (pip install -e .)
│   ├── config.py             #    configs/paths.yaml → absolute paths
│   ├── aspects.py            #    Aspect / Polarity enums
│   ├── schemas.py            #    UnifiedReview, AspectLabel
│   ├── text/                 #    normalize.py, teencode.py
│   ├── data/                 #    uit_loader, uit_labels, tiki_loader, sampling, export
│   └── baselines/            #    TF-IDF + LR
├── configs/paths.yaml        # ⚙️ Every data path in one place
├── notebooks/
│   ├── uit/                  # 📓 UIT-ViSFD pipeline 01 → 06
│   └── tiki/                 # 📓 Tiki EDA, cleaning, sampling
├── docs/
│   ├── assets/               # 🎨 logo, banner
│   ├── architecture.md
│   ├── data_dictionary.md
│   ├── labeling_guideline.md
│   ├── tasks/                # ✅ one file per task + summary table
│   └── reports/              # 📝 task reports + template
├── storage/                  # 🗄️ data (gitignored)
├── pyproject.toml
└── requirements.txt
```

</details>

## 👥 Team workflow

| | Member | Focus |
|:---:|---|---|
| 🛠️ | **Member A** · Huỳnh Hậu | Data collection, data engineering, Tiki processing, model training, API, dashboard, Airflow |
| 🔬 | **Member B** | UIT-ViSFD processing and analysis, text normalization, train/dev/test sets, baselines |
| 🤝 | **Both** | Labeling guideline, ~1,500 Tiki labels, evaluation, final report |

**To Do → In Progress → Review → Done.** Every task lives in [docs/tasks/](docs/tasks/README.md), is tracked in Jira, and needs a report in [docs/reports/](docs/reports/README.md) before it is closed.

## 🗺️ Roadmap

| Epic | Scope | Progress |
|---|---|:---:|
| **E1** Setup & Docs | Repo structure, `src/clarivo`, configs, docs | 🟡 |
| **E2** Data collection | Tiki crawler ✅ · Shopee/Lazada · new phone sources | 🟡 |
| **E3** UIT-ViSFD | Notebooks 01–06 scaffolded, analysis by Member B | 🟡 |
| **E4** Tiki processing | EDA, cleaning, sampling notebooks; more phone data needed | 🟡 |
| **E5** Labeling | Guideline, Label Studio, κ ≥ 0.8, ~1,500 labels | ⏳ |
| **E6** Modeling | PhoBERT, Qwen3.5-2B LoRA, 4B QLoRA, old vs new data, error analysis, MLflow | ⏳ |
| **E7** API | FastAPI + Docker, inference optimization | ⏳ |
| **E8** Dashboard | Next.js | ⏳ |
| **E9** Automation | Airflow DAG | ⏳ |
| **E10** Report & demo | Final report, demo video | ⏳ |

## 🛡️ Data ethics

- 🎓 **Research and education only**, no commercial use of collected reviews
- 🕶️ **Anonymized**: reviewer names dropped; phone numbers, emails and URLs masked
- 🤝 **Respect sources**: polite request rates with random delays, no CAPTCHA bypassing, follow each site's terms
- 🚫 **No redistribution** of raw data: `storage/` is gitignored

<details>
<summary><b>📖 Citing UIT-ViSFD</b></summary>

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

## 📄 Team & License

**Huỳnh Hậu** (Member A) · **Member B** (TBD)

License: **TBD**. UIT-ViSFD keeps its own license and citation requirements; Qwen3.5 models are Apache 2.0.

---

## 🌏 Tóm tắt tiếng Việt

**Clarivo** phân tích cảm xúc theo khía cạnh cho review TMĐT tiếng Việt: cho biết khách khen/chê gì ở pin, camera, giá, giao hàng... theo thương hiệu và theo thời gian.

- **Dữ liệu:** UIT-ViSFD (11.122 bình luận có nhãn) để huấn luyện; 38.274 review Tiki (sau bỏ trùng) để đánh giá trên dữ liệu mới và gắn nhãn thêm.
- **Mô hình chính:** `Qwen/Qwen3.5-2B` fine-tune LoRA, sinh JSON `[{"aspect", "polarity"}]`; baseline TF-IDF + LR và PhoBERT.
- **Nhóm:** Member A lo thu thập dữ liệu, huấn luyện, API, dashboard; Member B lo dữ liệu UIT-ViSFD và baseline. Task ở `docs/tasks/`, báo cáo ở `docs/reports/`, theo dõi trên Jira.
- **Bắt đầu:** tạo venv → `pip install -r requirements.txt` → `pip install -e .` → mở `notebooks/uit/01_load_and_inspect.ipynb`.

<div align="center">
<br>
<img src="docs/assets/logo.svg" alt="Clarivo" width="48">
<br>
<sub><b>Clarivo</b> · Turn thousands of reviews into crystal-clear insights.</sub>
<br>
<sub><a href="#readme-top">↑ back to top</a></sub>
</div>
