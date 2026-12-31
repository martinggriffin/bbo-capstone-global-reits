# Datasheet: Current Calculation Inputs

Martin Griffin | Modules 1-9 | Updated 31 December 2026

## Purpose and Inventory

The datasets support UK listed-property learning and research through Module 9. The current calculation ZIP includes the input snapshots used by its notebooks. Earlier statements that no price inputs are distributed do not describe this release.

| Dataset | Unit and coverage | Location and use |
|---|---|---|
| Ten-company price/rate snapshot | 1,260 daily price rows, 22 June 2021-18 June 2026; 1,259 returns | Calculation pack inputs/wide.csv; M3-M7 |
| M8 recorded snapshot | Embedded original input files, recovered unchanged for the current rerun | inputs/m8_snapshot.zip; M8 |
| ETF and FX observations | Separate fund-proxy and currency observations; dates recorded in the files | inputs/etf_quotes.csv and inputs/fx.csv; M8 comparisons |
| Monthly government yields | 443 month-end rows, January 1990-November 2026; 12 yield columns in percentage points | data/ CSV and Excel; copies in the calculation pack |
| M9 issuer-month input | 14,297 source rows; eligible UK subset 2,902 rows | M9 pack source/m9_reit_fall_rules.csv |
| M9 direct-property example | Sector-level annual transitions; not independent properties | M9 pack source/BL_reported_sector_valuation.csv |

The M3-M7 company labels and feature columns are those in wide.csv. The source snapshot contains the surviving selected companies; it is not a reconstructed point-in-time investable universe. Use the input manifest for exact bytes and hashes rather than assuming similarly named files are equivalent.

## Transformations and Targets

M3 measures daily dependence, conditional falls, VaR and block-bootstrap annual paths. M4 uses price returns for regressions and PCA; it does not add missing dividends. M5 compares a wine-data teaching task and a UK 21-session direction task. M6 uses monthly forecasts and a separately defined forward gilt-sensitivity target. M7 uses a 60-session downside target with training-fold model selection and a purge. M8 preserves its recorded KNN and sensitivity specifications. M9 uses its own monthly downside labels and a separate property regression example. [The model card](model_card.md) maps the studies.

## Provenance and Limitations

Company prices were recorded in earlier work as Yahoo Finance/EODHD inputs and rate data as official-source inputs. This review verifies supplied-file integrity and internal calculation consistency; it does not establish every original download or corporate-action adjustment. Do not describe the price studies as dividend-inclusive total returns without the supporting observations.

The compiled monthly bond file has source labels, but original series IDs and the exact build remain unresolved. The EODHD pull script and the separately named build_global_bonds.py are not interchangeable evidence of its construction. [Bond documentation](../data/government_bond_yields_monthly.md) records what is known.

Historical delistings, data publication vintages and selection history are incomplete. Later revisions may be present in the snapshots. Overlapping forward labels and shared market dates reduce independent information. Internal Excel/CSV agreement alone does not authenticate the underlying observations.

## Distribution and Maintenance

The repository publishes the current calculation pack and the M9 pack, including their supplied snapshots. The seven standalone notebook copies use the same input paths. Synthetic pipeline data are separate test fixtures and are never represented as market results. No blanket claim about redistribution terms is made by this inventory.

Martin Griffin maintains the research scope. Each update records file hashes, run IDs and known limitations. Later modules and official BBO submission status are outside this release.
