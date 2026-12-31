# Model Card: Current Studies Through Module 9

Martin Griffin | Updated 31 December 2026

## Intended Use

Academic study of UK REIT downside, rate sensitivity and model validation. This card describes the current calculation release, rather than presenting an earlier long-history experiment as the current model. The studies have different samples and targets; their scores are not directly comparable.

| Study | Target and method | Validation and current result |
|---|---|---|
| M5 wine | Wine classes; scaled logistic regression, 30 seeds per split | Mean accuracy 98.2407% for 60:20:20 and 98.3951% for 70:15:15; teaching exercise |
| M5 UK | 21-session sector direction; forest and logistic models | Forest random accuracy 78.81%, chronological 58.47%, walk-forward 51.84%; majority reference 51.73% |
| M6 monthly | Next monthly sector return; historical-mean and last-month forecasts | 35 complete months; OOS R-squared versus zero -0.0481 and -1.4156 |
| M6 regime | 60-session forward gilt sensitivity, -5 cutoff | Purged split, 380 test rows; balanced accuracy 0.5000 logistic and 0.5019 forest |
| M7 validation | 60-session downside; training-only CV and in-fold oversampling | 60-session purge; selected model test MCC -0.0861, majority 0.0000, 380 rows |
| M8 KNN | Recorded rate-sensitivity study and later observations | Test MCC 0.315; follow-up balanced accuracy 0.500; 30 exploratory sensitivity combinations |
| M9 tree | UK issuer-month fall10_next3m; entropy tree, depth 2, leaf 60, split 30, impurity decrease 0.005, seed 42 | 2,072 development, 30 embargo, 800 historical holdout; probability flag 0.15; MCC 0.167925, Brier 0.215315 |

## M9 Inputs and Comparators

Features: 3/12-month momentum, six-month volatility, drawdown from the 12-month high, ten-year gilt yield, its 12-month change, Bank Rate and CPI lagged two months. Training ends September 2019; October-December 2019 is the embargo; holdout starts January 2020. The saved 800 predictions reproduce TN 369, FP 222, FN 91 and TP 118.

The retained trailing-decline Brier comparator is 0.199650, below the tree. The direct-property tree has MAE 2.653571 percentage points versus 2.562500 for the training-mean reference. Some teaching comparisons are retained source results; their status is identified in the M9 report and evidence map, not represented as freshly retuned experiments.

## Model Selection and Limitations

Use notebook code and output tables for exact splits and selection. The current M7 run selects on training folds; oversampling occurs within each training fold. This does not prove the original separate M7 experiment's unknown holdout-use history. No missing historical result is promoted to verified status.

The M9 tree is a refit of a known historical specification, not a new untouched performance test. Its issuer-month rows share dates and overlapping horizons. M8 sensitivities reuse historical observations and must not be used to claim an independently selected winner. Samples contain survivor and price-adjustment limitations described in the datasheet. Negative benchmark comparisons are reported without alteration.

## Reproduction and Ownership

[Run guide](../RUN_GUIDE.md) | [Current results](../RECONSTRUCTION_STATUS.md) | [Datasheet](datasheet.md). Current execution records identify actual runs; the source pipeline tests verify implementation only. Martin Griffin directs and interprets the research. No official examiner endorsement or course-submission verification is implied.
