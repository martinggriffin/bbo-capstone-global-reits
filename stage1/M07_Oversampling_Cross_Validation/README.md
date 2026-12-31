# Module 7: Advanced Predictive Performance Evaluation

## Current files - 31 December 2026

Training-only selection, oversampling and purged validation calculations are complete.

- [Current calculation notebook](../../notebooks/M7_Validation_Reconstructed_31Dec2026.ipynb)
- [Complete executed calculation pack](../../Imperial_ML_Calculations_Through_M9_31Dec2026.zip)
- [Current results and study definitions](../../RECONSTRUCTION_STATUS.md)
- [Drive copy of the calculation pack](https://drive.google.com/file/d/1wNcjo7uGGZwgSm3aqCGzV7FNNUJ6PDEm/view)

The original narrative below records the earlier study. Use the current results page for the 31 December calculations where the sample or definition differs.

## Earlier study record

Capstone, Stage 1

| | |
|---|---|
| Programme | Professional Certificate in Machine Learning and Artificial Intelligence, Imperial College Business School |
| Module | 7 of 25: Advanced Predictive Performance Evaluation |
| Author | Martin Griffin |
| Work dated | 13–14 December 2026 |
| Status | Current calculation notebook and result pack available; original study below retained as an archive |

Purpose. To test whether oversampling and cross-validation, applied with leakage controls, give a usable warning of large falls in UK listed property.

## 1. Capstone component for this module

&nbsp;

| Component | What the course asked | What was done |
|---|---|---|
| 7.1 Oversampling and cross-validation | A plan for handling imbalanced data, cross-validation and tuning | Plan written, then run in a notebook to check each claim. Posted on Canvas 21 December 2026: [capstone_7_1_post.md](capstone_7_1_post.md) |

## 2. Technical learning

&nbsp;

- Imbalanced classes: when one outcome is uncommon, accuracy rewards a model that never predicts it.

- Oversampling: repeating minority-class rows in training so the model weights them more. It must be applied inside each training fold only.

- k-fold and walk-forward cross-validation: with time-ordered data, folds follow the calendar and a purge gap removes training labels that overlap the validation window.

- Tuning: choosing settings from validation scores, and why a leaky validation scheme selects the wrong settings.

## 3. Practical application

&nbsp;

| Item | Detail |
|---|---|
| Target | 60-day large fall: whether the equal-weighted UK REIT basket falls 10% or more within the next 60 trading days. About 23% of days carry the label; a 20% fall occurs on 6% |
| Fall calculation | The lowest close over the next 60 trading days compared with today's close. This catches a fall at any point in the window, not only on day 60 |
| Benchmarks | Never-flag; persistence (flag if the lowest close over the last 60 days was 10% or more below the close 60 days earlier) |
| Data | UK listed property sector index, 22 September 1995 to 27 August 2026 (7,674 days; licensed prices, not hosted), FTSE 100, Bank of England rates. An average of 1.9 companies a day in the 1990s, rising to 9.9 in the 2020s |
| Validation | Five walk-forward folds on 22 September 1995 to 4 May 2020 with a 60-day purge gap; holdout 30 July 2020 to 27 August 2026 (1,535 days), used for selected-model and leaky-comparator evaluation; block-bootstrap intervals. The code checks the purge gaps |

Two experiments are reported. Experiment 1 tested the oversampling plan on the price-return panel. Experiment 2 (phase two, 14 December 2026) compared several model types on a total-return series with rate features.

## 4. Findings

&nbsp;

| # | Exp. | Finding | Evidence | Limitation |
|---|---|---|---|---|
| 1 | 1 | Oversampling changed the balance between sensitivity and precision; it did not improve discriminatory performance in this experiment | Logistic regression sensitivity 27% → 40%, precision 40% → 32%; AUC unchanged | One model |
| 2 | 1 | Oversampling before the split inflated validation scores in a deliberate demonstration | 97% of positive validation rows were copies of training rows; a deep random forest scored MCC 0.99 under the leaky scheme and −0.04 walk-forward | Demonstration only |
| 3 | 1 | Leaky and leakage-controlled validation ranked the 36 tuning settings in opposite order | Rank correlation −0.61 | One grid of settings |
| 4 | 1 | The model selected with leakage-controlled validation did not generalise to the holdout | MCC 0.20 in cross-validation; 0 on 2020–2026 (no flags raised). Persistence 0.08, interval spanning zero | On 64% of holdout days, gilt sensitivity lay outside the range seen in the training years |
| 5 | 2 | Logistic regression with rate features scored the highest holdout MCC of the models tested, but no established improvement over persistence | Holdout MCC 0.259 against 0.053 for persistence; 95% interval for the difference −0.02 to +0.39 | Interval crosses zero. Notebook not located for re-checking, so not relied on in the model card |

## 5. Implications for the capstone

&nbsp;

- Apply oversampling inside training folds only, and tune on sensitivity, precision and MCC rather than accuracy.

- The relationship changed after the 2022 rate rise. Monitor the regime rather than rely on a forecast.

- Keep persistence as the benchmark.

## 6. Limitations

&nbsp;

- Survivor panel. Companies taken over are not included; the effect on results has not been established.

- Thin early history. Fewer companies have data before 2007.

- One holdout period.

- The model selected solely using walk-forward validation was scored once on the holdout; the model selected using the leaky procedure was also scored on the same holdout for comparison. Whether Experiment 2 reused the same holdout dates is pending verification, because that notebook has not been located. Until confirmed, Experiment 2's holdout should not be treated as independent.

- No trading costs in any de-risking test.

- Not investment advice. This is course work.

## 7. Files

&nbsp;

| File | Where | Status |
|---|---|---|
| M7_Capstone_Oversampling_CV.ipynb | notebooks/ | Present with saved charts and outputs. Reads licensed files from a local folder; empirical rerun not performed. |
| src/run_pipeline.py | This repository | The Experiment 1 method as a script, with tests |
| Phase-two notebook | Not located | To find and re-check |

See [How this work was produced](../../README.md#10-how-this-work-was-produced).
