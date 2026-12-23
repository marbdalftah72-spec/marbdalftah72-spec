# Drive-Eligible Project Packaging — Cluster Modulo 6

A deterministic packaging standard for the Drive-eligible software projects
(AI/ML/CV/NLP/RAG/software) being brought onto GitHub. Additive only:
existing project content is kept and extended, never removed.

## Partition rule (no overlap, no gaps)

1. Take the eligible project list from the Drive audit
   (558 units audited; ~38 independent eligible projects,
   79 duplicates, 486 excluded).
2. Sort eligible projects by normalized slug (lowercase, hyphens), A to Z.
3. Assign index `i` to cluster `i mod 6`.
4. This document covers cluster 5: indices 5, 11, 17, 23, 29, 35
   (about 6 projects when the eligible count is 38).
5. Duplicates are recorded as `duplicate_of` their canonical project in the
   manifest; they never become separate repositories. Excluded units
   (video, non-software, private) never enter the pipeline.

## Per-repository package

- `README.md` — one-sentence identity, highlights with verified numbers
  only, quickstart that works from a clean clone, results table with the
  exact command and split, limitations stated plainly.
- `docs/MODEL_CARD.md` (ML/CV/NLP) — intended use, out-of-scope use,
  training data and splits, training procedure, evaluation, limitations.
- `docs/RESULTS.md` — seed, hardware, preprocessing, exact metric protocol.
- `requirements.txt` or `pyproject.toml` pinned from the real environment.
- `.gitignore`, `CHANGELOG.md`, and a smoke test under `tests/`.
- CI only where the tests actually pass locally first.
- Repository description matching the README first sentence, plus
  3-6 precise topics (for example `computer-vision`, `arabic-nlp`, `rag`).
- Large artifacts (weights, datasets, PDFs) stay out of git history:
  link their location and record a `SHA256SUMS` entry for verification.

## Honesty rules

- Verified numbers only, always with context. Examples of the standard:
  ELE261 casting — 7,348 images; Custom CNN 76.36%;
  MobileNetV2 715/715 on that held-out test split (split qualifier kept).
  Arabic platform — 16 modules, 718 tests.
  Rijal al-Isnad — 8,484 narrators, 16,968 pages.
- Any unmeasured metric is left as `TODO: measure`, never estimated.
- Secret and personal-data sweep before any push; a repository that
  fails the sweep is held locally, not published.
- A clean-clone quickstart test is the final gate before a repository
  is called packaged.
