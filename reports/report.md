# Budget Speech / Budget Review Analysis (SA)

## Scope
- Baseline: **2026 Budget Review** (local PDF)
- Comparison set: prior years available in `data/prior_years/` (recommended: 2023–2025)

## KPI panel (extracted heuristically)
|   year |   gdp_growth_2026 |   gdp_growth_2028 |   cpi_2026 |   deficit_2025_26_pct_gdp |   deficit_2028_29_pct_gdp |   debt_2025_26_pct_gdp |   debt_2028_29_pct_gdp |   tax_to_gdp_2025_26 | notes                                                                               |
|-------:|------------------:|------------------:|-----------:|--------------------------:|--------------------------:|-----------------------:|-----------------------:|---------------------:|:------------------------------------------------------------------------------------|
|   2023 |             nan   |               nan |      nan   |                       nan |                       nan |                  nan   |                  nan   |                  nan | {'inflation_target': False, 'withdraw_tax_increase': False, 'fiscal_anchor': False} |
|   2024 |             nan   |               nan |      nan   |                       nan |                       nan |                  nan   |                  nan   |                  nan | {'inflation_target': False, 'withdraw_tax_increase': False, 'fiscal_anchor': False} |
|   2025 |             nan   |               nan |      nan   |                       nan |                       nan |                  nan   |                  nan   |                  nan | {'inflation_target': False, 'withdraw_tax_increase': False, 'fiscal_anchor': False} |
|   2026 |               1.6 |                 2 |        3.4 |                       nan |                       nan |                   78.9 |                   76.5 |                  nan | {'inflation_target': True, 'withdraw_tax_increase': True, 'fiscal_anchor': True}    |

## Thematic emphasis (keyword counts)
Top themes by year (higher count = more mentions in extracted text window).

| theme                 |   2023 |   2024 |   2025 |   2026 |
|:----------------------|-------:|-------:|-------:|-------:|
| digital_finance       |    329 |    358 |    331 |    314 |
| fiscal_sustainability |    220 |    183 |    145 |    162 |
| tax_policy            |    111 |    123 |    173 |    122 |
| water                 |     44 |     58 |    120 |    110 |
| social_wage           |     41 |     94 |     92 |     77 |
| transport_logistics   |     69 |     85 |     51 |     63 |
| local_government      |     34 |     30 |     38 |     45 |
| energy                |    125 |     43 |     52 |     41 |
| climate_finance       |     21 |     34 |     38 |     22 |

## Global context (starter pointers)
These links are included in `configs/budgets.yaml` so you can cite and extend the report:

- imf_weo_update_jan_2026: https://www.imf.org/en/publications/weo/issues/2026/01/19/world-economic-outlook-update-january-2026

- iif_global_debt_feb_2026_reuters: https://www.reuters.com/business/finance/government-spending-lifts-global-debt-record-348-trillion-2025-says-iif-2026-02-25/


## Notes on method & limitations
- PDF text extraction is imperfect; tables may require tuning.
- KPI extraction uses regex patterns that work well for SA Budget Reviews but can miss some items.
- Treat sentiment as a *proxy*; policy stance is best captured via structured KPIs + thematic emphasis.