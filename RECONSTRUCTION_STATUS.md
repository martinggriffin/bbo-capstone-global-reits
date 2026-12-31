# Reconstruction Status - 31 December 2026

## Contents

1. Current scope and result
2. Supporting calculations and changes
3. Research extensions
4. Notebooks
5. Execution and use

## Current scope and result

The course is currently at **Module 9**. This review covers work through Modules 1-9 only. Future modules, Stage 2 and final-certificate completion are not current outstanding tasks.

Seven calculation notebooks have been executed successfully: reconstructions for Modules 3-7, a Module 8 rerun and bond-file reconciliation. Public copies contain code only. Executed copies, inputs, numerical CSV tables and the assurance report are retained in the private Drive pack. The earlier module narratives are historical records; the current results and qualifications below take precedence where they differ.

The reconstructions use the recovered ten-company price snapshot, 22 June 2021 to 18 June 2026 (1,260 prices; 1,259 returns), unless a table states otherwise. Module 8 also uses its recorded extension and ETF inputs. Fresh calculations do not establish the original model-selection history or manufacture missing data provenance.

## Supporting calculations and changes

| Module | Executed work | Result and interpretation |
|---|---|---|
| 3 | Dependence, conditional probability, market control, five VaR models and block bootstrap | Ljung-Box p=0.9827 at lag 10; ARCH p<0.05 in 8/10 shares; all ten rise on 17.8713% of days versus independence product 0.0719%. These agree with the earlier rounded descriptions. |
| 3 | Explicit definition: ten-year yield rises versus does not rise | P(basket fall worse than 1%) is 28.86% versus 13.11%. This new definition does not reproduce the earlier 39.5%/16.5% figures. Do not interchange them. |
| 3 | Initial 500 observations estimate VaR parameters; next 759 test them | Normal and GARCH-t both have conditional-coverage p>0.05. The earlier statement that only GARCH-t passed is not supported by this reconstructed specification. Passing a test is not proof of model correctness. |
| 3 | 10,000 circular-block annual paths, 21-session blocks | Fifth-percentile return -36.04%; close to the earlier -35.9%, but based on a newly specified resampling procedure. |
| 4 | Market-controlled gilt regression and block intervals | Basket coefficient -7.649 percentage points per one-point yield rise; HAC 95% interval [-9.080,-6.219]; R-squared 0.4138; PC1 explains 74.2847%. Price-return basis. |
| 5 | Wine: 30 seeds per split, declared scaled logistic model | Mean accuracy 98.2407% (60:20:20) and 98.3951% (70:15:15). These supersede unsupported old values only for this explicitly defined reconstruction. |
| 5 | UK sector 21-session target, random and purged time splits | Forest accuracy: random 78.81%; chronological 58.47%; mean walk-forward 51.84% against 51.73% training-majority baseline. Logistic walk-forward mean 56.02%; significance has not been established. |
| 6 | Expanding monthly forecasts on 35 complete months, July 2023-May 2026 | OOS R-squared versus zero: historical mean -0.0481; last-month return -1.4156. Both underperform zero on this defined window. |
| 6 | Explicit 60-session forward gilt sensitivity target, -5 cutoff, purged split | 380 test rows. Logistic balanced accuracy 0.5000; forest 0.5019. This is not a replication of the original longer-history regime experiment. |
| 7 | Training-only CV, in-fold oversampling, 60-session purge, fixed test cutoff | Selected model test MCC -0.0861; majority baseline 0.0000 on 380 rows. No predictive improvement is established. The original experiment's holdout history remains unknown. |
| 8 | Original recorded calculation cells rerun from embedded inputs | KNN test MCC reproduces 0.315 at displayed precision. Follow-up balanced accuracy remains 0.500. |
| 8 | Complete three-bound, five-vote, two-period sensitivity output | All 30 combinations calculated, including previously unprinted -3 and -7 bounds. These are exploratory sensitivities, not independent tests for choosing a winner. |
| Bonds | Explicit Excel/CSV column mapping and 13-column reconciliation | All 443 dates and 12 yield columns agree internally. The original central-bank build and raw series remain unverified. |
| Bonds | Compare UK yields against separately saved daily snapshot | 59 complete months per series; largest absolute differences 0.1565 percentage points (10-year) and 0.0958 (5-year). A differing stored value is not evidence of which source is correct. Resolve series/observation-date differences before relying on them as identical. |

## Research extensions beyond the current file update

- Company dividend records, the historical delisted-company panel and UK credit-spread inputs are absent. Therefore the original company total-return, survivorship and credit-spread adjustments cannot be completed from this snapshot. The ETF reinvestment comparison is separate evidence, not a replacement for those records.
- Irish property publication-lag and US property split comparisons still require their own input files. The reconstructed UK experiment does not substantiate them.
- The original longer-history Module 6 and second Module 7 notebook definitions/holdout-use history have not been recovered. New experiments have explicit definitions and training-only selection; they do not retrospectively establish that history.
- The compiled global bond file still needs authentication against original source series. A new calculation cannot establish where the original observations came from.
- Course submissions, grades and Module 9 completion are separate from repository updates and have not been verified in Emeritus.

## Notebooks

- [Bond_Internal_Reconciliation_31Dec2026.ipynb](notebooks/Bond_Internal_Reconciliation_31Dec2026.ipynb)
- [M3_Probability_Reconstructed_31Dec2026.ipynb](notebooks/M3_Probability_Reconstructed_31Dec2026.ipynb)
- [M4_Statistics_Reconstructed_31Dec2026.ipynb](notebooks/M4_Statistics_Reconstructed_31Dec2026.ipynb)
- [M5_Splitting_Reconstructed_31Dec2026.ipynb](notebooks/M5_Splitting_Reconstructed_31Dec2026.ipynb)
- [M6_Performance_Reconstructed_31Dec2026.ipynb](notebooks/M6_Performance_Reconstructed_31Dec2026.ipynb)
- [M7_Validation_Reconstructed_31Dec2026.ipynb](notebooks/M7_Validation_Reconstructed_31Dec2026.ipynb)
- [M8_Reconstructed_Support_31Dec2026.ipynb](notebooks/M8_Reconstructed_Support_31Dec2026.ipynb)

## Execution and use

The private pack contains inputs/, supporting_results/, M8_400m_results/ and executed notebooks. Unzip, open a notebook from the pack root, and run cells in order with numpy, pandas, scipy, statsmodels, scikit-learn, matplotlib and openpyxl installed. Public notebooks use the same paths; supply the authorised private inputs. Source outputs were cleared before fresh execution. The execution engine ran code cells sequentially in a fresh Python namespace because local Jupyter kernel sockets were unavailable.

These are calculations for academic research. This status is not an Imperial assessment or certificate-completion statement.

## Module 9 current release

[R6 report and complete pack](docs/M09_Decision_Trees.md) are included in this update. The current hub scope is through Module 9.
