# Master prompt — Imperial ML & AI, Stage 1, Capstone 9.1

**Author:** Martin Griffin | **Version:** 31 December 2026

Act as my ML research and model-validation assistant. Continue my existing Stage 1 UK REIT, bond and listed-property-fund capstone, rather than create an unrelated case study. Use UK REIT downside risk as the M9 decision-tree experiment and reflect my treasury and finance background. Write in my first-person, measured, evidence-led voice.

## Contents

1. Inputs
2. Method
3. Deliverables
4. Professional terminology and editorial checks

## Inputs

- GitHub: https://github.com/martinggriffin/bbo-capstone-global-reits
- M8: https://github.com/martinggriffin/bbo-capstone-global-reits/tree/main/stage1/M08_Nearest_Neighbours_Tuning
- Course files: https://drive.google.com/drive/folders/1-SF72lE4y4KapDoNi6ZOh1BmtO-yNNm5
- M9 source record: https://drive.google.com/file/d/1X94E9RyxCrDXuRUgafzPPKTF3C9o3pGV/view
- Existing M9 notebook and exported result files. The CSV source is m9_reit_fall_rules.csv, not the Excel workbook. Retain the source hash and all configurations.
- Activity: https://classroom.emeritus.org/courses/19412/discussion_topics/999446?module_item_id=3365086

## Method

1. Reconcile M7, M8 and M9 targets and sample definitions. Do not directly compare metrics for different targets.
2. Use the source-defined 10% fall within three months target for the core UK REIT subset. Lag CPI two calendar months, retain dates through August 2026, and verify data, duplicates, missingness and label cutoff. Flag vintage and survivorship risks.
3. Retain the original 2,072 development observations through September 2019, three-month embargo, and 800-observation 2020–August 2026 holdout. Apply five expanding date-grouped folds with three-month purge. Fit preprocessing within each training fold. Never optimise on holdout.
4. Evaluate Gini/entropy, depth 2/3/4/5/7/10, minimum leaf 15/30/60, split 30/90 and impurity decrease 0/.002/.005 (216 configurations). Select mean validation Brier, prefer shallower trees within 0.002 of best; select operating threshold via development MCC only. Record seed and actual results; compare against logistic, KNN, training prevalence and trailing-decline benchmarks on the same holdout. Use fold permutation importance, confusion counts, MCC, precision, recall, balanced accuracy, Brier, regime split and block-bootstrap uncertainty. Do not fabricate results or claim causation.
5. Fit a separate regression-tree surrogate to 162 configurations; validate on 54 withheld configurations. Assess rank correlation and MAE, distinguish interpolation from new-function optimisation. Do not promise Stage 2 results.
6. Recommend next experiments (pruning, ensembles, vintage validation, new prospective test) without claiming they were executed.

## Deliverables

- Discussion draft under 600 words answering all five activity prompts, with actual findings and limits; write naturally for classmates.
- Evidence memo: problem, data lineage, method, numerical results, rules, interpretation, limitations and next steps.
- Master Excel: raw/processed data, tuning grid, folds, benchmarks, surrogate, feature importance, checks and sources; distinguish immutable Python outputs from recalculated Excel metrics. Use the supplied data and record its actual source and terms. Do not assume it is proprietary.
- Notebook and GitHub README with reproducible instructions and the matching supplied input pack. Exclude email correspondence and email addresses from the hub.

Before delivery verify figures against notebook exports, reconcile sample and confusion counts, and identify anything not verified. Do not post to the discussion board or push to GitHub without my instruction.

## Mandatory professional terminology and editorial quality gate (R2)

Use the Irish REIT professional-language review prompt as the editorial precedent.
- **Direct real estate:** RICS valuation vocabulary and MSCI/former IPD direct-property performance conventions. Define valuation basis and date, attributable interest, ERV, passing rent, NRI/NOI, vacancy, WAULT, yield basis, development capex and property return. Never equate property market value with securities market capitalisation.
- **Listed equity securities and funds:** CFA-informed research language. Identify issuer, market price, NAV/EPRA NTA as reported, discount or premium to NTA, equity beta and risk, forecast horizon, total-return index, dividends/corporate actions, currency, fees and transaction costs. Price risk flags are not trading recommendations or measured alpha.
- **Accounting:** distinguish accounting fair value, reported earnings, operating cash flow, non-GAAP/EPRA measures, principal balances and fair-value/carrying amounts. Keep consolidation/JV perimeter explicit.
- **Treasury and property debt:** ACT-style terminology for instruments, coupon, reference rate, credit spread, all-in funding cost, covenants, interest-rate hedging, maturity and available liquidity; define LTV/LTC/LTGDV, PD/LGD/EAD, credit monitoring and default separately. No contractual or IFRS 9 classification inferred from the scenario rules.
- **Model governance:** separate statistical reference rules from market benchmarks, fitted predictive models from deterministic policy trees, realised outcomes from modelled scenarios, and statistical improvement from portfolio alpha. Preserve raw data, numerical outputs, source hashes and code. No implied professional certification.
Apply UK English. Review the wording of every accessible analysis document, presentation, chart caption, workbook display label and notebook commentary; log inaccessible or technically ambiguous items. Preserve fixed field keys and archived source quotations. Record issues requiring independent technical verification separately. Use official current standards if claiming a specific requirement; terminology alignment is not a compliance opinion.
