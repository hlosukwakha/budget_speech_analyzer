# scripts/fetch_budgets.py
from __future__ import annotations

import argparse
from pathlib import Path

import certifi
import requests
import yaml


def dl(url: str, path: Path, verify: bool = True, timeout: int = 60) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with requests.get(url, stream=True, timeout=timeout, verify=(certifi.where() if verify else False)) as r:
        r.raise_for_status()
        with open(path, "wb") as f:
            for chunk in r.iter_content(chunk_size=1024 * 256):
                if chunk:
                    f.write(chunk)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--insecure", action="store_true", help="Disable TLS certificate verification (last resort).")
    args = ap.parse_args()

    cfg = yaml.safe_load(open(args.config, "r", encoding="utf-8"))
    out = Path(args.outdir)
    verify = not args.insecure

    for name, url in cfg["budgets"].items():
        print(f"[fetch] {url}")
        dl(url, out / f"{name}.pdf", verify=verify)


if __name__ == "__main__":
    main()