# Drive Batch Projects — Manifest

![Google Drive](https://img.shields.io/badge/Google%20Drive-4285F4?logo=googledrive&logoColor=white)

A batch manifest for the software projects audited on Google Drive and
their path onto GitHub. Additive only: existing repositories and content
are kept and extended, never removed or replaced.

## Audit baseline (2026-12-23)

- 558 candidate units audited on Drive.
- About 38 independent eligible projects (AI/ML/CV/NLP/software) after
  collapsing 72 candidate units.
- 79 duplicate or superseded-version units — recorded, never uploaded
  as separate projects.
- 486 excluded units (video/media archives, training data only, model
  weights and environment parts, template families outside the field,
  and material without documented publication consent).
- 0 units were ready to upload exactly as stored: every candidate
  needed improvement first (README, secret sweep, run test, removal of
  large data or weights).

## Batch status — Drive candidate to live repository

Checked live on GitHub on 2026-12-23. "Slot covered" means a live
repository already covers that project slot, so the Drive copy must be
diffed against it before any upload — never uploaded as a duplicate.

| Drive batch candidate | Field | GitHub slot | Status |
|---|---|---|---|
| CogitoLearn (no-likeness package + RAG API) | AI/NLP | CogitoLearn | Slot covered (private repository); older Drive versions are duplicates |
| ELE261 defect detection / image processing | CV | [ele261-workbench](https://github.com/marbdalftah72-spec/ele261-workbench) | Slot covered; Drive data archives stay off GitHub |
| Crack classification NN notebooks | ML/CV | [Neural-Network](https://github.com/marbdalftah72-spec/Neural-Network) | Slot covered; notebooks already live there |
| RNN/LSTM crack classification | ML/RNN | [Neural-Network](https://github.com/marbdalftah72-spec/Neural-Network) | Slot covered; duplicate notebook copies excluded |
| CIFAR-10 CNN notebooks | ML/CV | [cifar10-cnn-classifier](https://github.com/marbdalftah72-spec/cifar10-cnn-classifier) | Slot covered; extra notebook copies are duplicates |
| RL / Q-Learning inventory project | ML/RL | [Advanced-Machine-Learning-Suite](https://github.com/marbdalftah72-spec/Advanced-Machine-Learning-Suite) | Slot covered; venv/libtorch parts excluded |
| pc-157 quick replies extension | Software | [quick-replies-extension](https://github.com/marbdalftah72-spec/quick-replies-extension) | Slot covered |
| Booking system family (clinic/salon/pitch/training/derma/repair) | Software | [clinic-booking-system](https://github.com/marbdalftah72-spec/clinic-booking-system) | One representative slot; the other five are variants, not separate uploads |
| Invoice/quote tool | Software | [arabic-invoice-pipeline](https://github.com/marbdalftah72-spec/arabic-invoice-pipeline) | Slot covered; diff before any upload |
| NLP course project package | NLP | — | Pending: needs README, secret sweep, and a run test before upload |
| Remaining small web tools (timers, converters, boards, planners) | Software | — | Pending batch: group as tools, one representative per template family |

## Gates before any further Drive upload

1. Diff against the live GitHub slot first; a covered slot is improved
   in place, never duplicated.
2. Secret and personal-data sweep; a package that fails stays local.
3. README with a quickstart that works from a clean clone, plus a smoke
   test that passes before CI is claimed.
4. Large artifacts (weights, datasets, PDFs) stay out of git history;
   link their location and record a checksum for verification.
5. Verified numbers only, always with context (dataset, split, command).
   An unmeasured metric is left as `TODO: measure`, never estimated.
6. One representative per template family; variants are documented as
   variants, not published as separate projects.

## What never enters this pipeline

- Video, media, and thumbnail archives.
- Training data without the project code that uses it.
- Model weights, virtual environments, and binary parts.
- Any material whose publication consent is not documented.
- Duplicate copies and superseded versions (79 units in the audit).
