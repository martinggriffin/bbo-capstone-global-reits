# Model Card: UK REIT 60-Day Large-Fall Classifier

## Current file update - 31 December 2026

The hub now includes seven completed calculation notebooks and the Module 9 R6 report and full pack. [Current results](../RECONSTRUCTION_STATUS.md) give the definitions and output summaries for the latest calculations. [Module 9](M09_Decision_Trees.md) records the decision-tree study. The earlier study documentation below is retained with its original samples and definitions.


Completed on the course template (Module 25 final project templates). Draft, 21 December 2026; documentation revised 31 December 2026. Covers Stage 1, Module 7. All figures re-checked against the saved outputs of M7_Capstone_Oversampling_CV.ipynb.

Verification update, 31 December 2026: the existing nine implementation tests pass. The historical figures below are saved study results; they were not independently rerun on licensed inputs in this update. See the [verification register](verification_2026_12_31.md).

## 1. Model Description

&nbsp;

Input: thirteen daily features known at the close, built from the equal-weighted UK REIT sector index, the FTSE 100, the 10-year gilt yield and Bank Rate (listed in docs/datasheet.md, section 4). Rates are lagged one day.

&nbsp;

Output: a probability that the sector index will fall 10% or more below today's close at some point in the next 60 trading days. A probability of 0.5 or more is treated as a warning flag.

&nbsp;

Model Architecture: logistic regression on standardised features (scikit-learn, C = 1.0), trained with random oversampling of warning days to a ratio of 0.5 warning days per normal day, applied inside each training block only. This setting was chosen from a grid of 36 (random forest depth 3, 6 or unlimited × minimum leaf size 1, 25 or 100, and logistic regression C of 0.01, 0.1 or 1, each with oversampling ratio 0, 0.5 or 1.0) on walk-forward MCC alone. The code is in src/models.py and src/run_pipeline.py.

&nbsp;

| Item | Setting |
|---|---|
| Development period | 22 September 1995 to 4 May 2020, 6,079 days, 21.0% warning days |
| Validation | Five expanding walk-forward folds, each separated from its training data by a 60-day purge gap |
| Holdout | 30 July 2020 to 27 August 2026, 1,535 days, 32.8% warning days; used for the selected model and the leaky comparator |
| Benchmarks | Never flag; persistence (flag if the sector has already fallen 10% within the last 60 days) |

## 2. Performance

&nbsp;

Measured by MCC (Matthews correlation coefficient), which is 0 for no skill and 1 for perfect prediction, with sensitivity (share of falls caught) and precision (share of flags that were right). Accuracy is shown but not used to choose, because a model that never flags scores 80% on these data.

&nbsp;

Walk-forward validation, development period

| Model | Accuracy | Sensitivity | Precision | MCC | AUC |
|---|---|---|---|---|---|
| Never flag | 80.1% | 0.0% | – | 0.000 | – |
| Persistence | 74.8% | 35.7% | 36.5% | 0.204 | – |
| Logistic regression, no oversampling | 77.2% | 27.3% | 39.5% | 0.196 | 0.562 |
| Logistic regression, ratio 0.5 (chosen) | 75.0% | 34.4% | 36.4% | 0.199 | 0.566 |
| Logistic regression, ratio 1.0 | 71.3% | 40.2% | 32.4% | 0.178 | 0.561 |
| Random forest, depth 6, no oversampling | 79.6% | 2.8% | 34.6% | 0.047 | 0.499 |

&nbsp;

Holdout results: selected model and benchmarks

| Model | Accuracy | Sensitivity | Share flagged | MCC | 95% interval for MCC |
|---|---|---|---|---|---|
| Logistic regression, ratio 0.5 (chosen) | 67.2% | 0.0% | 0.0% | 0.000 | 0.000 to 0.000 |
| Persistence | 60.2% | 36.6% | 31.0% | 0.084 | −0.111 to 0.313 |
| Never flag | 67.2% | 0.0% | 0.0% | 0.000 | – |

Intervals are from a block bootstrap, which allows for overlapping 60-day labels.

&nbsp;

Reading the results: in validation the chosen model matched persistence (MCC 0.199 against 0.204) and did not beat it. On the holdout it raised no flags. None of the models tested outperformed the persistence benchmark.

## 3. Limitations

&nbsp;

- The relationship moved. On 64% of holdout days the sector's 252-day sensitivity to gilt moves lay outside its 1st to 99th percentile range in the development years, and holdout falls were more common (32.8% against 21.0%). A model trained on 1995 to 2020 has not seen these conditions.

- Survivor panel and thin early history (docs/datasheet.md, section 5).

- Price returns only; dividends and trading costs are not included.

- The model selected solely using walk-forward validation was scored once on the holdout; the model selected using the leaky procedure was also scored on the same holdout for comparison. One holdout period covers the 2022 rate rise. A single period cannot show how the model would perform in other rate cycles.

- A separate phase-two test (14 December 2026) on total returns reported a holdout MCC of 0.259 for a logistic model against 0.053 for persistence, with a 95% interval for the difference of −0.02 to +0.39. That notebook has not been located for re-checking, so the result is not relied on here. Whether the phase-two experiment reused the holdout remains unverified; it must not be treated as an independent test.

## 4. Trade-offs

&nbsp;

- Oversampling moves the balance between catching falls and false alarms. In validation, oversampling to 1:1 raised sensitivity from 27.3% to 40.2% and lowered precision from 39.5% to 32.4%. AUC stayed at about 0.56, so it shifted the trade-off without adding skill.

- Validation method changes the answer. Oversampling before a shuffled split put copies of the same days in training and validation (97% of warning days in fold 1). A deep random forest then scored MCC 0.988, against −0.041 when tested in date order. Flexible models gain most from this leak, so the leaky scores favour them.

- Simple models were more stable. Random forests scored lower than logistic regression in date-ordered validation.

- In Module 8, a nearest-neighbour model on a related target (20-day gilt sensitivity) had MCC 0.315 on its test period against 0.118 for persistence. On the next 90 dates it predicted the same class every time, so that advantage was not confirmed. All of its correct "low" calls came from one episode in April and May 2025. A separate test of holding shares or cash found that tuned models did not beat buy and hold (stage1/M08_Nearest_Neighbours_Tuning).

- Use: the model is suited to studying whether warning is possible. It is not suited to trading or investment decisions.
