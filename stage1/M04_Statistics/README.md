# Module 4: Statistics for Machine Learning

## Current files - 31 December 2026

Regression and PCA calculations are complete.

- [Current calculation notebook](../../notebooks/M4_Statistics_Reconstructed_31Dec2026.ipynb)
- [Complete executed calculation pack](../../Imperial_ML_Calculations_Through_M9_31Dec2026.zip)
- [Current results and study definitions](../../RECONSTRUCTION_STATUS.md)
- [Drive copy of the calculation pack](https://drive.google.com/file/d/1wNcjo7uGGZwgSm3aqCGzV7FNNUJ6PDEm/view)

The original narrative below records the earlier study. Use the current results page for the 31 December calculations where the sample or definition differs.

## Earlier study record

Capstone, Stage 1

| | |
|---|---|
| Programme | Professional Certificate in Machine Learning and Artificial Intelligence, Imperial College Business School |
| Module | 4 of 25: Statistics for Machine Learning |
| Author | Martin Griffin |
| Work dated | 21 November 2026 |
| Status | Current calculation notebook and result pack available; original study below retained as an archive |

Purpose. To measure the return, income and rate sensitivity of UK listed property, and how certain those measurements are.

## 1. Capstone component for this module

&nbsp;

| Component | What was done |
|---|---|
| 4.1 Evaluating ML competitions | Completed on the course discussion board |
| Own-data practice (Stage 1) | Estimation, regression and bootstrapping applied to ten UK REITs, June 2021 to June 2026 |

## 2. Technical learning

&nbsp;

- Maximum likelihood estimation: choosing the parameter values that make the observed data most likely.

- Correlation and regression: measuring how two series move together, and separating the effect of one driver from another in a two-factor regression.

- Principal components: measuring how much of the variation across many series comes from one common factor.

- Bootstrapping: resampling the data to estimate how much a statistic would vary, including block bootstrapping to respect the order of time.

## 3. Practical application

&nbsp;

| Item | Detail |
|---|---|
| Question | What did UK REITs return over five years, how strongly was that associated with gilt yields, and how stable are the estimates? |
| Data | Ten UK REITs (SGRO, LAND, BLND, UTG, BBOX, LMP, BYG, DLN, GPE, SHC), June 2021 to June 2026, with 129 dividends added to compute total returns; FTSE 100 price index; 10-year gilt yield (Bank of England) |
| Method selection | Single-factor regression first, then a two-factor regression to separate the gilt association from the market's |
| Uncertainty | Week-by-week and 8-week block bootstrap intervals |

## 4. Findings

&nbsp;

| # | Finding | Evidence | Limitation |
|---|---|---|---|
| 1 | Five-year total returns were negative for most of the sample | Median total return −3.6% a year (price −6.4%, income +3.6%); 7 of 10 negative | Ten listed survivors only |
| 2 | The result depended on the start date | Across 13 quarter-end starts, the median ran from −7.3% to +7.3% a year; correlation with the gilt yield at the start 0.88 | Overlapping windows; not independent results |
| 3 | Gilt-yield movements showed a material association with returns, separately from the market | Two-factor regression: −8.3% per 1 percentage point rise in the gilt yield, below zero for every REIT; R² rose from 0.27 to 0.37 | Association only |
| 4 | The sampled companies exhibit substantial common-factor exposure | First principal component explains 75% of variance | One period |
| 5 | Discounts to NAV were wide and not explained by gearing in this sample | Median discount 34%; slope on LTV not significant (r 0.09) | Ten companies |

## 5. Implications for the capstone

&nbsp;

- The gilt association needs to be modelled alongside the market, not instead of it.

- Results should be reported across start dates, not from a single window.

## 6. Limitations

&nbsp;

- Survivorship. Eight UK REITs were taken over in 2023–2025. Leaving them out may bias the results; the direction and magnitude of the bias have not been established.

- Benchmark. Beta is measured against the FTSE 100 price index, not a total-return index.

- Imputed data. Four of 129 dividends were imputed and are flagged in the workbook.

- Associations, not causes.

- Not investment advice. This is course work.

## 7. Files

&nbsp;

| File | Where | Status |
|---|---|---|
| Executive summary, memo and master workbook | Drive, M4 folder | Not hosted |
| Current notebook | [Open notebook](../../notebooks/M4_Statistics_Reconstructed_31Dec2026.ipynb) | Available |

See [How this work was produced](../../README.md#10-how-this-work-was-produced).
