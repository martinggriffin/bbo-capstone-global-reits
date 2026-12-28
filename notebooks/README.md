# Notebooks

Each notebook reads its data from a local folder and contains no data, keys or tokens. Saved outputs show summary tables and charts only.

| Notebook | Module | What it does | Data it expects |
|---|---|---|---|
| M5_1_UK_REIT_Splitting.ipynb | 5 | Train, validation and test splits on the UK REIT panel; walk-forward against shuffled splits | Company price files, by ticker |
| M5_1_Property_TimeSeries_Splitting.ipynb | 5 | The same comparison on property time series (US REITs, macro, residential prices and rents) | NAREIT, macro, RPPI and rent files |
| M7_Capstone_Oversampling_CV.ipynb | 7 | Drawdown label, purged walk-forward validation, oversampling inside folds, the leaky comparison, tuning and the one-off holdout | The three files listed in [data/README.md](../data/README.md) |
| M8_KNN_Tuning_UK_REITs.ipynb | 8 | Tunes k in date order, shows what shuffled tuning would have chosen, and scores the model on later dates | m8_sector_daily.csv, caravan.csv |
| M8_KNN_Rates_and_Inflation.ipynb | 8 | The notebook behind the 8.1 post: KNN regression on gilt yields and inflation against no change | M08_UK_Macro_Snapshot.csv |
| M8_British_Land_Rates_Tuning.ipynb | 8 | Tunes 37 settings, tests holding British Land or cash after costs, and measures its rate risk | m8_british_land_monthly.csv, m8_uk_reit_months.csv |
| M8_US_REIT_Tuning_Test.ipynb | 8 | The same test on the US REIT index, 1972 to 2026 | m8_us_reit_monthly.csv |

The Module 8 notebooks read from data/private. The files are described in [data/README.md](../data/README.md). The original Module 8 study is not included because it embeds licensed price and company data.

To run the Module 7 notebook in Colab, open it, run the first cell and upload the three files when asked. In Jupyter, put them in a folder named data next to the notebook.
