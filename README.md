# Dataset License Check

![Dataset License Check cover](assets/readme-cover.svg)

Dataset License Check is meant for quick pull-request checks around dataset readiness. It favors explicit rules over a bulky dashboard.

## Files to open first

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
```

## Signals

| Signal | Level | What it flags | Fix direction |
| --- | --- | --- | --- |
| `unknown-license` | high | dataset license unknown | resolve license before use |
| `missing-attribution` | medium | attribution requirements missing | document attribution |
| `commercial-unknown` | low | commercial use unclear | check commercial rights |

## Finding map

![Workflow diagram](assets/readme-diagram.svg)

## Local check

```bash
git clone https://github.com/mertefekurt/dataset-license-check.git
cd dataset-license-check
python -m pip install -e ".[dev]"
dataset-license-check examples/sample.txt
```
