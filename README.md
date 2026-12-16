# doc-readability-stats

Computes Flesch Reading Ease, Flesch–Kincaid grade, Gunning Fog, SMOG, word frequency, and estimated reading time. Written in Python for document parsing, diffing, and publishing, it runs locally and its test suite is fully testable offline.

## Problem

Readability scores guide docs for real audiences. This analyser computes the classic metrics from syllable heuristics with no external corpora.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Analyse a document:

```bash
doc-readability-stats docs/guide.md --json
```

3. Custom reading speed:

```bash
doc-readability-stats docs/guide.md --wpm 150
```

## Architecture

Syllables are estimated by vowel-group counting with silent-e adjustment. Fog and FK grade use average sentence length and syllables per word; SMOG scales polysyllabic counts to 30 sentences. Top words exclude ≤2-letter tokens.

## Usage

```python
from doc_readability_stats import analyse_text

stats = analyse_text(text)
print(stats["flesch_kincaid_grade"])
```

CLI flags: positional `files` (or stdin), `--wpm`, and `--format {text,json}`.

## License

Apache-2.0. See [LICENSE](LICENSE).
