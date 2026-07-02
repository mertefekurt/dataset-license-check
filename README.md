# dataset-license-check

> Audit dataset license notes for usage rights, attribution, and commercial limits.

## Field memo Overview

Audit dataset license notes for usage rights, attribution, and commercial limits. It solves review drift by turning plain-text plans into deterministic CI-friendly findings.

## Input Contract 49

Accepts dataset license note. The reader supports plain text, JSON, JSONL, and CSV so the
tool can fit into scripts, CI jobs, and review exports.

## CLI Walkthrough 49

```bash
python -m pip install -e ".[dev]"
dataset-license-check examples/sample.txt
dataset-license-check examples/sample.txt --json --fail-on medium
python -m dataset_license_check --help
```

## Rule Surface 49

| Rule | Severity | Meaning |
|---|---:|---|
| `unknown-license` | high | dataset license unknown |
| `missing-attribution` | medium | attribution requirements missing |
| `commercial-unknown` | low | commercial use unclear |

## Validation Notes 49

```bash
ruff check .
pytest
python -m dataset_license_check --help
```

Example risky input:

```text
license unknown attribution missing commercial unknown
```

Architecture: `cli.py` handles arguments, `core.py` reads and evaluates records, and
`rules.py` keeps the project-specific policy explicit.

License: MIT.
