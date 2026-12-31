# Module 6: Basics of Predictive Performance Evaluation

## Current files - 31 December 2026

Monthly forecast and regime-classification calculations are complete.

- [Current calculation notebook](../../notebooks/M6_Performance_Reconstructed_31Dec2026.ipynb)
- [Complete executed calculation pack](../../Imperial_ML_Calculations_Through_M9_31Dec2026.zip)
- [Current results and study definitions](../../RECONSTRUCTION_STATUS.md)
- [Drive copy of the calculation pack](https://drive.google.com/file/d/1wNcjo7uGGZwgSm3aqCGzV7FNNUJ6PDEm/view)

The original narrative below records the earlier study. Use the current results page for the 31 December calculations where the sample or definition differs.

## Earlier study record

Capstone, Stage 1

| | |
|---|---|
| Programme | Professional Certificate in Machine Learning and Artificial Intelligence, Imperial College Business School |
| Module | 6 of 25: Basics of Predictive Performance Evaluation |
| Author | Martin Griffin |
| Work dated | 30 November and 1 December 2026 |
| Status | Current calculation notebook and result pack available; original study below retained as an archive |

Purpose. To score forecasts of UK listed property with measures suited to each target, against a defined benchmark.

## 1. Capstone component for this module

&nbsp;

| Component | What the course asked | What was done |
|---|---|---|
| 6.1 Creating an execution plan for the capstone | A plan covering time, model improvement, collaboration and risk | Plan written for Stage 1 and the Stage 2 challenge, with milestones by module |
| Own-data practice (Stage 1) | Apply the module's measures | Two targets scored, set out below |

## 2. Technical learning

&nbsp;

- Regression measures: RMSE and out-of-sample R², which compares a forecast with a simple benchmark.

- Classification measures: the confusion matrix, sensitivity, specificity, precision and the Matthews correlation coefficient (MCC), which stays informative when classes are unequal in size.

- ROC curves, AUC and lift charts: how well a model ranks cases, separately from where the cut-off is set.

- Cost-based cut-offs: choosing the threshold from the cost of each type of error rather than using 0.5 by default.

## 3. Practical application

&nbsp;

| Target | Definition | Test period | Benchmark | Measures |
|---|---|---|---|---|
| A. Monthly return | Next month's return on the UK REIT sector | 251 months, January 2006 to November 2026 | Zero-return forecast | Out-of-sample R², RMSE |
| B. 60-day rate regime | Whether the sector will be rate-sensitive over the next 60 trading days, as defined in the Module 6 notebook | 3,131 days, April 2014 to August 2026 | Persistence: today's regime continues | Accuracy, sensitivity, specificity, precision, MCC, AUC, lift |

Data: quality-screened UK REIT panel from the Data Analytics capstone extension, 1993–2026 (licensed; not hosted), with Bank Rate and gilt yields from the Bank of England. Panel coverage before 2007 is thinner; both test periods start after 2005.

## 4. Findings

&nbsp;

| # | Target | Finding | Evidence | Limitation |
|---|---|---|---|---|
| 1 | A | None of the tested models outperformed the zero-return benchmark | Out-of-sample R²: historical mean −0.008; gilt fair-value gap −0.008; last month −0.807 | Monthly price returns |
| 2 | B | Accuracy alone was misleading | Never flagging a regime scored 56.1% accuracy | Base rate 43.9% |
| 3 | B | The random forest outperformed the never-flag model but identified a minority of rate-sensitive periods | Accuracy 68.8%, sensitivity 36.1%, MCC 0.385 | 0.5 cut-off |
| 4 | B | Persistence outperformed every model tested | Persistence: accuracy 75.9%, sensitivity 68.8%, MCC 0.508; it lies above every ROC curve | One test period |
| 5 | B | The random forest ranked days better than it classified them | Top decile held 2.08 times the average share of rate-sensitive days | Preliminary; not tested for significance |

## 5. Implications for the capstone

&nbsp;

- Monitor the rate regime rather than rely on a model to forecast it.

- Use persistence as the benchmark for regime targets.

- Choose measures that follow the decision: sensitivity, precision and MCC for regime calls, with the cut-off set from the cost of each error.

## 6. Limitations

&nbsp;

- Price returns, not total returns. London closes from the data provider carry no dividends.

- Costs are estimates. A missed regime is costed at 2.1% of 60-day excess return and a false alarm at 1.9%.

- Leaky benchmark shown for illustration only. A model given next month's gilt move scores R² +0.048; it is not a usable forecast.

- Pending verification: the exact regime definition, and whether any of the test period was used in model selection, are to be confirmed against the notebook.

- Not investment advice. This is course work.

## 7. Files

&nbsp;

| File | Where | Status |
|---|---|---|
| Memo (10 pages) and workbook | Drive, M6 folder | Not hosted |
| Current notebook | [Open notebook](../../notebooks/M6_Performance_Reconstructed_31Dec2026.ipynb) | Available |

See [How this work was produced](../../README.md#10-how-this-work-was-produced).
