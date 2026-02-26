.PHONY: help venv install fetch analyze report clean

PY?=python3
SSL_VERIFY ?= 1
VENV?=.venv
PIP=$(VENV)/bin/pip
PYV=$(VENV)/bin/python

help:
	@echo "Targets:"
	@echo "  make venv      - create virtualenv"
	@echo "  make install   - install Python deps"
	@echo "  make fetch     - download prior-year budget PDFs (2023-2025)"
	@echo "  make analyze   - extract KPIs + NLP signals and build comparison dataset"
	@echo "  make report    - generate reports/reports.html + reports/report.md"
	@echo "  make clean     - remove outputs and caches"

venv:
	$(PY) -m venv $(VENV)

install: venv
	$(PIP) install -U pip wheel
	$(PIP) install -r requirements.txt
	$(PYV) -m spacy download en_core_web_sm

fetch: venv
	$(PYV) scripts/fetch_budgets.py --config configs/budgets.yaml --outdir data/prior_years

analyze: venv
	PYTHONPATH=. .venv/bin/python scripts/analyze.py --config configs/budgets.yaml --outdir outputs

report: venv
	$(PYV) scripts/make_report.py --config configs/budgets.yaml --indir outputs --outdir reports

clean:
	rm -rf outputs reports __pycache__ .pytest_cache .mypy_cache $(VENV)
