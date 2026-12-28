# Capstone Component 8.1: Applying K-Nearest Neighbours to Interest Rates, Inflation and Listed Real Estate

Posted on Canvas, 28 December 2026. Every figure checked against M8_KNN_Rates_and_Inflation.ipynb.

&nbsp;

For Module 8, I explored whether K-Nearest Neighbours (KNN) could identify comparable historical economic regimes and help forecast changes in interest rates and inflation.

This complements my MSc Real Estate Finance and Investment research, particularly the relationship between macroeconomic conditions, property valuations and listed real estate performance.

## Methodology

&nbsp;

Using historical UK 10-year gilt yields and lagged CPI inflation, I developed a Python notebook and Excel model incorporating:

- 272 eligible historical training observations.
- Feature standardisation and Euclidean distance.
- Testing K values of 3, 5, 7, 12 and 20.
- Chronological training, validation and testing to reduce look-ahead bias.
- A simple no-change forecasting benchmark.

## Worked example

&nbsp;

Using June 2024 as a historical test case, the five-neighbour model produced the following three-month forecasts:

| Variable | Predicted | Actual |
|---|---|---|
| 10-year gilt yield | 4.159% | 3.992% |
| Lagged CPI inflation | 2.16% | 2.20% |

The model captured the inflation movement reasonably well but failed to anticipate the decline in gilt yields.

## Model validation

&nbsp;

Validation selected K = 3 based on the gilt yield forecasting error. However, the held-out results demonstrated that the optimised KNN model underperformed the no-change benchmark.

| Mean absolute error | KNN | Benchmark |
|---|---|---|
| Gilt yield | 30.47 bps | 24.42 bps |
| Inflation | 0.710 pp | 0.500 pp |

## Critical reflection

&nbsp;

The most important finding was that greater model complexity did not necessarily deliver better predictive accuracy.

KNN assumes that similar historical conditions provide useful information about future outcomes. However, structural changes associated with the global financial crisis, COVID-19 and the subsequent interest rate reset may weaken this relationship.

Furthermore, historical economic data may be revised, creating additional challenges when reconstructing the information available at the original forecast date.

## Further research

&nbsp;

I intend to extend the model to incorporate:

- Yield curve movements and monetary policy rates.
- Gold prices and macroeconomic events.
- Prime commercial property yields.
- British Land, Landsec and global REIT total returns.

The objective is to investigate whether macroeconomic regime identification can improve our understanding of listed property performance.

Discussion question: Would distance-weighted KNN and additional macroeconomic features improve out-of-sample forecasting accuracy, or would they introduce greater dimensionality and overfitting risks?

My conclusion is that machine learning should be assessed by its incremental predictive value, rather than its sophistication alone.

Martin Griffin
