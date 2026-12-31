# Module 5: Generalisation and the Bias–Variance Trade-Off

## Current files - 31 December 2026

Wine and UK time-series split comparisons are complete.

- [Current calculation notebook](../../notebooks/M5_Splitting_Reconstructed_31Dec2026.ipynb)
- [Complete executed calculation pack](../../Imperial_ML_Calculations_Through_M9_31Dec2026.zip)
- [Current results and study definitions](../../RECONSTRUCTION_STATUS.md)
- [Drive copy of the calculation pack](https://drive.google.com/file/d/1wNcjo7uGGZwgSm3aqCGzV7FNNUJ6PDEm/view)

The original narrative below records the earlier study. Use the current results page for the 31 December calculations where the sample or definition differs.

## Earlier study record

Capstone, Stage 1

| | |
|---|---|
| Programme | Professional Certificate in Machine Learning and Artificial Intelligence, Imperial College Business School |
| Module | 5 of 25: Generalisation Theory and the Bias–Variance Trade-Off |
| Author | Martin Griffin |
| Work dated | 23 November 2026 |
| Status | Current calculation notebook and result pack available; original study below retained as an archive |

Purpose. To test whether the way data is split changes the answer to "does the model work?".

## 1. Capstone component for this module

&nbsp;

| Component | What the course asked | What was done |
|---|---|---|
| 5.1 Analysing how data splitting affects model performance | Compare split ratios and the role of a validation set | Course code run on the wine data, then on Irish house prices, US REITs and ten UK REITs, comparing random and time-ordered splits |

## 2. Technical learning

&nbsp;

- Training, validation and test sets: the validation set is where choices between options are made, so the test set remains an independent final check.

- Split ratios and sampling variation: on small data, the random draw can matter more than the ratio.

- Time-ordered splits and walk-forward validation: training on earlier dates and testing on later ones, as a model would be used in practice.

- Bias–variance trade-off: flexible models can fit noise in training data and score poorly on new data.

## 3. Practical application

&nbsp;

| Item | Detail |
|---|---|
| Question | In these experiments, did a random split give a higher score than a time-ordered split on property data? |
| Data | Course wine data (178 rows); Irish house price index (official statistics); US REIT prices and ten UK REITs (licensed; not hosted) |
| Method selection | The same models scored under random and chronological splits, then under walk-forward validation, against a majority-class baseline |
| Checks | Block bootstrap intervals; Holm adjustment for running several tests at once; features aligned to publication dates |

## 4. Findings

&nbsp;

| # | Finding | Evidence | Limitation |
|---|---|---|---|
| 1 | On the wine data, the random draw mattered more than the split ratio | Reported in private working notes (supporting outputs not independently verified in this repository): across 30 seeds, mean test accuracy 94.3% (60:20:20) and 94.9% (70:15:15), each ranging about 85%–100% | Course data, 178 rows |
| 2 | In each of the three property experiments, the random split scored higher than the time-ordered split | Test accuracy, random against chronological: Irish 79.6% vs 61.2%; US REITs 82.5% vs 25.0%; UK REITs 56.4% vs 46.8% | One split per data set |
| 3 | On UK REITs, the tested models did not outperform a majority-class baseline under walk-forward validation | 52.4% against 52.8% for always predicting the training majority | Daily direction only |
| 4 | Flexible models showed the largest gap between random and walk-forward results | Reported in private working notes (supporting outputs not independently verified in this repository): random forest 85% and gradient boosting 84% on a random split; 53–54% walk-forward | Intervals for every model's edge over the baseline span zero |
| 5 | Aligning data to publication dates lowered the Irish score | Reported in private working notes (supporting outputs not independently verified in this repository): 74.5% to 66.5% | Release lag estimated at about seven weeks |

The gap between random and time-ordered results is consistent with leakage from overlapping forward windows, which place near-identical rows in both training and test sets. This mechanism was not tested separately.

## 5. Implications for the capstone

&nbsp;

- Split by date, keeping all REITs for one day together.

- Use walk-forward validation with a gap at least as long as the forecast horizon, and keep a final period untouched.

- Fit scaling on each training window only.

- Compare models on walk-forward results, against a majority baseline.

## 6. Limitations

&nbsp;

- Price returns, not total returns, for the UK REIT series.

- Overlapping targets. Forward windows overlap, so neighbouring rows are not independent.

- Multiple testing. After a Holm adjustment, no model's edge was significant.

- Results apply to the data sets and models tested here.

- Not investment advice. This is course work.

## 7. Files

&nbsp;

| File | Where | Status |
|---|---|---|
| M5_1_UK_REIT_Splitting.ipynb | notebooks/ | Present with saved outputs; empirical rerun not performed |
| M5_1_Property_TimeSeries_Splitting.ipynb | notebooks/ | Present with saved outputs; empirical rerun not performed |

See [How this work was produced](../../README.md#10-how-this-work-was-produced).
