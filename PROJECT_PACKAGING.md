# Project Packaging Manifest

How the Drive project archives map to canonical repositories. One repository
per independent project; delivery archives are history recorded in each
repo's PROVENANCE.md, never separate repositories.

| Canonical package | Folds in | Winning-copy rule |
|---|---|---|
| CogitoLearn | complete/final/full/avatar/quiz30 archive lineages | newest complete lineage; verified quiz variant wins; no-likeness assets only |
| cifar10-cnn-classifier | CIFAR-10 CNN notebooks | executed notebook wins |
| ELE261 anomaly-detection toolkit | source+docs archive, preprocessing notebook, downloader, workbench | source+docs wins; manifest and code shipped, third-party images not redistributed |
| RNN/LSTM crack classification | complete/optimized/delivery/fixed/team packages, executed notebooks, ResNet18 notebooks | complete package plus executed notebooks win |
| Inventory RL / Q-Learning | inventory notebook, handoff package, evaluation harness, RL submission | notebook plus evaluation harness in one repo |
| NLP project | NLP submission archive | single archive, traced results only |
| NileCraft CRM | packages, variants, ready, demo archives | one repo; variants in variants/ with comparison table; synthetic demo data only |
| Arabic web apps collection | Arabic store, courses, clinic booking, inventory/invoicing apps | one folder, README and screenshot per app |
| Islamic app (HTML) | final complete version, 102-file app series | final complete version wins; series becomes an apps/ index |
| Python scripts and planner | scripts/planner archive | curated folders with usage lines; exclusions listed in PROVENANCE.md |
| Tools collection | tools archives v1-v3, starter kits, templates | v3 wins; version history in CHANGELOG.md |

## Packaging rules

- README first screen: name plus literal category, one-sentence identity,
  quick start, results with dataset/split/seed, honest limitations.
- About text and topics set on every public repository.
- Metrics are quoted only from executed outputs, always with their split
  and scope attached.
- No secrets, no personal or customer data, no third-party dataset images
  in Git; manifests and download scripts instead.
- Superseded archives stay on Drive and are listed in PROVENANCE.md.
