"""Hold a share (or a sector) or cash: tuning tested against buy and hold (Module 8).

Each month a model gives the chance that the shares will return less than cash.
The rule holds the shares unless that chance is above a cut-off set from the
cost of each mistake. Settings are tuned in date order on the early years and
scored on later years, after dealing costs.

Usage
    python src/hold_or_cash.py --data-dir data/synthetic --column CO1 --test-start 2020-01
    python src/hold_or_cash.py --data-dir data/private --prices m8_uk_reit_total_return_daily.csv \
        --rates m8_uk_rates_daily.csv --column BLND --test-start 2012-12 --write-notebook-files

Leave out --column to use the equal-weighted average of every company.
"""
from __future__ import annotations

import argparse
import itertools
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss
from sklearn.model_selection import TimeSeriesSplit, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["yield_level", "yield_chg_3m", "yield_chg_12m", "curve", "policy_chg_12m",
            "return_1m", "return_3m", "return_12m", "volatility", "from_high"]


def monthly_table(returns: pd.Series, rates: pd.DataFrame) -> pd.DataFrame:
    """Turn daily returns and rates (y10, short) into one row per monthly decision.

    Features use prices up to the second-last trading day of the month. R is the
    return of the shares over the following month, C the return on cash, and y is
    1 if the shares return less than cash.
    """
    level = (1 + returns).cumprod()
    days = pd.Series(level.index, index=level.index).groupby(level.index.to_period("M"))
    last, signal = days.max(), days.apply(lambda s: s.iloc[-2])
    at = lambda s, when: s.loc[when].set_axis(when.index)
    price, q = at(level, signal), at(rates, signal)
    d = pd.DataFrame({
        "yield_level": q.y10, "yield_chg_3m": q.y10.diff(3), "yield_chg_12m": q.y10.diff(12),
        "curve": q.y10 - q.short, "policy_chg_12m": q.short.diff(12),
        "return_1m": price.pct_change(), "return_3m": price.pct_change(3), "return_12m": price.pct_change(12),
        "volatility": at(returns.rolling(60).std() * 252 ** .5, signal),
        "from_high": at(level / level.rolling(252).max() - 1, signal)})
    d["R"] = at(level, last).pct_change().shift(-1)
    d["C"] = q.short / 1200
    d["trend"] = (price > price.rolling(10).mean()).astype(int)      # ten-month trend rule
    d["y"] = (d.R < d.C).astype(int)
    return d.dropna()


def candidates():
    """The 37 settings: five of logistic regression and 32 of gradient boosting."""
    out = [("Logistic", {"C": c}, make_pipeline(StandardScaler(), LogisticRegression(C=c, max_iter=2000)))
           for c in (.001, .01, .1, 1, 10)]
    for depth, rate, trees in itertools.product((1, 2, 3, 5), (.01, .03, .1, .3), (50, 150)):
        out.append(("Boosting", {"depth": depth, "rate": rate, "trees": trees},
                    GradientBoostingClassifier(max_depth=depth, learning_rate=rate, n_estimators=trees, random_state=0)))
    return out


def cutoff(d: pd.DataFrame) -> float:
    """Chance of a bad month above which selling pays: average gain / (average gain + average loss)."""
    e = d.R - d.C
    gain, loss = e[e >= 0].mean(), -e[e < 0].mean()
    return gain / (gain + loss)


def tune(dev: pd.DataFrame) -> pd.DataFrame:
    """Score every setting by Brier score on date-ordered folds with a one-month gap."""
    cv = TimeSeriesSplit(5, gap=1)
    rows = [(name, str(s), -cross_val_score(m, dev[FEATURES], dev.y, cv=cv, scoring="neg_brier_score").mean())
            for name, s, m in candidates()]
    out = pd.DataFrame(rows, columns=["model", "settings", "brier"])
    out.attrs["constant_guess"] = np.mean([brier_score_loss(dev.y.iloc[b], np.repeat(dev.y.iloc[a].mean(), len(b)))
                                           for a, b in cv.split(dev)])
    return out


