# Imperial Machine Learning: Capstone Hub

**Martin Griffin | Current release through Module 9 | 31 December 2026**

## Research Question

Can machine learning improve the identification of relative value and financial resilience across UK listed REITs in a higher-rate environment, compared with conventional investment and credit models, UK government bonds and sterling corporate bonds?

The current module studies test parts of this question: rate dependence, downside labels, data splitting, predictive performance, validation and decision trees. They do not yet constitute the complete UK10 relative-value and funding model described in the research plan. Global and US observations are comparators, not a separate active research scope.

## Contents

1. Current downloads
2. Module studies
3. Findings and limitations
4. Reproduction
5. Documentation
6. Authorship

## 1. Current Downloads

| File | Purpose |
|---|---|
| [Current update report](Imperial_ML_Update_Review_Report_31Dec2026.pdf) | What changed, what was removed and the actual checks |
| [Current compliance and file register](Imperial_ML_Capstone_Compliance_31Dec2026.xlsx) | Cover, contents, evidence, checks and outstanding items |
| [Current calculation pack](Imperial_ML_Calculations_Through_M9_31Dec2026.zip) | Seven notebooks, exact inputs, current outputs, run script and tested environment |
| [Module 9 teaching report](M9_Consolidated_Rewrite_R6_31Dec2026.pdf) | Decision trees and applied examples |
| [Module 9 calculation and teaching pack](M9_Consolidated_Rewrite_R6_Complete_Pack_31Dec2026.zip) | Report, source data, build code and reproduced results |
| [Hub Update Prompt](docs/Hub_Update_Prompt.md) | Reusable update and verification procedure |

## 2. Module Studies

[Open the module index](stage1/README.md). The current calculation notebooks are indexed in [notebooks/README.md](notebooks/README.md). Original course submissions are retained as source evidence on Drive; they are not interchangeable with the current recreated research studies.

## 3. Findings and Limitations

[Current results](RECONSTRUCTION_STATUS.md) record exact samples, methods and result tables. M3-M7 use a ten-company daily price snapshot from 22 June 2021 to 18 June 2026. M8 uses the recorded extension and ETF inputs; M9 uses its separate issuer-month panel. Price-return studies, total-return comparisons and different target horizons must not be combined as one experiment.

The recreated M7 selected model has test MCC -0.0861 against 0 for its majority baseline. M8's test MCC of 0.315 does not persist in the follow-up (balanced accuracy 0.500). The M9 tree has Brier loss 0.215315; the retained trailing-decline comparator is lower at 0.199650. These results do not establish a stable predictive advantage.

Original bond-series provenance, historical universe membership/dividend adjustments and some earlier experiment histories remain unresolved. Current documentation identifies these limitations instead of implying that recreated outputs resolve them.

## 4. Reproduction

Follow [RUN_GUIDE.md](RUN_GUIDE.md). It specifies the tested Python version, exact dependencies, extraction location, run commands and expected outputs. A code-only repository notebook must be run with the matching input pack; the pack contains those inputs. The source pipeline tests exercise implementation behaviour separately from empirical performance.

## 5. Documentation

- [Current datasheet](docs/datasheet.md)
- [Current model card](docs/model_card.md)
- [Current nontechnical summary](docs/non_technical_summary.md)
- [Release-check record](docs/verification_2026_12_31.md)
- [Capstone Drive folder](https://drive.google.com/drive/folders/1g8sv8XWYZ3_8-v3QfvxB2wkOTehvk_di)

Only current deliverables are linked here. Superseded file copies are removed from the active release; distinct input evidence and original coursework are identified by their role. Repository commit history is retained for traceability.

## 6. Authorship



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

### Author contact

&nbsp;

Martin Griffin · [LinkedIn](https://www.linkedin.com/in/martin-griffin-811b0728)
