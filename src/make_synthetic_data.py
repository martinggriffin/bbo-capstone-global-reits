"""Write synthetic input files so the pipeline can be run without licensed data.

The series are random. Results from them show only that the code runs; they say
nothing about UK REITs or gilts.

Usage
    python src/make_synthetic_data.py --out data/synthetic
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path("data/synthetic"))
    ap.add_argument("--days", type=int, default=4000)
    ap.add_argument("--companies", type=int, default=8)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args(argv)
    rng = np.random.default_rng(a.seed)
    a.out.mkdir(parents=True, exist_ok=True)
    dates = pd.bdate_range("2010-01-04", periods=a.days)

    y10 = 3 + np.cumsum(rng.normal(0, 0.04, a.days))
    short = np.clip(np.round(y10 - 1 + rng.normal(0, 0.2, a.days), 2), 0.1, None)
    market = rng.normal(0.0002, 0.011, a.days)
    common = rng.normal(0, 0.009, a.days) - 0.8 * np.r_[0, np.diff(y10)] / 100 * 10
    for start in rng.choice(np.arange(260, a.days - 60), size=a.days // 200, replace=False):
        common[start:start + 40] -= 0.006        # sell-off episodes so falls of 10% occur
    prices = {f"CO{i + 1}": 100 * np.exp(np.cumsum(0.9 * common + 0.5 * market + rng.normal(0, 0.012, a.days)))
              for i in range(a.companies)}

    pd.DataFrame(prices, index=dates).rename_axis("Date").to_csv(a.out / "long_history_UK_reit_prices_daily.csv")
    pd.DataFrame({"y10": y10, "short": short}, index=dates).rename_axis("Date").to_csv(a.out / "long_history_UK_rates_daily.csv")
    pd.DataFrame({"^FTSE": 6000 * np.exp(np.cumsum(market))}, index=dates).rename_axis("Date").to_csv(a.out / "UK_equity_index_daily.csv")
    print(f"Synthetic files written to {a.out}")


if __name__ == "__main__":
    main()
