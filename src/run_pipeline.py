"""Run the Module 7 drawdown experiment end to end.

Usage
    python src/run_pipeline.py --data-dir data/private --out outputs
    python src/run_pipeline.py --data-dir data/synthetic --out outputs/synthetic   # smoke test

Expected files in --data-dir (not supplied in this repository; see data/README.md)
    long_history_UK_reit_prices_daily.csv   Date, then one column of closing prices per company
    long_history_UK_rates_daily.csv         Date, y10 (10-year gilt yield, %), short (Bank Rate, %)
    UK_equity_index_daily.csv               Date, ^FTSE (FTSE 100 price index)

Steps
    1. Build the equal-weighted sector index and the 13 features.
    2. Label each day 1 if the index falls 10% or more within the next 60 trading days.
    3. Hold back the final 20% of dates, with a 60-day purge gap.
    4. Score benchmarks and models with walk-forward folds, oversampling inside folds.
    5. Score the 36-setting tuning grid walk-forward (forest depth and leaf size, logistic
       strength, oversampling ratio).
    6. Choose one setting on walk-forward MCC alone, then score it once on the holdout.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from labels import HORIZON, THRESHOLD, make_panel, sector_index  # noqa: E402
from models import forest, knn, logistic, tune  # noqa: E402
from validation import (block_bootstrap_mcc, check_purged, oversample, run_cv,  # noqa: E402
                        scores, split_dev_holdout, walk_forward)

SEED = 42


def load(data_dir: Path):
    px = pd.read_csv(data_dir / "long_history_UK_reit_prices_daily.csv", parse_dates=["Date"], index_col="Date")
    rates = pd.read_csv(data_dir / "long_history_UK_rates_daily.csv", parse_dates=["Date"], index_col="Date")
    ftse = pd.read_csv(data_dir / "UK_equity_index_daily.csv", parse_dates=["Date"], index_col="Date").iloc[:, 0]
    return px, rates, ftse


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-dir", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=Path("outputs"))
    ap.add_argument("--holdout-frac", type=float, default=0.20)
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--with-knn", action="store_true", help="add a KNN tuned on development dates only (Module 8)")
    a = ap.parse_args(argv)
    a.out.mkdir(parents=True, exist_ok=True)

    px, rates, ftse = load(a.data_dir)
    level, sector_ret = sector_index(px, rates["y10"].dropna().index)
    X, y, persistence, dates, feats, _ = make_panel(level, sector_ret, rates, ftse)
    n = len(y)

    dev, hold = split_dev_holdout(n, a.holdout_frac, HORIZON)
    wf = list(walk_forward(np.arange(len(dev)), a.folds, HORIZON))
    check_purged(wf, HORIZON)
    assert dev.max() + HORIZON < hold.min()
    Xd, yd = X[dev], y[dev]
    vv = np.concatenate([va for _, va in wf])

    rows = [dict(model="Never flag", ratio=None, **scores(yd[vv], np.zeros(len(vv), int))),
            dict(model="Persistence", ratio=None, **scores(yd[vv], persistence[dev][vv]))]
    candidates = {}
    for name, mk in [("Logistic regression", lambda: logistic(1.0)), ("Random forest", lambda: forest(6, 25))]:
        for ratio in [0, 0.5, 1.0]:
            res = run_cv(Xd, yd, wf, mk, ratio, SEED)
            candidates[(name, ratio)] = (mk, res["mcc"])
            rows.append(dict(model=name, ratio=ratio, **{k: v for k, v in res.items() if k != "fold_mcc"}))
    if a.with_knn:
        search = tune("KNN", Xd, yd, n_splits=a.folds, gap=HORIZON)
        best = {k.split("__")[1]: v for k, v in search.best_params_.items()}
        mk = (lambda b=best: knn(b["n_neighbors"], b["p"]))
        res = run_cv(Xd, yd, wf, mk, 0, SEED)
        candidates[(f"KNN k={best['n_neighbors']} p={best['p']}", 0)] = (mk, res["mcc"])
        rows.append(dict(model=f"KNN k={best['n_neighbors']} p={best['p']}", ratio=0, **{k: v for k, v in res.items() if k != "fold_mcc"}))
    cv_table = pd.DataFrame(rows)

    # Tuning grid as in the Module 7 notebook: 36 settings, scored walk-forward
    grid_rows = []
    for depth in [3, 6, None]:
        for leaf in [1, 25, 100]:
            for ratio in [0, 0.5, 1.0]:
                mk = (lambda d=depth, l=leaf: forest(d, l))
                res = run_cv(Xd, yd, wf, mk, ratio, SEED)
                name = f"Forest depth {depth or 'none'}, leaf {leaf}"
                candidates[(name, ratio)] = (mk, res["mcc"])
                grid_rows.append(dict(setting=name, ratio=ratio, mcc=res["mcc"], sensitivity=res["sensitivity"]))
    for C in [0.01, 0.1, 1.0]:
        for ratio in [0, 0.5, 1.0]:
            mk = (lambda c=C: logistic(c))
            res = run_cv(Xd, yd, wf, mk, ratio, SEED)
            name = f"Logistic C {C}"
            candidates[(name, ratio)] = (mk, res["mcc"])
            grid_rows.append(dict(setting=name, ratio=ratio, mcc=res["mcc"], sensitivity=res["sensitivity"]))
    pd.DataFrame(grid_rows).to_csv(a.out / "tuning_grid.csv", index=False)

    # Choose on walk-forward MCC only; the holdout plays no part in the choice
    (pick_name, pick_ratio), (pick_mk, pick_cv) = max(candidates.items(), key=lambda kv: kv[1][1])
    Xt, yt = oversample(Xd, yd, pick_ratio, np.random.default_rng(SEED))
    prob = pick_mk().fit(Xt, yt).predict_proba(X[hold])[:, 1]
    pred = (prob >= 0.5).astype(int)
    yh = y[hold]
    hold_rows = []
    for label, p, pr in [(f"{pick_name}, ratio {pick_ratio}", pred, prob), ("Persistence", persistence[hold], None),
                         ("Never flag", np.zeros(len(yh), int), None)]:
        lo, hi = block_bootstrap_mcc(yh, p) if p.any() else (0.0, 0.0)
        hold_rows.append(dict(model=label, **scores(yh, p, pr), mcc_low=lo, mcc_high=hi))
    hold_table = pd.DataFrame(hold_rows)

    cv_table.to_csv(a.out / "walk_forward_scores.csv", index=False)
    hold_table.to_csv(a.out / "holdout_scores.csv", index=False)
    summary = dict(
        panel_days=int(n), panel_from=str(dates[0].date()), panel_to=str(dates[-1].date()),
        label_share=float(y.mean()), horizon=HORIZON, threshold=THRESHOLD,
        development=[str(dates[dev[0]].date()), str(dates[dev[-1]].date())],
        holdout=[str(dates[hold[0]].date()), str(dates[hold[-1]].date())],
        chosen=dict(model=pick_name, ratio=pick_ratio, walk_forward_mcc=float(pick_cv)),
        features=feats,
    )
    (a.out / "summary.json").write_text(json.dumps(summary, indent=1))
    pd.set_option("display.width", 160)
    print(json.dumps(summary, indent=1))
    print(cv_table.round(3).to_string(index=False))
    print(hold_table.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
