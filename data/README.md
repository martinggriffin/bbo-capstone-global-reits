# Current Data Files

The CSV and Excel contain the compiled monthly government-yield series. [Its documentation](government_bond_yields_monthly.md) distinguishes completed internal reconciliation from unresolved original-series provenance.

Price/rate, M8 extension and ETF/FX inputs are in the current calculation ZIP at the repository root. M9 has its own source directory inside its complete pack. [The datasheet](../docs/datasheet.md) maps all current inputs. [The run guide](../RUN_GUIDE.md) specifies extraction, dependencies and execution.

Do not replace original observations with illustrative values to close a provenance gap. The source pull script is a separate acquisition utility, not an authenticated rebuild of the compiled file.
