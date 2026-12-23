# Duplicate Audit — Profile and Repositories

Audit date: 2026-12-23. Scope: all 154 repositories under
`marbdalftah72-spec` (name, description, topics) plus this profile
README (171 URLs, 36 badges, 99 repository links).

## Result in one line

No two repositories share a name, and no two share an exact
description. The repeats that do exist are navigation repeats inside
this README, plus four similarly named repository pairs that are
different in scope — distinguished below so a reviewer does not have
to guess.

## Similarly named pairs, and how they differ

| Pair | Difference |
|---|---|
| `kddcup99-anomaly-detection` vs `anomaly-detection-platform` | The first is a measured benchmark on the KDD Cup 99 network-intrusion dataset (Isolation Forest vs One-Class SVM vs LOF, scikit-learn). The second is a standard-library-only detection platform: univariate, multivariate, seasonal and streaming detectors with ensemble scoring, alert rules, persistence and reporting. Benchmark vs platform. |
| `arabic-document-intelligence-platform` vs `document-intelligence-platform` | The first is Arabic-specific: OCR invoices to validated fields, a human review queue, accounting exports and a SQLite audit trail. The second is language-general and dependency-free: ingestion, classification, entity/field extraction, summarization, TF-IDF search, compliance redaction and analytics. Arabic invoice workflow vs general document platform. |
| `Statistical-Data-Analysis-Python` vs `data-analysis-platform` | The first is exploratory analysis on Kaggle datasets with pandas, NumPy, Matplotlib and Seaborn (hypothesis testing, churn analysis). The second is a from-scratch pure-Python platform: dataframe core, statistics, time series, SVG charts, ML data prep and a SQL engine (~21,700 lines, 504 tests, zero dependencies, as stated in its description). Applied EDA vs built-from-scratch engine. |
| `chess-engine-lab` vs `static-analysis-platform` | Closest descriptions on the account ("standard-library-only … platform in Python"), unrelated domains: a chess engine with move generation, alpha-beta search and UCI, versus static analysis of Python codebases (AST, linting, security analysis). Shared engineering style, not shared code scope. |

## Repeats inside this README (intentional navigation)

Measured with `tools/duplicate_guard.py` (see below):

- Duplicate headings: **0** — every section title is unique.
- 12 featured repositories are each linked **5 times** (featured table,
  icon quick-links, all-repositories list, snapshot and focus areas):
  `algorithms-encyclopedia-benchmark-lab`, `arabic-ai-research-platform`,
  `ml-research-engineering-lab`, `data-analysis-platform`,
  `AI-Search-Algorithms-Pathfinding`, `inventory-optimization-rl`,
  `Advanced-Machine-Learning-Suite`, `Neural-Network`,
  `Statistical-Data-Analysis-Python`, `Supermarket-Management-System-CPP`,
  `Pharmacy-Management-System-CPP`, `ele261-workbench`.
- Portfolio and LinkedIn URLs repeat 5x and 4x for the same reason:
  header, connect section and footer.
- Badge alt texts repeat across sections (Python 5x, C++ 3x, NumPy 3x,
  Jupyter 3x, HTML5 2x, pandas 2x) because skills are shown both as a
  badge row and inside project rows.

These are kept on purpose: each repeat sits in a different navigation
context. Anything beyond this list appearing twice should be treated
as accidental and checked before publishing.

## Guard tool

`tools/duplicate_guard.py` (Python standard library only) re-runs this
check on any markdown file:

```bash
python3 tools/duplicate_guard.py README.md
python3 tools/duplicate_guard.py --self-test
```

It reports duplicate headings, URLs, badge alt texts and repository
links with counts, and exits non-zero only for duplicate headings —
the one category that is never intentional in a profile README.
