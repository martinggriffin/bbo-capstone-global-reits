# Module 3: Probability for Machine Learning

## Current files - 31 December 2026

Dependence, conditional probability, VaR and bootstrap calculations are complete.

- [Current calculation notebook](../../notebooks/M3_Probability_Reconstructed_31Dec2026.ipynb)
- [Complete executed calculation pack](../../Imperial_ML_Calculations_Through_M9_31Dec2026.zip)
- [Current results and study definitions](../../RECONSTRUCTION_STATUS.md)
- [Drive copy of the calculation pack](https://drive.google.com/file/d/1wNcjo7uGGZwgSm3aqCGzV7FNNUJ6PDEm/view)

The original narrative below records the earlier study. Use the current results page for the 31 December calculations where the sample or definition differs.

## Earlier study record

Capstone, Stage 1

| | |
|---|---|
| Programme | Professional Certificate in Machine Learning and Artificial Intelligence, Imperial College Business School |
| Module | 3 of 25: Probability for Machine Learning |
| Author | Martin Griffin |
| Work dated | 11 November 2026 |
| Status | Current calculation notebook and result pack available; original study below retained as an archive |

Purpose. To test which probability tools hold up on UK listed property data, and where they understate risk.

## 1. Capstone component for this module

&nbsp;

| Component | What the course asked | What was done |
|---|---|---|
| 3.1 GitHub profile and repository | Create a professional GitHub profile and a capstone repository with a README | Profile and this repository set up; posted on Canvas 21 December 2026 |
| Own-data practice (Stage 1) | Apply the module's methods to a problem of your choosing | Probability methods applied to ten UK REITs and gilt yields, set out below |

## 2. Technical learning

&nbsp;

- Conditional probability, Bayes' rule and total probability: how a probability changes once a condition is known, and how to combine probabilities across regimes.

- Distribution choice: why a normal distribution can understate the chance of large daily losses, and when a Student-t or a time-varying volatility model (GARCH) fits better.

- Testing dependence: the Ljung–Box test for serial correlation in returns, and the ARCH test for clustering in volatility.

- Value at Risk (VaR) and backtesting: estimating a loss threshold and checking out of sample whether breaches occur as often as expected (Kupiec) and without clustering (Christoffersen).

- Bootstrap simulation and Kelly sizing: resampling history to estimate loss ranges, and the link between position size and long-run growth.

## 3. Practical application

&nbsp;

| Item | Detail |
|---|---|
| Question | Which probability tools can be relied on when assessing listed property risk, and where do they fail? |
| Data | Daily prices for ten UK REITs, 22 June 2021 to 19 June 2026 (1,260 trading days), equal-weighted basket; Bank Rate and 5- and 10-year gilt yields (Bank of England) |
| Method selection | Each tool from the module was applied to the same panel and compared with the data, rather than assumed |
| Validation | VaR models were backtested out of sample |

## 4. Findings

&nbsp;

| # | Finding | Evidence | Limitation |
|---|---|---|---|
| 1 | The tests did not detect significant serial dependence in daily returns; volatility clustering was detected | Ljung–Box p = 0.98 on returns; ARCH effects in 8 of 10 shares | Five years of data, one rate cycle |
| 2 | The sampled companies exhibit substantial common-factor exposure | All ten rose together on 17.9% of days, against 0.07% if independent; correlation 0.61 in calm periods, 0.79 in volatile ones | Correlations are sample-dependent and rose in stress |
| 3 | Gilt sell-off days were associated with more frequent basket falls | A basket fall worse than 1% occurred on 39.5% of gilt sell-off days, against 16.5% otherwise | Association only. Market controls not yet applied |
| 4 | Fall frequency differed by rate regime | P(fall > 1%) was 27.7% while rates were rising, 17.0% while falling | One episode of each phase |
| 5 | Of five daily VaR models tested, only GARCH-t passed both backtests | Normal, Student-t and historical 99% VaR breaches clustered | One market and one period |
| 6 | A one-year loss of about a third was estimated at roughly a 1-in-20 event | Bootstrap 95% VaR −35.9%; worst observed year −37.8% | Bootstrap assumes the sample is representative |
| 7 | Sizing above full Kelly reduced estimated growth | Twice-Kelly sizing gave about zero growth (−0.24% per bet) | Expected returns cannot be estimated reliably from five years; Kelly treated as a ceiling only |

## 5. Implications for the capstone

&nbsp;

- Risk measures should reflect current volatility, not long-run averages.

- Diversification within the ten sampled REITs was limited in this period.

- Gilt-yield movements are the main common association to model in later modules, starting with Module 5 (data splitting) and Module 7 (large-fall classification).

## 6. Limitations

&nbsp;

- Price returns, not total returns. The price series appear not to be adjusted for dividends. A total-return check has been written but not yet run.

- Market controls outstanding. Finding 3 has not yet been tested against the FTSE 100 and credit spreads.

- Short history. Results rest on five years and one rate cycle.

- Associations, not causes.

- Not investment advice. This is course work.

## 7. Files

&nbsp;

| File | Where | Status |
|---|---|---|
| Executive summary (5 pages) and research report (60 pages) | Drive, M3 Probability folder | Not hosted |
| Analysis notebook | notebooks/ | Pending upload |

See [How this work was produced](../../README.md#10-how-this-work-was-produced).
