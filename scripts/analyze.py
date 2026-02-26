from __future__ import annotations
import argparse, json
from pathlib import Path
import pandas as pd
import yaml

from src.utils import read_pdf_text
from src.extract.kpi_extract import extract_kpis
from src.nlp.themes import theme_counts

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--outdir', required=True)
    args=ap.parse_args()

    cfg=yaml.safe_load(Path(args.config).read_text())
    out=Path(args.outdir); out.mkdir(parents=True, exist_ok=True)

    # Resolve input PDFs
    pdfs = []
    urls = cfg.get('base_urls', {})
    if '2026_review_local' in urls:
        pdfs.append((2026, Path(urls['2026_review_local'])))
    # prior years if fetched
    prior_dir = Path('data/prior_years')
    if prior_dir.exists():
        for p in sorted(prior_dir.glob('*.pdf')):
            # try infer year from filename
            y = None
            for token in p.stem.split('_'):
                if token.isdigit() and len(token)==4:
                    y=int(token)
            if y is None:
                # fallback: look for 2023/2024/2025 in stem
                for yy in (2025,2024,2023,2022,2021):
                    if str(yy) in p.stem:
                        y=yy
            if y:
                pdfs.append((y,p))
    if not pdfs:
        raise SystemExit('No PDFs found. Run: make fetch')

    kpi_rows=[]
    theme_rows=[]
    for year, path in sorted(pdfs, key=lambda x:x[0]):
        print(f"[year {year}] {path}")
        k = extract_kpis(str(path), year=year, max_pages=140)
        kpi_rows.append(k)

        text = read_pdf_text(str(path), max_pages=80)
        tdf = theme_counts(text)
        tdf['year']=year
        theme_rows.append(tdf)

    kpis = pd.DataFrame(kpi_rows).sort_values('year')
    kpis.to_csv(out/'compare_kpis.csv', index=False)
    (out/'kpis.json').write_text(json.dumps(kpi_rows, indent=2), encoding='utf-8')

    themes = pd.concat(theme_rows, ignore_index=True)
    themes.to_csv(out/'themes.csv', index=False)

    print(f"Wrote: {out/'compare_kpis.csv'}")
    print(f"Wrote: {out/'themes.csv'}")

if __name__=='__main__':
    main()