def positions(d: pd.DataFrame, model, start: str) -> pd.Series:
    """1 = shares, 0 = cash. Refitted each month on months whose outcome was already known."""
    pos = {}
    for t in d.index[d.index >= pd.Period(start, "M")]:
        known = d.loc[:t - 1].iloc[:-1]           # last month's outcome ends after the decision day, so drop it
        chance = model.fit(known[FEATURES], known.y).predict_proba(d.loc[[t], FEATURES])[0, 1]
        pos[t] = int(chance < cutoff(known))
    return pd.Series(pos)


def performance(pos: pd.Series, d: pd.DataFrame, buy: float = .006, sell: float = .001) -> dict:
    """Growth of 10,000, return a year, worst fall and trades, after dealing costs."""
    x, change = d.loc[pos.index], pos.diff().fillna(pos.iloc[0])
    cost = change.clip(lower=0) * buy + (-change).clip(lower=0) * sell
    w = ((1 - cost) * (1 + pos * x.R + (1 - pos) * x.C)).cumprod()
    return {"10,000 became": round(10000 * w.iloc[-1]), "return a year %": round((w.iloc[-1] ** (12 / len(w)) - 1) * 100, 1),
            "worst fall %": round((w / np.maximum(w.cummax(), 1) - 1).min() * 100), "trades": int(change.abs().sum())}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-dir", type=Path, default=Path("data/private"))
    ap.add_argument("--prices", default="long_history_UK_reit_prices_daily.csv")
    ap.add_argument("--rates", default="long_history_UK_rates_daily.csv")
    ap.add_argument("--column", help="company to test; default is the average of all")
    ap.add_argument("--start", default="1993-01-01")
    ap.add_argument("--end", default="2026-10-31")
    ap.add_argument("--test-start", default="2012-12", help="month of the first test decision")
    ap.add_argument("--buy", type=float, default=.006)
    ap.add_argument("--sell", type=float, default=.001)
    ap.add_argument("--write-notebook-files", action="store_true", help="also write the inputs of the Module 8 British Land notebook")
    a = ap.parse_args(argv)

    prices = pd.read_csv(a.data_dir / a.prices, index_col=0, parse_dates=True)
    rates = pd.read_csv(a.data_dir / a.rates, index_col=0, parse_dates=True)[["y10", "short"]]
    daily = prices.ffill(limit=5).pct_change(fill_method=None)
    r = (daily[a.column] if a.column else daily.mean(axis=1)).loc[a.start:a.end].fillna(0)
    q = rates.reindex(r.index.union(rates.index)).ffill(limit=10).reindex(r.index)
    d = monthly_table(r, q)
    dev, test = d.loc[:pd.Period(a.test_start, "M") - 1], d.loc[a.test_start:]

    grid = tune(dev)
    best = grid.brier.idxmin()
    print(f"Tuned on {len(dev)} months, tested on {len(test)}")
    print(f"Best setting: {grid.model[best]} {grid.settings[best]}, Brier {grid.brier[best]:.4f}; constant guess {grid.attrs['constant_guess']:.4f}")
    rules = {"Buy and hold": pd.Series(1, index=test.index),
             "Tuned model": positions(d, candidates()[best][2], a.test_start),
             "Most flexible": positions(d, candidates()[-1][2], a.test_start),
             "Ten-month trend": test.trend, "Cash": pd.Series(0, index=test.index)}
    print(pd.DataFrame({k: performance(v, d, a.buy, a.sell) for k, v in rules.items()}).T.to_string())

    if a.write_notebook_files:
        month_end = lambda s: s.groupby(s.index.to_period("M")).last()
        d.to_csv(a.data_dir / "m8_british_land_monthly.csv")
        m = month_end(prices.ffill(limit=5)).pct_change().loc["1994-12":a.end[:7]]
        m.assign(gilt_change=month_end(rates.y10.ffill(limit=10)).diff().reindex(m.index)).to_csv(a.data_dir / "m8_uk_reit_months.csv")


if __name__ == "__main__":
    main()
