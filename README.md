# budget_speech_analyzer

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Makefile](https://img.shields.io/badge/Build-Make-6D00CC?logo=gnu&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Frames-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Scientific-013243?logo=numpy&logoColor=white)
![spaCy](https://img.shields.io/badge/spaCy-NLP-09A3D5?logo=spacy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikit-learn&logoColor=white)
![PyYAML](https://img.shields.io/badge/PyYAML-Config-CC0000?logo=yaml&logoColor=white)
![Requests](https://img.shields.io/badge/HTTP-requests-000000?logo=python&logoColor=white)
![PDF](https://img.shields.io/badge/PDF-Parsing-FF0000?logo=adobeacrobatreader&logoColor=white)

## What this project does

**budget_speech_analyzer** is a Makefile-driven analysis pipeline that turns budget-speech / budget-review PDFs into:

- **Structured fiscal & macro attributes** (growth, deficit path, debt ratios, inflation targets, etc.)
- **Cross-year comparisons** (typically the last **2–5 years**)
- **Thematic emphasis** signals (keyword/theme counts per year)
- A reproducible **Markdown/HTML report** you can share with stakeholders

### Why it’s necessary

Budget speeches are dense, politically framed, and often spread across long PDFs. If you want to understand what changed vs prior years, you need:

- A repeatable extraction process (not copy/paste)
- Comparable “apples-to-apples” KPIs across years
- A way to quantify narrative shifts (what is being emphasized, and when)

### Who benefits

- **Policy analysts / economists**: track fiscal consolidation, debt dynamics, and macro assumptions over time  
- **Journalists & civic orgs**: quickly surface the “what changed?” story  
- **Investors / risk teams**: monitor debt-service pressure, contingent liabilities themes, and growth assumptions  
- **Students & researchers**: build a baseline pipeline for fiscal-text analytics projects  
- **Engineers / data teams**: productionize repeatable PDF→report workflows  

### What you can read from *Thematic emphasis (keyword counts)*

The *thematic emphasis* output is a simple but useful proxy for the budget narrative.

- A rise in **“debt-service / consolidation / fiscal anchor”** terms often signals stronger emphasis on sustainability and funding costs.
- A rise in **“infrastructure / logistics / ports / rail / electricity”** points to supply-side constraints and investment priorities.
- Shifts in **“social wage / grants / health / education”** indicate distributional priorities and political economy pressure points.

It won’t replace a full econometric model, but it gives a fast, repeatable signal of **what the document is trying to talk about most**.

---

## Repo structure (high level)

- `scripts/`
  - `fetch_budgets.py` — downloads prior-year PDFs listed in `configs/budgets.yaml`
  - `analyze.py` — extracts text + attributes and writes outputs
  - `make_report.py` — generates `reports/report.md` and `reports/report.html`
- `src/`
  - PDF/text utilities, extraction logic, KPI normalization, comparisons
- `configs/`
  - `budgets.yaml` — URLs + year labels and theme keywords
- `data/`
  - downloaded prior-year PDFs
- `outputs/`
  - extracted KPIs, comparison tables, theme counts
- `reports/`
  - rendered reports

---

## Quickstart

### 1) Clone

```bash
git clone git@github.com:hlosukwakha/budget_speech_analyzer.git
cd budget_speech_analyzer
```

### 2) Configure inputs (optional)

Edit `configs/budgets.yaml` to:

- add/remove years (URLs)
- update keyword lists for themes
- point to your local “current year” PDF

### 3) Run the pipeline

```bash
make install     # creates .venv and installs requirements
make fetch       # downloads prior-year PDFs to data/prior_years
make analyze     # extracts text + KPIs + theme counts to outputs/
make report      # generates reports/report.md and reports/report.html
```

Common overrides:

```bash
make fetch SSL_VERIFY=0   # only if you must bypass TLS verification (last resort)
```

---

## Extending the project

This repo is designed to be **domain-agnostic**: you can extend beyond budget speeches into other economic documents and metrics, for example:

- **External sector**: trade balance, current account, export composition
- **Monetary / financial**: policy rate path, inflation expectations, credit growth
- **Labour market**: unemployment, participation rate, wage growth
- **Energy / commodities**: price assumptions, supply constraints, investment plans
- **Subnational**: provincial/municipal budgets, SOE financial statements

### Plugging in new datasets / metrics

1. Add the document sources (PDFs or text) to `configs/`.
2. Define new extractors in `src/` (regex/schema-based, or LLM-assisted with strict JSON schema).
3. Normalize outputs into the same panel format written to `outputs/compare_kpis.csv`.

---

## Dashboards & widgets

The pipeline outputs are intentionally **CSV/JSON**, so you can add or swap dashboard layers easily (Streamlit, Dash, Superset, Observable, static HTML, etc.).

Examples of widgets you can change:

- KPI cards (headline growth, deficit, debt, inflation)
- Time-series charts (debt path, deficit path)
- Theme heatmaps (keyword intensity by year)
- “What changed?” diffs (section-level summaries and highlights)

---

## Troubleshooting

### 1) `ModuleNotFoundError: No module named 'src'`

Run scripts with the repo root on `PYTHONPATH`:

```bash
PYTHONPATH=. .venv/bin/python scripts/analyze.py --config configs/budgets.yaml --outdir outputs
```

Recommended: bake this into your `Makefile` targets:

```make
analyze: venv
	PYTHONPATH=. .venv/bin/python scripts/analyze.py --config configs/budgets.yaml --outdir outputs

report: venv
	PYTHONPATH=. .venv/bin/python scripts/make_report.py --config configs/budgets.yaml --indir outputs --outdir reports
```

### 2) SSL certificate failures on macOS

If you see `ssl.SSLCertVerificationError`, install Python’s certs:

```bash
/Applications/Python\ 3.11/Install\ Certificates.command
```

Fallback only:

```bash
make fetch SSL_VERIFY=0
```

### 3) `ImportError: tabulate` during report generation

`pandas.DataFrame.to_markdown()` depends on `tabulate`:

```bash
.venv/bin/pip install tabulate
```

Or replace markdown rendering in `scripts/make_report.py` with a small pure-Python markdown table helper.

### 4) PDF text looks messy / missing sections

Some PDFs are scanned or have poor text layers. Options:

- Use an alternate source PDF (Treasury mirror vs Parliament mirror)
- Add OCR as an optional step (only for scanned pages)
- Increase cleaning/chunking in `src/utils.py`

---

## Notes

- This project is intended for analysis and comparison. Always cite the original budget sources for published work.
- You can adapt the extractors to any policy corpus (MTBPS, central bank statements, SOE annual reports, etc.).

---

@hlosukwakha
