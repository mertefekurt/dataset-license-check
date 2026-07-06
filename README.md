# Dataset License Check

> A small command-line review pass for dataset readiness.

![Dataset License Check cover](assets/readme-cover.svg)

Audit dataset license notes for usage rights, attribution, and commercial limits. The repository is intentionally plain: a small command, a visible rule surface, and enough examples to make the behavior inspectable.

## Signals in plain English

- `unknown-license` (high): dataset license unknown. Fix: resolve license before use.
- `missing-attribution` (medium): attribution requirements missing. Fix: document attribution.
- `commercial-unknown` (low): commercial use unclear. Fix: check commercial rights.

## Input and report

The reader accepts text, JSON, JSONL, or CSV. The default report is readable in a terminal or pull request; `--json` keeps the same findings available to automation.

## Demo

```bash
git clone https://github.com/mertefekurt/dataset-license-check.git
cd dataset-license-check
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
dataset-license-check examples/sample.txt
dataset-license-check examples/sample.txt --json
```

## Sanity checks

```bash
ruff check .
pytest
python -m dataset_license_check --help
```
