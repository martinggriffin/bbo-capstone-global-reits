# Capstone Component 7.1: Application of Oversampling and Cross-Validation to UK REITs

Posted on Canvas, 21 December 2026. Every figure checked against M7_Capstone_Oversampling_CV.ipynb.

&nbsp;

My capstone project investigates the application of machine learning to predicting significant price declines in listed UK real estate investment trusts (REITs), incorporating interest rates, gilt yields and equity market data.

## 1. Class imbalance and hyperparameter tuning

&nbsp;

My analysis covers 7,674 trading days between 1995 and 2026. A decline of 10% within the following 60 trading days occurs in 23.3% of observations, while a decline of 20% occurs in only 6.1%. This creates class imbalance, particularly when predicting more severe market declines. Without oversampling, tuning on accuracy would favour a model that never predicts a decline, which still scores 80% accuracy on my data. Oversampling helps prevent hyperparameter tuning from favouring models that simply predict the majority class.

## 2. Improving the identification of important outcomes

&nbsp;

From a portfolio risk management perspective, identifying significant market declines is particularly important. My logistic regression experiments showed that oversampling increased sensitivity from 27.3% to 40.2%, although precision declined from 39.5% to 32.4%. This illustrates the trade-off between identifying more adverse events and generating additional false alarms.

## 3. Applying oversampling within cross-validation

&nbsp;

Oversampling should be applied exclusively to the training portion of each fold, after splitting the data. Validation and test datasets must retain their original class distributions.

As financial data is time-dependent, I used walk-forward cross-validation rather than randomly shuffled k-fold validation, incorporating a 60-trading-day purge gap to prevent overlapping forward-looking labels.

## 4. Risks of incorrect oversampling

&nbsp;

Applying oversampling before splitting introduces data leakage, allowing duplicated observations to appear in both training and validation datasets. In my data, 97% of the decline days in the first validation fold also appeared in its training data.

My experiments showed that a deep random forest achieved a misleading Matthews correlation coefficient (MCC) of 0.988 when oversampled before a shuffled split, compared with −0.041 under walk-forward validation. The leaky scores also ranked the 36 tuning settings almost in reverse (rank correlation −0.61), so they would have led to the wrong model being selected.

## 5. Proposed model development workflow

&nbsp;

My Jupyter notebook implements the following approach:

- Construct the dataset and define the classification target.

- Reserve the final 20% of observations as an untouched chronological holdout.

- Establish five walk-forward validation folds with appropriate purge gaps.

- Apply preprocessing and oversampling exclusively within each training fold.

- Evaluate 36 combinations of model hyperparameters and oversampling ratios.

- Compare models using sensitivity, precision, AUC and MCC against a persistence benchmark.

- Select and refit the preferred model.

## 6. Testing generalisation

&nbsp;

The selected model is evaluated once on the untouched 2020–2026 holdout. My tuned logistic regression model raised no warnings on the holdout (MCC of zero), compared with 0.084 for the persistence benchmark.

This indicates that oversampling and hyperparameter tuning alone cannot overcome structural changes in financial markets. An important lesson for Stage 2 is that reliable validation and honest reporting of limitations are more valuable than apparently strong in-sample performance.

Martin Griffin
