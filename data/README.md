# Data

The modelling data come from licensed price feeds, which do not allow redistribution. This folder holds the compiled bond-yield file and a description of the licensed inputs, so that a user with their own data access can rebuild them. Full details are in the [data sheet](../docs/datasheet.md).

## 1. Files in this folder

&nbsp;

| File | Contents | Source |
|---|---|---|
| government_bond_yields_monthly.csv | 10- and 5-year government bond yields for six markets, month end, January 1990 to November 2026 | Recorded central banks and finance ministries (see the cover page); reconciliation outstanding |
| government_bond_yields_monthly.md | Cover page and caveats for the file above | |
| Government_Bond_Yields_Monthly.xlsx | The same data with cover, sources and caveats sheets | |

## 2. Licensed inputs (not included)

&nbsp;

Place these in data/private/, which is excluded from the repository by .gitignore. src/run_pipeline.py reads them.

| File | Columns | Source |
|---|---|---|
| long_history_UK_reit_prices_daily.csv | Date, then one column of daily closing prices per company (ticker as header) | Yahoo Finance or EODHD |
| long_history_UK_rates_daily.csv | Date, y10 (10-year gilt yield, %), short (Bank Rate, %) | [Bank of England Database](https://www.bankofengland.co.uk/boeapps/database/) |
| UK_equity_index_daily.csv | Date, ^FTSE (FTSE 100 index level) | Yahoo Finance |

The Bank of England is the recorded source for UK gilt yields and Bank Rate. The daily rate inputs are kept with the other inputs so the three files stay consistent. The separate script pull_global_bonds.py downloads EODHD yields; the workbook names build_global_bonds.py. The actual build procedure for the compiled monthly CSV and reconciliation to original central-bank series remain unverified.

Module 8 notebooks read these further files from the same folder.

| File | Columns | Source |
|---|---|---|
| m8_sector_daily.csv | Date, sector, market, gilt10, curve, gilt_change, dispersion: daily series worked out from ten UK REITs, the FTSE 100 and gilt yields | Yahoo Finance; gilt yields |
| caravan.csv | The caravan insurance data without its row-number column | ISLR package, Caravan data |
| M08_UK_Macro_Snapshot.csv | month_end, UK_10y, UK_cpi_yoy_lag2_pct | 10-year gilt yield and annual CPI inflation, month end, author's snapshot |
| m8_uk_reit_total_return_daily.csv | Date, then one column of daily total-return prices per company | EODHD |
| m8_uk_rates_daily.csv | Date, y10, short | Bank of England, with later gilt yields from EODHD |
| m8_british_land_monthly.csv, m8_uk_reit_months.csv | Built from the two files above by src/hold_or_cash.py --column BLND --write-notebook-files | Derived |
| m8_us_reit_monthly.csv | One row per month: rate, return and dividend yield features, R (next month's return), C (cash), trend, y | FTSE Nareit All Equity REITs index and US interest rates |

## 3. Synthetic stand-ins

&nbsp;

`python src/make_synthetic_data.py --out data/synthetic` writes random files with the same names and columns. They let anyone run the code and the tests. Results from them carry no information about the market.

## 4. Caveats

&nbsp;

- The company panel is a survivor panel: companies taken over or delisted earlier are missing.

- Few companies have data before 2007, when the UK REIT regime began.

- The bond yield file is a draft until each series has been checked against its source.
