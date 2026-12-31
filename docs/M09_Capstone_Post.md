# Capstone 9.1 – An interpretable downside-risk model for listed real estate securities

My Stage 1 capstone considers listed real estate investment trusts (REITs), government bonds and listed property funds. In Module 8, the improvements achieved through tuning a K-nearest neighbours (KNN) model did not consistently carry through to later market periods. I wanted to establish whether an interpretable decision tree could provide a useful challenger for equity downside-risk screening.

**Feature importance and investment rationale**

I tested ten UK REIT securities using 2,902 issuer-month observations. The supplied target flags a share-price decline of at least 10% during the subsequent three months; this is not a property valuation decline or a dividend-reinvested total shareholder return. The predictors were trailing price momentum, volatility, drawdown, ten-year gilt yield and yield change, Bank Rate and lagged CPI inflation. Permutation importance across validation folds suggested that drawdown and gilt yields contributed most on average, although their significance varied by period. The fitted tree split on Bank Rate and lagged inflation. From my treasury background, I find these transparent rules helpful in reviewing interest-rate exposure, but the associations are not causal. I would retain the tree as a challenger to logistic regression, KNN and simple statistical reference rules.

**Tree depth and hyperparameter selection**

I assessed 216 combinations of Gini impurity or entropy, maximum depth (2–10), minimum samples per split and leaf, and minimum impurity decrease. Five expanding chronological validation folds used a three-month gap to reduce overlapping forward-label leakage. I selected the model on mean validation Brier score, favouring the simpler specification where performance was comparable. The selected entropy tree had depth two, four terminal nodes, a minimum leaf size of 60, a minimum split size of 30 and a minimum impurity decrease of 0.005.

**Evaluation and generalisation**

The separate January 2020–August 2026 holdout comprised 800 issuer-month observations. The tree's Matthews correlation coefficient (MCC) was 0.168 versus 0.078 for a trailing-price-decline rule. It identified 118 of 209 downside events but flagged 222 non-events. Its Brier score was 0.215, worse than the reference rule's 0.200; MCC fell from 0.423 before July 2022 to 0.073 thereafter. I would monitor precision, recall, balanced accuracy, MCC and probability calibration. The results do not establish reliable generalisation or excess investment return.

**Iteration and limitations**

The low computation cost made grid search practical. A separate regression-tree surrogate estimated validation Brier scores from tested configurations; on 54 withheld configurations its rank correlation was 0.944. This suggests a way to prioritise experiments, not proven performance on a new black-box objective.

The model is exposed to changing monetary and credit conditions, correlated issuers, overlapping labels, possible survivorship bias and unverified historical data vintages. I would test pruning and ensembles with fresh out-of-time evidence, retain model baselines, and separately compare any future investment strategy against appropriate total-return indices after transaction costs.

My principal learning is that statistical classification, probability estimation and investment performance are distinct tests. A risk signal is an input to portfolio judgement, not a buy or sell instruction.
