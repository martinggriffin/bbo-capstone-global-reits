# BBO Capstone: Global REITs, Government Bonds and Listed Real Estate Funds

Capstone project for the Professional Certificate in Machine Learning and Artificial Intelligence, Imperial College Business School (2026–2027).

## Overview

The capstone runs in two stages.

- **Stage 1 (Modules 3 to 9)** applies each module's methods to one question from my own field: how listed real estate (UK, US and European REITs and global listed property funds) responds to government bond yields, and whether a model can flag a large sector fall early enough to act on.
- **Stage 2 (Modules 12 to 25)** is the black-box optimisation (BBO) challenge: finding the maximum of unknown functions with a limited number of queries, refining the strategy each module and documenting it here.

## Goals

1. Use each course method on real data, and record where it helps and where it does not.
2. Keep the testing honest: time-ordered splits, walk-forward validation, a final holdout scored once, and a simple benchmark for every model.
3. Build a reproducible record: notebooks, scripts and a written summary for each stage.
4. In Stage 2, develop and explain a query strategy for the BBO functions, starting with Bayesian optimisation and adjusting it as results come in.

## Stage 1 progress

| Module | Method | Applied to |
|---|---|---|
| 3 | Probability, Monte Carlo | Return distributions and drawdown odds for UK REITs |
| 4 | Statistics, outliers, bootstrapping | Rate sensitivity and its uncertainty |
| 5 | Data splitting, bias–variance | Random against time-ordered splits; why random splits flatter results |
| 6 | Predictive performance measures | ROC, AUC, lift and costs for a sector-fall flag |
| 7 | Oversampling, k-fold cross-validation | Rare 10% and 20% falls within 60 trading days |
| 8 | Nearest neighbour methods | Similar past rate regimes as comparables (in progress) |
| 9 | Decision trees | (to follow) |

Headline so far: since July 2022, UK REIT prices have moved closely with the 10-year gilt yield. That link is not significant in earlier periods since 1993. Return forecasts barely beat a zero forecast; risk and regime flags do better.

## Stage 2: BBO challenge

To follow from Module 12: approach, query log, results by function and lessons learned.

## Repository layout

```
notebooks/      stage 1 module work and stage 2 query log
src/            data build scripts and shared functions
docs/           data sheet, model card, non-technical write-up
data/           README describing and linking the data (no licensed price files)
results/        charts and query history
```

## Final submission contents (Module 25)

| Required item | Where it is | Status |
|---|---|---|
| Code presentation: commented and easy to run | `notebooks/`, `src/` | Stage 1 in progress |
| Data sheet (course template) | `docs/datasheet.md` | To complete |
| Model card (course template) | `docs/model_card.md` | To complete |
| Non-technical write-up of process and results | `docs/non_technical_summary.md` | To complete |
| Large data sets described and linked, not hosted | `data/README.md` | In place |

## Technologies

Python 3, pandas, NumPy, scikit-learn, statsmodels, imbalanced-learn, Matplotlib, Jupyter and Google Colab.

## How this work was produced

The analysis, decisions and conclusions are my own. AI tools helped with drafting code and text, and every result was checked by rerunning the notebooks.

## Author

Martin Griffin · [LinkedIn](https://www.linkedin.com/in/martin-griffin-811b0728)
