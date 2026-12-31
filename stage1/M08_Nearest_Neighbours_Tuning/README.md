# Module 8: Nearest Neighbours and Hyperparameter Tuning

## Current files - 31 December 2026

Historical rerun and all 30 sensitivity combinations are complete.

- [Current calculation notebook](../../notebooks/M8_Reconstructed_Support_31Dec2026.ipynb)
- [Complete executed calculation pack](../../Imperial_ML_Calculations_Through_M9_31Dec2026.zip)
- [Current results and study definitions](../../RECONSTRUCTION_STATUS.md)
- [Drive copy of the calculation pack](https://drive.google.com/file/d/1wNcjo7uGGZwgSm3aqCGzV7FNNUJ6PDEm/view)

The original narrative below records the earlier study. Use the current results page for the 31 December calculations where the sample or definition differs.

## Earlier study record

Capstone, Stage 1

| | |
|---|---|
| Course | Professional Certificate in Machine Learning and Artificial Intelligence, Imperial College Business School |
| Module | 8 of 25: Nearest Neighbour Methods |
| Author | Martin Griffin |
| Work dated | December 2026 |
| Updated | 31 December 2026 |
| Status | Current calculation notebook and result pack available; original study below retained as an archive |

Purpose. To test whether a tuned nearest-neighbour model can tell, in advance, when UK listed property will be highly sensitive to gilt yields, and whether tuning adds anything over simpler models. Three further experiments apply tuning to interest rates and inflation, to one company (British Land) and to 54 years of US property shares.

In one line. Tuning chose sensible settings every time, but no tuned model beat its simple benchmark on data it had not seen in a way that lasted.

## 1. Capstone component for this module

&nbsp;

| Component | What the course asked | Status |
|---|---|---|
| 8.1 Identifying applications of hyperparameter tuning | A domain example, the hyperparameters that matter, the trade-offs, and how the findings apply to the capstone | Posted on Canvas 28 December 2026: [capstone_8_1_post.md](capstone_8_1_post.md) |

## 2. Technical learning

&nbsp;

- k-nearest neighbours: classifying a case by the outcomes of the k most similar past cases.

- Choice of k: small k follows the training data closely (high variance); large k smooths it (high bias).

- Distance: features must be standardised, or the one with the largest units dominates. Euclidean (p = 2) and Manhattan (p = 1) distance were both tested.

- Cut-off: a separate setting from k. It should come from the cost of each mistake, not from a default of 50%.

- Hyperparameter tuning: choosing settings from validation results only, never from the test period. Here a grid search on date-ordered folds with a 30-session gap, scored by Brier score.

## 3. Practical application

&nbsp;

| Experiment | Question | Notebook |
|---|---|---|
| 1. Rate sensitivity | Will the UK sector be highly sensitive to gilt yields over the next 20 trading days? | [M8_KNN_Tuning_UK_REITs](../../notebooks/M8_KNN_Tuning_UK_REITs.ipynb) |
| 2. Rates and inflation (the 8.1 post) | Can similar past months forecast the three-month change in gilt yields and inflation? | [M8_KNN_Rates_and_Inflation](../../notebooks/M8_KNN_Rates_and_Inflation.ipynb) |
| 3. British Land | When should an investor hold the shares, and how much rate risk do they carry? | [M8_British_Land_Rates_Tuning](../../notebooks/M8_British_Land_Rates_Tuning.ipynb) |
| 4. US REITs | Does the result in experiment 3 hold over 54 years? | [M8_US_REIT_Tuning_Test](../../notebooks/M8_US_REIT_Tuning_Test.ipynb) |

Set-up of experiment 1:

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

### Experiment 1: rate sensitivity

&nbsp;

| # | Result | Evidence | Limitation |
|---|---|---|---|
| 1 | Tuning chose the smoothest KNN tested | Best setting k = 81, Euclidean distance (Brier score 0.217 in cross-validation) | The largest k in the grid was chosen. A wider check on longer training folds put the best range at about 81 to 121, so a larger k would add little |
| 2 | KNN and logistic regression beat persistence on the test period | MCC 0.315 (KNN) and 0.358 (logistic) against 0.118 for persistence; balanced accuracy 57.0% and 58.8% | Overlapping 20-day labels: only 21 non-overlapping test dates |
| 3 | The KNN gain was small and uncertain | 3.57 percentage points of accuracy over the base rate; 95% block-bootstrap interval 0 to 10 points | The interval includes zero |
| 4 | The skill came from rarely calling "low" | KNN found 16 of 111 low-sensitivity windows and 308 of 309 sensitive ones | 73.6% of test dates were sensitive, so the base rate alone scores 73.6% accuracy |
| 5 | The advantage was not confirmed in the follow-up | On the next 90 dates every model had 50% balanced accuracy. KNN predicted "sensitive" every time and missed all 9 low windows | 90 dates, 5 non-overlapping |
| 6 | Tree models did not beat the base rate | Saved original notebook output, section 11: random forest MCC 0.013; gradient boosting 0.000 on the test period. See the [evidence extract](../../docs/verification_2026_12_31.md#module-8-recovered-evidence) | One grid each |
| 7 | KNN ranking of companies showed limited persistence | Saved original notebook output, section 12: expanding monthly KNN regression (k = 31), 22 months, top-three win rate 0.63636 (14/22), mean relative return 0.107 percentage points per month; bottom three 0.256 points; mean rank correlation 0.042424. See the [evidence extract](../../docs/verification_2026_12_31.md#module-8-recovered-evidence) | Before trading costs; 22 months |

Two further checks were run on 28 December 2026, after the test result was known. They explain the result and are not new evidence for the model.

- Shuffling misleads. With shuffled folds, tuning would have chosen k = 5 and reported an MCC of 0.58. In date order the same setting scored 0.08.

- One episode explains the score. All 17 "low" calls fell between 4 April and 6 May 2025. The 95% interval for KNN's lead over persistence runs from −0.20 to +0.51.

![Error by k, shuffled and in date order](../../results/m8_choosing_k.png)

![When the model called low sensitivity](../../results/m8_one_episode.png)

### Experiment 2: rates and inflation

&nbsp;

KNN regression on two features (10-year gilt yield, and CPI inflation lagged two months), with 272 training, 33 validation and 32 test months.

| Mean absolute error, test | KNN (k = 3) | No change |
|---|---|---|
| Gilt yield, percentage points | 0.305 | 0.244 |
| Inflation, percentage points | 0.710 | 0.500 |

No change also won in validation, at every k tried. In 20 of the 33 validation months inflation was above anything in the training data, so there were no close neighbours to find.

### Experiment 3: British Land

&nbsp;

Each month the rule holds British Land or cash. Thirty-seven settings of logistic regression and gradient boosting were tuned in date order on 1994 to 2012 and tested on January 2013 to October 2026, with 0.6% to buy (including stamp duty) and 0.1% to sell.

| Rule | £10,000 became | Return a year | Worst fall | Trades |
|---|---|---|---|---|
| Buy and hold | £13,439 | 2.2% | −53% | 1 |
| Tuned model (logistic, C = 0.001) | £12,700 | 1.7% | −55% | 5 |
| Cash at Bank Rate | £12,497 | 1.6% | None | 0 |
| Ten-month trend rule | £8,758 | −1.0% | −54% | 30 |
| Most flexible model | £8,430 | −1.2% | −59% | 69 |

- The best setting only matched a constant guess in validation (Brier score 0.2564 for both). Three of 37 settings beat buy and hold in the test, but validation ranked them 4th, 9th and 16th.

- One month, November 2020 (+35.3%), supplied the whole return. Without it, holding earned 0.0% a year.

- The same data is better at measuring risk than at timing. From August 2022 to October 2026, a one-point rise in the 10-year gilt yield went with a fall of 16.7% in British Land in the same month (95% interval −22.1% to −11.2%, 51 months). From December 1994 to July 2022 the figure was −2.2%, with an interval that includes zero. These are total moves, not adjusted for the wider market, so they are larger than the market-adjusted figures elsewhere in this repository.

- All ten UK REITs show a similar figure since August 2022, from −11.3% to −16.7%.

![Validation error and test return for 37 settings](../../results/m8_british_land_settings.png)

![British Land and gilt yields](../../results/m8_british_land_rates.png)

### Experiment 4: US REITs

&nbsp;

The same method on the FTSE Nareit equity index with dividends, tuned on 1972 to 1999 and tested on January 2000 to October 2026, with 0.10% a trade.

| Rule | Return a year | Worst fall |
|---|---|---|
| Buy and hold | 9.8% | −68% |
| Tuned in date order (logistic, C = 0.01) | 9.5% | −65% |
| Ten-month trend rule | 8.0% | −45% |
| Tuned on shuffled data (logistic, C = 0.1) | 7.3% | −55% |
| Most flexible model | 3.8% | −68% |

- None of the 37 settings beat buy and hold.

- The most flexible model made no errors on its training data. Its test return moved between 1.3% and 3.8% a year with the random seed and the rounding of the data.

![US REITs, validation error and test return for 37 settings](../../results/m8_us_reit_settings.png)

## 5. Implications for the capstone

&nbsp;

- Tuning helps only within what the features can show. The best KNN used a large k, and the best models in experiments 3 and 4 were the most restrained. Both are close to predicting the average.

- Look at the dates behind a score. One episode explained the KNN result, and one month explained the British Land return.

- Measuring rate risk is a more promising use of this data than forecasting falls.

- Report results against the base rate and persistence. A high accuracy here mostly reflects how often the sector was rate-sensitive.

- A separate follow-up period matters. The test-period advantage did not hold on new dates.

- If a tuning change moves the score by less than its bootstrap interval, stop tuning and try different features or a different model class.

## 6. Limitations

&nbsp;

- The −5% per 100 basis points threshold is an explicit modelling choice. The recovered original notebook contains code for −3%, −5% and −7% bounds and vote thresholds of 0.4 to 0.8. Its saved printed table shows only the −5% bound. The other bounds have not been independently rerun and their numerical results are not claimed here. See the [evidence extract](../../docs/verification_2026_12_31.md#module-8-recovered-evidence).

- Overlapping labels reduce the independent evidence; intervals use a block bootstrap.

- Survivor panel of ten companies; price returns as supplied.

- Experiment 2 uses data as revised today, not as first published.

- Experiment 3 is one company over 14 years. The price file misses some British Land dividends in the 2020, 2022 and 2026 financial years, so its returns may be slightly low. The August 2022 split was chosen knowing that rates had started to matter; starting in 2021, 2022 or 2023 gives −15.6% to −18.9%.

- Associations, not causes. Not investment advice. This is course work.

## 7. Files

&nbsp;

| File | Where | Status |
|---|---|---|
| Four notebooks, listed in section 3 | notebooks/ | Run with outputs. No data inside |
| capstone_8_1_post.md | This folder | The post on Canvas |
| src/hold_or_cash.py | This repository | The British Land test as a script. Runs on synthetic data |
| src/models.py | This repository | The KNN, logistic, forest and boosting grids and the tuning function, without data |
| src/run_pipeline.py --with-knn | This repository | Adds a tuned KNN to the Module 7 experiment |
| m8_british_land_37_settings.csv, m8_us_reit_37_settings.csv | results/ | Scores for every setting in experiments 3 and 4 |
| M8_400m_Capstone.ipynb | Author's saved files | Original located and reviewed on 31 December 2026. Only aggregate output extracts are hosted; embedded licensed inputs remain private |

See [How this work was produced](../../README.md#10-how-this-work-was-produced).
