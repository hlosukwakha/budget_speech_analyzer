from __future__ import annotations
import re
from pathlib import Path
from typing import Iterable, Dict, Any, Optional

def read_pdf_text(pdf_path: str | Path, max_pages: Optional[int]=None) -> str:
    """Fast-ish PDF text extraction with PyMuPDF if available, else pdfminer.
    Designed to be robust rather than perfect.
    """
    pdf_path = str(pdf_path)
    try:
        import fitz  # PyMuPDF
        doc = fitz.open(pdf_path)
        pages = range(min(len(doc), max_pages)) if max_pages else range(len(doc))
        parts = []
        for i in pages:
            parts.append(doc.load_page(i).get_text("text"))
        return "\n".join(parts)
    except Exception:
        from pdfminer.high_level import extract_text
        if max_pages is None:
            return extract_text(pdf_path)
        return extract_text(pdf_path, page_numbers=list(range(max_pages)))

def first_match(pattern: str, text: str, flags=re.IGNORECASE|re.MULTILINE):
    m = re.search(pattern, text, flags)
    return m.group(1).strip() if m else None

def money_to_float(s: str) -> float:
    # accepts 'R6.12 trillion', 'R563.4 billion', '2 231.7' etc.
    s = s.strip().replace(',', '')
    s = re.sub(r'\s+', ' ', s)
    mult = 1.0
    if 'trillion' in s.lower(): mult = 1e12
    if 'billion' in s.lower(): mult = 1e9
    num = re.findall(r'[-+]?[0-9]*\.?[0-9]+', s.replace(' ', ''))
    if not num:
        raise ValueError(f"Cannot parse money from: {s}")
    return float(num[0]) * mult
