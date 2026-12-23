<!-- Use this template for ML / CV / NLP experiment pull requests:
     append ?template=experiment.md to the compare URL.
     Delete sections that do not apply. -->

![GitHub](https://img.shields.io/badge/GitHub-Pull%20Requests-8250DF?logo=github&logoColor=white) ![Python](https://img.shields.io/badge/Python-experiments-3776AB?logo=python&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-metrics-F7931E?logo=scikitlearn&logoColor=white)

## Hypothesis

<!-- One or two sentences: what should improve, and why do you expect it? -->

## Change

<!-- Model, features, preprocessing, hyperparameters, or data change.
     Link the related issue with "Closes #..." when one exists. -->

## Data and split

- Dataset and version / source:
- Train / validation / test split (sizes and how the split was made):
- [ ] No test data was used for training, tuning, or feature selection (no leakage).
- [ ] Preprocessing (scaling, imputation, vocabulary) was fitted on training data only.

## Results

| Metric | Baseline | This change |
| --- | --- | --- |
|  |  |  |

<!-- Report metrics on the same split as the baseline.
     State the metric definition when it is not the library default. -->

## Reproducibility

```text
Command:
Seed:
Environment (Python and key library versions):
Result:
```

- [ ] The command above reproduces the reported result from a clean checkout.
- [ ] No passwords, tokens, personal data, or unlicensed datasets are included.
- [ ] README results were updated only if this is the new best on the same split.

## Risks and follow-up

<!-- Failure cases, classes or slices that got worse, and the next experiment. -->
