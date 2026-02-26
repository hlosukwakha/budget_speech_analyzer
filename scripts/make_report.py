from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
import yaml
from jinja2 import Template

MD_TMPL = """# Budget Speech / Budget Review Analysis (SA)

## Scope
- Baseline: **2026 Budget Review** (local PDF)
- Comparison set: prior years available in `data/prior_years/` (recommended: 2023–2025)

## KPI panel (extracted heuristically)
{{ kpi_table }}

## Thematic emphasis (keyword counts)
Top themes by year (higher count = more mentions in extracted text window).

{{ theme_table }}

## Global context (starter pointers)
These links are included in `configs/budgets.yaml` so you can cite and extend the report:
{% for k,v in global_sources.items() %}
- {{k}}: {{v}}
{% endfor %}

## Notes on method & limitations
- PDF text extraction is imperfect; tables may require tuning.
- KPI extraction uses regex patterns that work well for SA Budget Reviews but can miss some items.
- Treat sentiment as a *proxy*; policy stance is best captured via structured KPIs + thematic emphasis.
"""

HTML_TMPL = """<!doctype html>
<html>
<head>
  <meta charset='utf-8'/>
  <title>Budget Analysis Report</title>
  <style>
    body{font-family: Arial, sans-serif; margin: 24px; line-height: 1.4;}
    table{border-collapse: collapse; width: 100%; margin: 16px 0;}
    th,td{border:1px solid #ddd; padding:8px; font-size: 14px;}
    th{background:#f4f4f4; text-align:left;}
    h1,h2{margin-top:24px;}
    code{background:#f7f7f7; padding:2px 4px;}
  </style>
</head>
<body>
  <h1>Budget Speech / Budget Review Analysis (SA)</h1>

  <h2>KPI panel</h2>
  {{ kpi_html }}

  <h2>Thematic emphasis</h2>
  {{ theme_html }}

  <h2>Global sources</h2>
  <ul>
  {% for k,v in global_sources.items() %}
    <li><b>{{k}}</b>: <a href="{{v}}">{{v}}</a></li>
  {% endfor %}
  </ul>

  <h2>Method notes</h2>
  <ul>
    <li>Heuristic KPI extraction via regex; adjust patterns in <code>src/extract/kpi_extract.py</code>.</li>
    <li>Theme counts are keyword-based; extend in <code>src/nlp/themes.py</code>.</li>
  </ul>
</body>
</html>
"""

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--indir', required=True)
    ap.add_argument('--outdir', required=True)
    args=ap.parse_args()

    cfg=yaml.safe_load(Path(args.config).read_text())
    global_sources = cfg.get('global_sources', {})

    indir=Path(args.indir)
    outdir=Path(args.outdir); outdir.mkdir(parents=True, exist_ok=True)

    kpis=pd.read_csv(indir/'compare_kpis.csv')
    themes=pd.read_csv(indir/'themes.csv')

    kpi_table = kpis.to_markdown(index=False)
    theme_pivot = themes.pivot_table(index=['theme'], columns=['year'], values='count', aggfunc='sum', fill_value=0).sort_values(by=list(sorted(themes['year'].unique()))[-1], ascending=False)
    theme_table = theme_pivot.to_markdown()

    md = Template(MD_TMPL).render(kpi_table=kpi_table, theme_table=theme_table, global_sources=global_sources)
    (outdir/'report.md').write_text(md, encoding='utf-8')

    kpi_html = kpis.to_html(index=False)
    theme_html = theme_pivot.to_html()
    html = Template(HTML_TMPL).render(kpi_html=kpi_html, theme_html=theme_html, global_sources=global_sources)
    (outdir/'report.html').write_text(html, encoding='utf-8')

    print(f"Wrote: {outdir/'report.md'}")
    print(f"Wrote: {outdir/'report.html'}")

if __name__=='__main__':
    main()
