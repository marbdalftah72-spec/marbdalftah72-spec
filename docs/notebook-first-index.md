# Notebook-First Index — How to Read This Work

This page applies a simple, proven idea to every project linked from my
profile: **a notebook (or a runnable example) is the documentation, the
test, and the demo at the same time.** Read top to bottom, run the cells,
and the numbers you see are the numbers the project reports.

## The pattern

1. **Quick start first.** Each project opens with the shortest path to a
   working result — ideally a handful of lines — before any theory.
2. **Layered depth.** A high-level entry point for a fast result, with the
   lower-level pieces exposed underneath for anyone who wants to change
   how it works. Approachable on the surface, hackable below it.
3. **Examples are tests.** Worked examples carry their real outputs, and
   assertions sit next to the code they check, so documentation cannot
   silently drift away from behaviour.
4. **Run it without installing.** Where a project is notebook-based, a
   hosted notebook link (for example Google Colab) beats clone-and-configure
   instructions for a first look.
5. **Cite the source.** Datasets, papers, and prior work are credited in
   the repository, with the exact split or protocol behind every metric.

## Where to start

| Project | Start here | Verified result quoted in the repo |
|---|---|---|
| [ele261-workbench](https://github.com/marbdalftah72-spec/ele261-workbench) | Casting defect detection: dataset protocol, preprocessing, unified evaluation | 7,348 images; Custom CNN 76.36%; MobileNetV2 715/715 on that test split |
| [Advanced-Machine-Learning-Suite](https://github.com/marbdalftah72-spec/Advanced-Machine-Learning-Suite) | Churn benchmarking plus Q-learning and DQN in one executed notebook | Metrics reported in the notebook itself |
| [algorithms-encyclopedia-benchmark-lab](https://github.com/marbdalftah72-spec/algorithms-encyclopedia-benchmark-lab) | Algorithms from scratch, property tests against brute-force oracles | 21,613 lines, 323 tests |
| CogitoLearn (private repository) | Multimodal, evidence-grounded learning engine: avatar interface with retrieval over lecture material | Described in the profile README; code not public |
| Rijal al-Isnad | Narrator mind-map book generated programmatically, two pages per narrator | 8,484 narrators, 16,968 pages |

## Reading order for a reviewer

1. Open the quick start and run it.
2. Check the metric table against the protocol notes (split, seed, baseline).
3. Read the low-level module only if you want to change the method.

## Notes on honesty of numbers

- A metric is always quoted with its split and protocol; a perfect score
  on one test split is reported as exactly that, not as a general claim.
- Synthetic or simulated data is labelled as such in the repository.
- If a result cannot be reproduced from the repository, it does not belong
  in the README.
