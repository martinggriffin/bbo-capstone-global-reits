# Datasheet: UK Listed Property, Gilt Yields and the FTSE 100

## Current file update - 31 December 2026

The hub now includes seven completed calculation notebooks and the Module 9 R6 report and full pack. [Current results](../RECONSTRUCTION_STATUS.md) give the definitions and output summaries for the latest calculations. [Module 9](M09_Decision_Trees.md) records the decision-tree study. The earlier study documentation below is retained with its original samples and definitions.


Completed on the course template (Module 25 final project templates). Draft, 21 December 2026; documentation revised 31 December 2026. Covers Stage 1. Answers are limited to what the author can confirm; gaps are stated.

&nbsp;

| | |
|---|---|
| Data used in | Modules 3 to 8 of the capstone. The Module 7 and 8 figures in this repository were re-checked against the saved notebook outputs |
| Files in this repository | data/government_bond_yields_monthly.csv (compiled series; source reconciliation outstanding). Licensed price files are not included |
| Code that reads the data | src/run_pipeline.py, src/labels.py |

## 1. Motivation

&nbsp;

For what purpose was the dataset created?

To study how UK listed property companies (REITs) move with government bond yields, and to test whether a model can warn of large falls in the sector. It supports the capstone question: do rate and risk measures give useful warning of large falls in UK listed property?

&nbsp;

Who created the dataset and on behalf of which entity? Who funded it?

Martin Griffin assembled it for the Imperial College Business School Professional Certificate in Machine Learning and Artificial Intelligence capstone. There was no external funding. The underlying prices and yields were created by the market data providers and central banks named in section 3.

## 2. Composition

&nbsp;

What do the instances represent?

Each instance is one London trading day. A row holds the closing prices of the UK listed property companies in the panel, the FTSE 100 index level, the 10-year gilt yield and Bank Rate. The monthly bond file holds one row per month end.

&nbsp;

How many instances are there?

| Panel | Rows | Period | Used in |
|---|---|---|---|
| Main panel, ten UK REITs | 1,260 days | June 2021 to June 2026 | Modules 3 to 5, Module 8 |
| Long history, sector index (reported; verification against input outstanding) | 7,986 days | 3 December 1993 to 20 November 2026 | Modules 6 and 7 |
| Module 7 modelling panel | 7,674 days | 22 September 1995 to 27 August 2026 | Module 7 (first year lost to 252-day windows; last 60 days lack a full label window) |
| British Land and nine other UK REITs, total return | 383 monthly decisions for British Land | November 1994 to September 2026 | Module 8 |
| US REIT index, total return | 646 monthly decisions | December 1972 to September 2026 | Module 8 |
| Government bond yields | 443 months | January 1990 to November 2026 | Rate context, Modules 3 to 8 |

The ten companies in the main panel are SGRO, LAND, BLND, UTG, BBOX, LMP, BYG, DLN, GPE and SHC. The long history averages 1.9 companies a day in the 1990s, 5.0 in the 2000s, 9.2 in the 2010s and 9.9 in the 2020s.

&nbsp;

Is there any missing data?

Yes. Companies enter the long history as they list, so early years rest on few companies. A company is dropped on days when more than 10% of its last 63 daily returns were exactly zero (a stale quote). SEGRO prices from 24 June 2026 are excluded in Module 7 after a data problem was found. In the bond file the euro area starts in 2004, Canada in 2001 and Australia in 2013.

&nbsp;

Does the dataset contain data that might be considered confidential?

No personal or confidential data. The price data are licensed, which limits how they can be shared (section 6), but they are not confidential.

## 3. Collection process

&nbsp;

How was the data acquired?

| Data | Source |
|---|---|
| Company closing prices | Yahoo Finance and EODHD (licensed market data) |
| FTSE 100 index | Yahoo Finance |
| Gilt yields and Bank Rate | Bank of England Statistical Interactive Database |
| Other government bond yields | Recorded sources: US Treasury via the Federal Reserve, European Central Bank, Ministry of Finance Japan, Bank of Canada, Reserve Bank of Australia; compilation and reconciliation to originals remain unverified |

