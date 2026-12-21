# Module 8: Nearest Neighbours and Hyperparameter Tuning

Capstone, Stage 1

| | |
|---|---|
| Programme | Professional Certificate in Machine Learning and Artificial Intelligence, Imperial College Business School |
| Module | 8 of 25: Nearest Neighbour Methods |
| Author | Martin Griffin |
| Work dated | December 2026 |
| Status | Analysis complete and re-checked against the notebook outputs. The 8.1 post is not yet written |

Purpose. To test whether a tuned nearest-neighbour model can tell, in advance, when UK listed property will be highly sensitive to gilt yields, and whether tuning adds anything over simpler models.

## 1. Capstone component for this module

&nbsp;

| Component | What the course asked | Status |
|---|---|---|
| 8.1 Identifying applications of hyperparameter tuning | A domain example, the hyperparameters that matter, the trade-offs, and how the findings apply to the capstone | To write |

## 2. Technical learning

&nbsp;

- k-nearest neighbours: classifying a case by the outcomes of the k most similar past cases.

- Choice of k: small k follows the training data closely (high variance); large k smooths it (high bias).

- Distance: features must be standardised, or the one with the largest units dominates. Euclidean (p = 2) and Manhattan (p = 1) distance were both tested.

- Hyperparameter tuning: choosing settings from validation results only, never from the test period. Here a grid search on date-ordered folds with a 30-session gap, scored by Brier score.

## 3. Practical application

&nbsp;

| Item | Detail |
|---|---|
| Target | 1 if the sector's market-adjusted sensitivity to the 10-year gilt over the next 20 trading days is −5% or less per 100 basis points ("sensitive"), otherwise 0 ("low") |
| Data | Ten UK REITs, FTSE 100 and gilt yields, June 2021 to October 2026. Licensed price files not hosted |
| Features | Fourteen daily features: gilt level, change and curve slope, market and sector moves, momentum, volatility, rolling beta and correlation, dispersion across companies |
| Training | 730 dates, 15 September 2021 to 7 August 2024 |
| Test | 420 dates, 20 September 2024 to 20 May 2026, after a 30-session gap |
| Follow-up | 90 dates, 19 June to 23 October 2026, after the original study ended |
| Models | KNN (k of 5, 11, 21, 41 or 81; p of 1 or 2), logistic regression, random forest and gradient boosting, each tuned on the training dates only |
| Benchmarks | Training base rate (always predict the more common class); persistence (today's 20-day sensitivity continues) |

## 4. Findings

&nbsp;

| # | Result | Evidence | Limitation |
|---|---|---|---|
| 1 | Tuning chose the smoothest KNN tested | Best setting k = 81, Euclidean distance (Brier score 0.217 in cross-validation) | The largest k in the grid was chosen, so a larger k might do better |
| 2 | KNN and logistic regression beat persistence on the test period | MCC 0.315 (KNN) and 0.358 (logistic) against 0.118 for persistence; balanced accuracy 57.0% and 58.8% | Overlapping 20-day labels: only 21 non-overlapping test dates |
| 3 | The KNN gain was small and uncertain | 3.57 percentage points of accuracy over the base rate; 95% block-bootstrap interval 0 to 10 points | The interval includes zero |
| 4 | The skill came from rarely calling "low" | KNN found 16 of 111 low-sensitivity windows and 308 of 309 sensitive ones | 73.6% of test dates were sensitive, so the base rate alone scores 73.6% accuracy |
| 5 | The advantage was not confirmed in the follow-up | On the next 90 dates every model had 50% balanced accuracy. KNN predicted "sensitive" every time and missed all 9 low windows | 90 dates, 5 non-overlapping |
| 6 | Tree models did not beat the base rate | Random forest MCC 0.013; gradient boosting 0.000 on the test period | One grid each |
| 7 | KNN ranking of companies showed limited persistence | Expanding monthly KNN regression (k = 31): top three beat the ten-name average in 14 of 22 months by 0.11 points a month on average; the bottom three averaged 0.26 points; rank correlation 0.04 | Before trading costs; 22 months |

## 5. Implications for the capstone

&nbsp;

- Tuning helps only within what the features can show. The best KNN used the largest k, which is close to predicting the average.

- Report results against the base rate and persistence. A high accuracy here mostly reflects how often the sector was rate-sensitive.

- A separate follow-up period matters. The test-period advantage did not hold on new dates.

- If a tuning change moves the score by less than its bootstrap interval, stop tuning and try different features or a different model class.

## 6. Limitations

&nbsp;

- The −5% per 100 basis points threshold is an explicit modelling choice. Results at −3% and −7% were also run (section 28 of the notebook).

- Overlapping labels reduce the independent evidence; intervals use a block bootstrap.

- Survivor panel of ten companies; price returns as supplied.

- Associations, not causes. Not investment advice. This is course work.

## 7. Files

&nbsp;

| File | Where | Status |
|---|---|---|
| M8_400m_Capstone.ipynb | Author's Drive | Not uploaded: it embeds licensed price and company data |
| src/models.py | This repository | The KNN, logistic, forest and boosting grids and the tuning function from the notebook, without data |
| src/run_pipeline.py --with-knn | This repository | Adds a tuned KNN to the Module 7 experiment |

AI tools helped draft code and text. The analysis, checks and conclusions are the author's.
