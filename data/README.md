# Data

The modelling data come from licensed price feeds, which do not allow redistribution. This folder holds only the public bond yield file and a description of the licensed inputs, so that a user with their own data access can rebuild them. Full details are in the [data sheet](../docs/datasheet.md).

## 1. Files in this folder

&nbsp;

| File | Contents | Source |
|---|---|---|
| government_bond_yields_monthly.csv | 10- and 5-year government bond yields for six markets, month end, January 1990 to November 2026 | Central banks and finance ministries (see the cover page) |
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

The Bank of England rates are public and could be published; they are kept with the other inputs so the three files stay consistent.

## 3. Synthetic stand-ins

&nbsp;

`python src/make_synthetic_data.py --out data/synthetic` writes random files with the same names and columns. They let anyone run the code and the tests. Results from them carry no information about the market.

## 4. Caveats

&nbsp;

- The company panel is a survivor panel: companies taken over or delisted earlier are missing.

- Few companies have data before 2007, when the UK REIT regime began.

- The bond yield file is a draft until each series has been checked against its source.