&nbsp;

If the dataset is a sample of a larger set, what was the sampling strategy?

The main panel is ten UK REITs chosen by the author from those still listed when the work began, across the main property sectors. It is not a random sample. Companies taken over or delisted before then are missing (eight takeovers in 2023 to 2025 alone), so the panel is a survivor panel. The direction and size of the resulting bias have not been established.

&nbsp;

Over what time frame was the data collected?

Downloaded between September and December 2026, covering December 1993 to November 2026.

## 4. Preprocessing, cleaning and labelling

&nbsp;

Was any preprocessing, cleaning or labelling done?

Yes.

- Prices converted to daily returns. The sector index is the equal-weighted average return of the companies quoted that day, compounded.

- Rates are lagged one trading day in the features, to allow for publication.

- Thirteen features, each known at the day's close: sector returns over 21, 63 and 126 days; volatility over 21 and 63 days; drawdown from the 252-day high; return relative to the FTSE 100 over 63 days; the 10-year gilt yield and its change over 21 and 63 days; Bank Rate; the gap between the gilt yield and Bank Rate; and the sector's 252-day sensitivity to daily gilt moves.

- Module 7 label: 1 if the lowest close over the next 60 trading days is 10% or more below today's close, otherwise 0. This measures the worst point in the window, not the price on day 60. 23.3% of days carry label 1.

- Module 7 benchmark: persistence, which flags a day if the lowest close over the last 60 days was 10% or more below the close 60 days earlier.

- Module 8 label: 1 if the sector's market-adjusted sensitivity to the 10-year gilt over the next 20 trading days is −5% or less per 100 basis points.

- Module 8 shares-or-cash label: 1 if the shares return less than cash over the next month, otherwise 0. The decision uses prices up to the second-last trading day of the month in the UK test.

- Return basis differs by module: price returns in Modules 3, 5, 6 and 7 and in the Module 8 rate-sensitivity study; dividends added in Module 4 and in the Module 8 British Land and US REIT tests.

&nbsp;

Was the raw data saved in addition to the processed data?

Yes. The raw downloads are kept privately by the author with the processing notebooks.

## 5. Uses

&nbsp;

What other tasks could the dataset be used for?

Measuring how listed property responds to rate changes; studying sector drawdowns; teaching date-ordered validation on financial time series.

&nbsp;

Is there anything about the composition or collection that might affect future uses?

- Survivorship. Missing failed and acquired companies may make the sector look better than it was.

- Thin early history. The UK REIT regime began in January 2007. Earlier years use listed property companies and few of them.

- Overlapping labels. Each 60-day label overlaps the next 59, so days are not independent and simple confidence intervals are too narrow. The code uses block bootstrap intervals for this reason.

- Regime change. On 64% of holdout days the sector's gilt sensitivity lay outside its 1st to 99th percentile range in the development years.

- The data contain no information about individuals, so unfair treatment of people is not a risk. The main risk is financial: treating a weak signal as a forecast.

&nbsp;

Are there tasks for which the dataset should not be used?

Investment or trading decisions. The data have no trading costs, no point-in-time index membership and a survivor panel.

## 6. Distribution

&nbsp;

How has the dataset already been distributed?

Only the compiled monthly bond yield file is in this repository; exact build provenance and reconciliation to original source series remain unverified. The licensed price files are not distributed. data/README.md gives the file names, columns and sources so that a user with their own data access can rebuild them, and src/make_synthetic_data.py creates stand-in files for testing the code.

&nbsp;

Is it subject to copyright or licence terms?

Yes. Yahoo Finance and EODHD terms do not allow redistribution of their price data. Bank of England and other central bank series are published for public use under each source's own terms, which users should check before reuse.

## 7. Maintenance

&nbsp;

Who maintains the dataset?

Martin Griffin, updated as each module is completed. Stage 2 will add a new data set for the Bayesian optimisation challenge.
