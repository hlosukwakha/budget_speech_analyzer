from __future__ import annotations
import re
from dataclasses import dataclass, asdict
from typing import Dict, Any, Optional
from ..utils import first_match, read_pdf_text

@dataclass
class BudgetKPIs:
    year: int
    gdp_growth_2026: Optional[float] = None
    gdp_growth_2028: Optional[float] = None
    cpi_2026: Optional[float] = None
    deficit_2025_26_pct_gdp: Optional[float] = None
    deficit_2028_29_pct_gdp: Optional[float] = None
    debt_2025_26_pct_gdp: Optional[float] = None
    debt_2028_29_pct_gdp: Optional[float] = None
    tax_to_gdp_2025_26: Optional[float] = None
    notes: Dict[str, Any] = None

def extract_kpis(pdf_path: str, year: int, max_pages: int = 120) -> Dict[str, Any]:
    """Heuristic KPI extraction from text.
    Tuned for SA Budget Review style, but resilient across years.
    """
    text = read_pdf_text(pdf_path, max_pages=max_pages)
    def ffloat(x):
        return float(x.replace('%','').strip()) if x is not None else None

    k = BudgetKPIs(year=year, notes={})
    # Growth and inflation
    k.gdp_growth_2026 = ffloat(first_match(r"economy\s+is\s+expected\s+to\s+grow\s+by\s*([0-9\.]+)\s*per\s*cent\s*in\s*2026", text))
    k.gdp_growth_2028 = ffloat(first_match(r"forecast\s+to\s+reach\s*([0-9\.]+)\s*per\s*cent\s*by\s*2028", text))
    k.cpi_2026 = ffloat(first_match(r"Inflation\s+is\s+expected\s+to\s+increase\s+from\s+[0-9\.]+\s*per\s*cent\s*in\s*2025\s+to\s*([0-9\.]+)\s*per\s*cent\s*in\s*2026", text))

    # Deficit path
    k.deficit_2025_26_pct_gdp = ffloat(first_match(r"deficit\s+is\s+expected\s+to\s+narrows?\s+from\s*([0-9\.]+)\s*percent\s+of\s+GDP\s+in\s*2025/26", text))
    k.deficit_2028_29_pct_gdp = ffloat(first_match(r"to\s*([0-9\.]+)\s*percent\s+of\s+GDP\s+in\s*2028/29", text))

    # Debt
    k.debt_2025_26_pct_gdp = ffloat(first_match(r"stabilis\w+\s+as\s+a\s+share\s+of\s+GDP\s+in\s*2025/26,\s+at\s*([0-9\.]+)\s*per\s*cent", text))
    k.debt_2028_29_pct_gdp = ffloat(first_match(r"decline\s+to\s*([0-9\.]+)\s*per\s*cent\s+by\s*2028/29", text))

    # Tax to GDP
    k.tax_to_gdp_2025_26 = ffloat(first_match(r"tax-to-GDP\s+ratio\s+increases\s+to\s*([0-9\.]+)\s*percent\s+in\s*2025/26", text))

    # Policy flags (snippets for the report)
    for label, pat in [
        ("inflation_target", r"inflation\s+target\s+of\s*3\s*per\s*cent"),
        ("withdraw_tax_increase", r"R20\s*billion\s+tax\s+increase\s+.*withdrawn"),
        ("fiscal_anchor", r"introduce\s+legislation\s+requiring\s+each\s+new\s+administration\s+to\s+table\s+a\s+medium-term\s+fiscal\s+plan"),
    ]:
        m = re.search(pat, text, flags=re.IGNORECASE)
        k.notes[label] = bool(m)

    return asdict(k)
