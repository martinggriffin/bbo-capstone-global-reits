# BBO Capstone: Global REITs, Government Bonds and Listed Real Estate Funds

This repository documents my ongoing learning and practical application of the methods covered in the Imperial Professional Certificate in Machine Learning and Artificial Intelligence. It builds on my previous Data Analytics capstone. Each module records the technical concepts, their application to my own data, findings to date and limitations. The repository will be updated progressively as the course advances.

| | |
|---|---|
| Course | Professional Certificate in Machine Learning and Artificial Intelligence, Imperial College Business School (2026–2027) |
| Current stage | Stage 1, Module 8 |
| Updated | 31 December 2026 |

## 1. Purpose

&nbsp;

The capstone runs in two stages.

- **Stage 1: own-data practice (from Module 3).** Each module's methods are applied to one question: how listed real estate responds to government bond yields, and whether a model can flag a large sector fall early enough to act on. The course places Stage 1 in Modules 3 to 9, with Stage 1 activities continuing to Module 11.

- **Stage 2: black-box optimisation (Modules 12 to 25).** A shared challenge set by the course: finding the maximum of unknown functions with a limited number of queries, refining the strategy each module and documenting it here.

## 2. Background: Data Analytics capstone

&nbsp;

Stage 1 builds on my Imperial Data Analytics capstone, [UK Listed Property After the Rate Reset](https://github.com/martinggriffin/UK-REIT-Data-Analytics-Portfolio) (September 2026, updated December 2026). That work reported a structural-break estimate of 20 July 2022 in the original submission and 19 July 2022 in the December update; the estimates require reconciliation to the analysis outputs and do not establish causality. It is referenced here as background and is not changed by this repository.

## 3. Stage 1 module status

&nbsp;

| Module | Method | Page | Status |
|---|---|---|---|
| 3 | Probability, Monte Carlo, VaR backtests | [M03_Probability](stage1/M03_Probability/) | Findings documented; notebook to follow |
| 4 | Estimation, regression, bootstrapping | [M04_Statistics](stage1/M04_Statistics/) | Findings documented; notebook to follow |
| 5 | Data splitting, bias–variance | [M05_Data_Splitting](stage1/M05_Data_Splitting/) | Findings documented; supporting outputs incomplete |
| 6 | Predictive performance measures | [M06_Performance_Evaluation](stage1/M06_Performance_Evaluation/) | Findings documented; notebook and verification outstanding |
| 7 | Oversampling, cross-validation, tuning | [M07_Oversampling_Cross_Validation](stage1/M07_Oversampling_Cross_Validation/) | First experiment documented; second experiment notebook outstanding |
| 8 | Nearest neighbours, hyperparameter tuning | [M08_Nearest_Neighbours_Tuning](stage1/M08_Nearest_Neighbours_Tuning/) | Findings documented; recovered aggregate evidence hosted; empirical rerun outstanding |
| 9–11 | To follow | | |

Findings to date: gilt-yield movements show a material association with UK REIT returns since July 2022. None of the tested models outperformed a zero-return benchmark for monthly returns. For 60-day warning targets, no model has shown an established improvement over persistence. In Module 8, a tuned model did not beat simply holding British Land (2013–2026) or US REITs (2000–2026).

## 4. Stage 1 summary on the course template

&nbsp;

### 4.1 Non-technical explanation

&nbsp;

UK property company shares fell sharply when interest rates rose in 2022. This project asks whether that kind of fall can be seen coming. It uses thirty years of share prices for UK property companies, together with government bond yields and the FTSE 100, and trains models to flag days when the sector is likely to fall 10% or more in the following three months. Each model is tested on later years it has not seen, against a simple rule: expect a fall if one is already under way. So far no model has done reliably better than that rule. Rate conditions after 2022 differed from anything in the earlier data.

### 4.2 Data

&nbsp;

Daily closing prices for UK listed property companies (Yahoo Finance and EODHD, licensed and not hosted here), the FTSE 100 index, and Bank Rate and gilt yields from the Bank of England. The Module 7 panel covers 22 September 1995 to 27 August 2026. Full details, including survivorship and the thin early history, are in the [data sheet](docs/datasheet.md). A compiled bond-yield series is in [data/](data/). The Bank of England is the recorded source for the UK rate series; the exact global compilation and reconciliation to original central-bank series remain unverified.

### 4.3 Model

&nbsp;

Logistic regression on thirteen standardised features, trained with oversampling inside each training fold. It was chosen over random forests on walk-forward MCC alone. Logistic regression was preferred because the data are noisy and the relationship changes over time, so a simple, stable model is the better starting point. Random forests, gradient boosting and nearest neighbours were tested as comparators. See the [model card](docs/model_card.md).

### 4.4 Hyperparameter optimisation

&nbsp;

Module 7: a grid of 36 settings (forest depth and leaf size, logistic regression strength, oversampling ratio) compared by walk-forward cross-validation with a 60-day purge gap, choosing on MCC. Scored the leaky way instead, the same grid ranked the settings in nearly opposite order (rank correlation −0.61). Module 8: grid search over k and distance for nearest neighbours, and over the main settings of three other models, using date-ordered folds with a 30-session gap and Brier score; then 37 settings of logistic regression and gradient boosting for a monthly choice between holding shares and holding cash. The Module 7 model selected solely using walk-forward validation was scored once on the holdout; the model selected using the leaky procedure was also scored on the same holdout for comparison. The second experiment’s holdout reuse remains to be checked. Stage 2 is not started.

### 4.5 Results

&nbsp;

| Test | Chosen model | Persistence benchmark |
|---|---|---|
| Module 7 walk-forward MCC, 1995–2020 | 0.199 | 0.204 |
| Module 7 holdout MCC, 2020–2026 | 0.000 (no flags raised) | 0.084 (95% interval −0.111 to 0.313) |
| Module 8 test MCC, 2024–2026 (KNN, gilt-sensitivity target) | 0.315 | 0.118 |
| Module 8 follow-up, June–October 2026 | 50% balanced accuracy (one class predicted) | 47% balanced accuracy |

| Holding shares or cash, after costs | Tuned model | Buy and hold |
|---|---|---|
| Module 8, British Land, 2013–2026 | 1.7% a year | 2.2% a year |
| Module 8, US REIT index, 2000–2026 | 9.5% a year | 9.8% a year |

What can be learned: validation that respects the order of dates gives much lower scores than shuffled validation, and the more flexible the model, the bigger the gap. Oversampling moves the balance between catching falls and false alarms but adds no skill. The rate relationship after 2022 lies outside the training history, which limits any model trained on earlier years.

![Module 7 validation splits](results/m7_splits.png)

## 5. How to reproduce

&nbsp;

```
pip install -r requirements.txt
pytest -q                                              # checks on labels, purge gaps and oversampling
python src/make_synthetic_data.py --out data/synthetic # stand-in files, no licence needed
python src/run_pipeline.py --data-dir data/synthetic --out outputs/synthetic --with-knn
python src/hold_or_cash.py --data-dir data/synthetic --column CO1 --start 2010-01-01 --test-start 2020-01
```

Synthetic inputs are for implementation checks only; their results are not empirical evidence. To reproduce the reported figures, place your own copies of the three input files in data/private/ (names and columns in [data/README.md](data/README.md)) and run `python src/run_pipeline.py --data-dir data/private --out outputs`. Available notebooks are in [notebooks/](notebooks/); the module table identifies missing supporting evidence.

Verification on 31 December 2026: all nine existing tests passed. The saved-output review, bond-file consistency checks and remaining research dependencies are recorded in the [verification and evidence register](docs/verification_2026_12_31.md). Passing implementation tests does not independently reproduce the historical market results.

## 6. Stage 2: black-box optimisation

&nbsp;

Not started. The following scaffold will be completed from Module 12 using the course instructions; no queries or observations are reported yet.

| Field | Record |
|---|---|
| Objective and constraints | To be confirmed from course instructions |
| Permitted query budget | To be confirmed |
| Query log and acquisition method | Not started |
| Observed response and best-so-far | Not available |
| Reflection and next query | Not started |

## 7. Repository layout

&nbsp;

```
stage1/         one page per module: concepts, application, findings, limitations
notebooks/      Stage 1 module notebooks (read data from a local folder; no data inside)
src/            labels and features, validation, models, pipeline, synthetic data
tests/          checks on the label definitions and leakage controls
docs/           data sheet and model card (course templates), non-technical summary
data/           compiled bond-yield file and a description of licensed inputs
results/        charts; Stage 2 query history to follow
```

## 8. Module 25 submission requirements

&nbsp;

| Required item | Where it is | Status |
|---|---|---|
| Code presentation: commented and easy to run | notebooks/, src/, tests/ | Stage 1 in place; Stage 2 to follow |
| Data sheet (course template) | docs/datasheet.md | Template populated; source and evidence checks remain open |
| Model card (course template) | docs/model_card.md | Template populated; source and evidence checks remain open |
| Non-technical write-up of process and results | docs/non_technical_summary.md | Working draft |
| Large data sets described and linked, not hosted | data/README.md | In place |

## 9. Technologies

&nbsp;

Python 3, pandas, NumPy, scikit-learn, statsmodels, SciPy, Matplotlib, pytest, Jupyter and Google Colab.

## 10. How this work was produced

&nbsp;

This capstone project builds on my existing research, my MSc in Real Estate Finance and Investment at the University of Reading and my professional background in finance and real estate.

The research ideas, objectives, hypotheses and commercial rationale are my own. The project extends my previous academic and professional work through the application of machine learning.

I use ChatGPT and Claude to assist with:

- Data collection, organisation and analysis.
- Academic literature and industry research.
- Python coding, execution and debugging.
- Financial calculations and statistical analysis.
- Machine learning model development and testing.
- Cross-checking calculations, methodologies and results.
- Preparing and reviewing reports, spreadsheets and supporting documentation.

AI supports the execution of my research. I retain responsibility for its direction, methodological decisions, interpretation of results and final conclusions.

I am responsible for reviewing and validating AI-assisted outputs and for the integrity of the final research. AI-assisted findings are subject to verification against source data, reproducible calculations and appropriate benchmarks.

Martin Griffin

## 11. Author

&nbsp;

Martin Griffin · [LinkedIn](https://www.linkedin.com/in/martin-griffin-811b0728)
