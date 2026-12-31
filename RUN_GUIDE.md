# Reproducing the Current Release

## 1. Environment

Use Python 3.12. Create an environment with `python -m venv .venv`, activate it, then run `python -m pip install -r requirements.txt`. Exact tested direct dependencies are pinned, including openpyxl. The calculation pack also records the full installed environment in environment-lock.txt. Jupyter/Colab is optional; the supplied runner does not require a kernel server.

## 2. Seven Calculation Notebooks

Download and extract Imperial_ML_Calculations_Through_M9_31Dec2026.zip. Change directory to its reconstructed_support folder. The directory must contain inputs/, the seven notebooks, run_all.py and requirements.txt. Do not run from the repository notebooks folder without the matching inputs.

Run `python run_all.py`. Each notebook runs top-to-bottom in a separate Python process, with a fresh namespace and cleared saved outputs. The script stops on a failure and records the failing log. This is sequential code-cell execution, not a claimed Jupyter-kernel execution.

Expected outputs: seven executed notebooks; audit/notebook_runs.json and seven logs; 26 CSV tables in supporting_results/; 37 CSV tables in M8_400m_results/. The M8 rerun currently writes 37 tables; the full pack inventory is authoritative if an output is deliberately added. Exclude mean/std fit-time and score-time columns, which measure runtime. Compare numerical CSV values, not unstable PDF metadata. Input hashes must match exactly. Use relative numeric tolerance 1e-8 and absolute tolerance 1e-10 for reproduced floating-point tables; counts, dates and class labels must match exactly. Differences require investigation, not automatic acceptance.

## 3. Module 9

Extract M9_Consolidated_Rewrite_R6_Complete_Pack_31Dec2026.zip and change to its root. Run `python build_r6.py`. It checks eight input hashes, refits the specified classifier and property tree, regenerates charts, and writes reproduced_holdout_predictions.csv, split_candidates.csv and reconciliation.json. Expected counts: development 2,072; embargo 30; holdout 800; TN/FP/FN/TP 369/222/91/118. Expected Brier 0.21531468858443253 and MCC 0.16792509159263855.

Read EVIDENCE_MAP.md for calculated versus retained teaching comparisons. Rebuilding the main tree does not execute missing earlier experiments. The existing report and editable document are supplied; write_r6.py builds Word content, and PDF layout uses a document renderer rather than the modelling code.

## 4. Implementation Tests

From the repository root run `python -m pytest tests -q`. These tests check functions and synthetic fixtures; passing them does not authenticate market data or establish investment performance.

## 5. File Locations and Failures

Inputs are immutable supplied snapshots. Regenerated results belong in the output directories, not inputs/. A missing input or package is a failed check. Record the exact error and restore the documented dependency; do not skip it and label the run complete. Use the current release manifest to compare source, hub and Drive after publication.
