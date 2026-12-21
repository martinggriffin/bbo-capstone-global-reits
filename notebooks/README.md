# Notebooks

Each notebook reads its data from a local folder and contains no data, keys or tokens. Saved outputs show summary tables and charts only.

| Notebook | Module | What it does | Data it expects |
|---|---|---|---|
| M5_1_UK_REIT_Splitting.ipynb | 5 | Train, validation and test splits on the UK REIT panel; walk-forward against shuffled splits | Company price files, by ticker |
| M5_1_Property_TimeSeries_Splitting.ipynb | 5 | The same comparison on property time series (US REITs, macro, residential prices and rents) | NAREIT, macro, RPPI and rent files |
| M7_Capstone_Oversampling_CV.ipynb | 7 | Drawdown label, purged walk-forward validation, oversampling inside folds, the leaky comparison, tuning and the one-off holdout | The three files listed in [data/README.md](../data/README.md) |

The Module 8 notebook is not included because it embeds licensed price and company data. Its modelling method is reproduced in src/models.py.

To run the Module 7 notebook in Colab, open it, run the first cell and upload the three files when asked. In Jupyter, put them in a folder named data next to the notebook.
