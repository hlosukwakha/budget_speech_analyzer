from __future__ import annotations
from typing import List, Dict, Any
import re
import pandas as pd

DEFAULT_THEMES = {
    "energy": ["electricity", "Eskom", "grid", "renewable", "transmission", "load-shedding"],
    "transport_logistics": ["Transnet", "rail", "ports", "freight", "logistics"],
    "water": ["water", "sanitation", "licence", "infrastructure"],
    "local_government": ["municipal", "local government", "equitable share"],
    "fiscal_sustainability": ["debt", "deficit", "primary surplus", "fiscal anchor", "debt-service"],
    "social_wage": ["social wage", "grants", "basic education", "health", "social protection"],
    "tax_policy": ["personal income tax", "VAT", "fuel levy", "excise", "corporate income tax"],
    "climate_finance": ["carbon", "climate", "transition", "green", "resilience"],
    "digital_finance": ["open finance", "fintech", "stablecoin", "AI", "digital"],
}

def theme_counts(text: str, themes: Dict[str, List[str]] = DEFAULT_THEMES) -> pd.DataFrame:
    rows=[]
    lower=text.lower()
    for theme, kws in themes.items():
        c=0
        hits=[]
        for kw in kws:
            n=len(re.findall(re.escape(kw.lower()), lower))
            if n:
                hits.append((kw,n))
                c+=n
        rows.append({"theme": theme, "count": c, "top_hits": "; ".join([f"{k}:{n}" for k,n in sorted(hits,key=lambda x:-x[1])[:5]])})
    return pd.DataFrame(rows).sort_values("count", ascending=False)
