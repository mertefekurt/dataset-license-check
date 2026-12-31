# dataset-license-check

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check dataset-license-check`. This repository is archived.

Audit dataset license notes for usage rights, attribution, and commercial limits.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `unknown-license` | high | Dataset license unknown | Resolve license before use |
| `missing-attribution` | medium | Attribution requirements missing | Document attribution |
| `commercial-unknown` | low | Commercial use unclear | Check commercial rights |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/dataset-license-check.git
cd dataset-license-check
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
license unknown attribution missing commercial unknown
```

```bash
dataset-license-check examples/sample.txt
```

```text
# dataset-license-check report

risk level: **high**
score: `9`
records scanned: `1`

## Findings

- **high** `unknown-license` in `line:1`: dataset license unknown
  - recommendation: resolve license before use
- **medium** `missing-attribution` in `line:1`: attribution requirements missing
  - recommendation: document attribution
- **low** `commercial-unknown` in `line:1`: commercial use unclear
  - recommendation: check commercial rights
```

A record that passes every check looks like this:

```text
license cc-by attribution required commercial allowed
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/dataset_license_check/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
