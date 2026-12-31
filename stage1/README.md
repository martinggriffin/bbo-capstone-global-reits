# Capstone Stage 1: Own-Data Practice

| | |
|---|---|
| Course | Professional Certificate in Machine Learning and Artificial Intelligence, Imperial College Business School |
| Author | Martin Griffin |
| Updated | 31 December 2026 |
| Status | Modules 3 to 8 documented; evidence status shown below; later Stage 1 modules to follow |

Question. Can a model give usable warning of a large fall in UK listed property, and how strongly are sector returns associated with government bond yields?

Findings so far. Since July 2022, UK REIT returns show a material association with movements in the 10-year gilt yield. None of the tested models outperformed a zero-return benchmark for monthly returns. For 60-day warning targets, no model has shown an established improvement over persistence.

## 1. Module pages

&nbsp;

| Module | Method | Page | Status |
|---|---|---|---|
| 3 | Probability, Monte Carlo, VaR backtests | [M03_Probability](M03_Probability/) | Findings documented; notebook to follow |
| 4 | Estimation, regression, bootstrapping | [M04_Statistics](M04_Statistics/) | Findings documented; notebooks to follow |
| 5 | Data splitting, bias–variance | [M05_Data_Splitting](M05_Data_Splitting/) | Two notebooks present; further supporting outputs incomplete |
| 6 | Predictive performance measures | [M06_Performance_Evaluation](M06_Performance_Evaluation/) | Notebook and methodological verification outstanding |
| 7 | Oversampling, cross-validation, tuning | [M07_Oversampling_Cross_Validation](M07_Oversampling_Cross_Validation/) | First experiment documented; second experiment verification outstanding |
| 8 | Nearest neighbours, hyperparameter tuning | [M08_Nearest_Neighbours_Tuning](M08_Nearest_Neighbours_Tuning/) | Recovered aggregate evidence hosted; empirical rerun outstanding |

See the [verification and evidence register](../docs/verification_2026_12_31.md) for completed checks and unresolved source dependencies.

## 2. Targets used across the modules

&nbsp;

| Target | Modules | Definition | Benchmark |
|---|---|---|---|
| Monthly return | 6 | Next month's return on the UK REIT sector | Zero-return forecast |
| 60-day rate regime | 6 | Whether the sector will be rate-sensitive over the next 60 trading days (definition as set in the Module 6 notebook) | Persistence: today's regime continues |
| 20-day rate sensitivity | 8 | Whether the sector's market-adjusted sensitivity to the 10-year gilt over the next 20 trading days is −5% or less per percentage point | Persistence: today's 20-day sensitivity continues |
| Shares or cash | 8 | Whether the shares return less than cash over the next month | Buy and hold |
| 60-day large fall | 7, 8 | Whether the equal-weighted basket falls 10% or more within the next 60 trading days | Persistence: flag if the basket has already fallen 10% in the last 60 trading days |

## 3. Caveats that apply to every module

&nbsp;

- Licensed price data are described but not stored in this repository.

- Return basis differs by module. Modules 3, 5 and 6 use price returns. Module 4 adds dividends to compute total returns for 2021–2026. The Module 7 phase-two test and the Module 8 British Land and US REIT tests use total-return series.

- The REIT panel holds companies that are still listed. Survivorship may bias results; its direction and magnitude have not been established.

- Early history is thin. The UK REIT regime began in January 2007. Earlier years use the same companies as listed property companies, and fewer of them have data, so results that use pre-2007 data rest on a smaller panel.

- Findings are associations, not causes, and rest largely on one rate cycle.

- This is course work, not investment advice.

## 4. Further reading

&nbsp;

| Topic | Link |
|---|---|
| UK interest rates and gilt yields | [Bank of England Database](https://www.bankofengland.co.uk/boeapps/database/) |
| Testing models on time-ordered data | [scikit-learn: time series split](https://scikit-learn.org/stable/modules/cross_validation.html#time-series-split) |
| Imbalanced data and oversampling | [imbalanced-learn](https://imbalanced-learn.org/) |
| Data sheets | [Gebru et al., Datasheets for Datasets](https://arxiv.org/abs/1803.09010) |
| Model cards | [Mitchell et al., Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993) |
