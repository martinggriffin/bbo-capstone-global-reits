# Module 9: Decision Trees

Martin Griffin | Imperial Machine Learning | 31 December 2026

## Contents

1. Current files
2. Teaching coverage
3. Results
4. Supporting work

## 1. Current files

- [R6 teaching report: PDF](../M9_Consolidated_Rewrite_R6_31Dec2026.pdf)
- [R6 complete pack: report, Word document, code, data, charts and reconciliation](../M9_Consolidated_Rewrite_R6_Complete_Pack_31Dec2026.zip)
- [Prepared capstone discussion](M09_Capstone_Post.md)
- [Master task specification](M09_Master_Prompt.md)
- [Current Drive folder](https://drive.google.com/drive/folders/1QhP0y2t2oaVoVEXuD2NglLV0i0QUP6ug)

## 2. Teaching coverage

The R6 report covers confusion matrices, splits, entropy, Gini impurity, stopping conditions, recursive construction, Python implementation, pruning, credit and churn, followed by five extensions. The source pack distinguishes newly executed calculations from retained teaching comparisons in EVIDENCE_MAP.md.

## 3. Results

The recreated UK REIT tree uses 2,072 development observations, a 30-row embargo and 800 holdout observations. Confusion counts are TN 369, FP 222, FN 91 and TP 118. MCC is 0.167925 and Brier loss is 0.215315. The trailing-decline reference has lower Brier loss, 0.199650. The property regression tree has MAE 2.653571 percentage points versus 2.562500 for its training-mean reference.

## 4. Supporting work

The pack contains build_r6.py, source files, 15 charts, reproduced holdout predictions, split candidates and reconciliation.json. The report distinguishes recalculated outputs from retained R5 outputs. The discussion text is a prepared file; this page does not assert it has been submitted to the course.
