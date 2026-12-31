# Data Set: Government Bond Yields, Monthly

| | |
|---|---|
| File | government_bond_yields_monthly.csv |
| Rows | 443 (one per month end) |
| Period | January 1990 to November 2026 |
| Unit | Per cent a year, month-end value |
| Prepared | 21 December 2026, Martin Griffin |
| Status | Compiled file present in repository. All 443 dates and 12 yield columns reconcile internally between CSV and Excel; original source-series authentication remains outstanding. |
| Use in the capstone | Rate reference and reconciliation through Module 9; global columns are comparative context |

## 1. Columns

&nbsp;

| Column | Market | Maturity | Coverage | Source |
|---|---|---|---|---|
| month_end | | | All rows | |
| UK_10y, UK_5y | United Kingdom | 10 and 5 years | 1990– | Bank of England |
| US_10y, US_5y | United States | 10 and 5 years | 1990– | US Treasury, via the Federal Reserve |
| EU_10y, EU_5y | Euro area | 10 and 5 years | 2004– | European Central Bank, AAA-rated curve |
| JP_10y, JP_5y | Japan | 10 and 5 years | 1990– | Ministry of Finance, Japan |
| CA_10y, CA_5y | Canada | 10 and 5 years | 2001– | Bank of Canada |
| AU_10y, AU_5y | Australia | 10 and 5 years | 2013– | Reserve Bank of Australia |

Blank cells mean no data for that market in that month.

## 2. Last six months

&nbsp;

| Month end | UK 10y | US 10y | Euro area 10y | Japan 10y | Canada 10y | Australia 10y |
|---|---|---|---|---|---|---|
| 2026-06-30 | 4.83 | 4.42 | 2.92 | 2.69 | 3.38 | 4.73 |
| 2026-07-31 | 5.10 | 4.75 | 3.23 | 2.80 | 3.65 | 4.94 |
| 2026-08-31 | 5.14 | 4.76 | 3.34 | 2.94 | 3.73 | 5.09 |
| 2026-09-30 | 5.40 | 5.29 | 3.58 | 3.06 | 3.99 | 5.34 |
| 2026-10-31 | 5.28 | 4.93 | 3.37 | 2.82 | 3.78 | 5.12 |
| 2026-11-30 | 5.17 | 4.91 | 3.32 | 2.78 | 3.68 | 5.08 |

## 3. How it was built

&nbsp;

The repository includes a compiled monthly bond-yield series. The Bank of England is the recorded source for UK gilt yields. The separate script pull_global_bonds.py downloads EODHD yields; the workbook names build_global_bonds.py. The exact procedure used to build this CSV and reconciliation to original central-bank series have not been established. The source labels above are recorded provenance, not independently reconciled observations.

## 4. Caveats

&nbsp;

- Different curves. The euro-area series is the ECB's AAA-rated curve, not a single country's bonds. Each source fits or quotes its curve differently, so levels are not exactly like-for-like.

- Month-end values. One observation per month; moves within the month are not shown.

- Gaps. The euro area starts in 2004, Canada in 2001 and Australia in 2013.

- Sources to confirm. Each series should be checked against the source's own published figures before it is relied on.

- REIT returns are supplied separately in the calculation pack. This file contains only the stored monthly yield series. Original source-series and build verification remain outstanding.

## Current Reconciliation

The current bond notebook compares the CSV and workbook explicitly and records all 13 column checks. A separate 59-month comparison to the saved daily UK snapshot differs by up to 0.1565 percentage points (10-year) and 0.0958 (5-year). This is an unresolved series/date reconciliation, not proof that either source is correct. See the current calculation pack and run guide.
