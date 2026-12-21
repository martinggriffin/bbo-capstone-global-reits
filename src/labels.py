"""Target labels and features for the UK REIT drawdown study (Modules 7 and 8).

All features use information known at the close of each day. Gilt and Bank Rate
values are lagged one day to allow for publication.

Source: M7_Capstone_Oversampling_CV.ipynb, cells 3 and 5.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

HORIZON = 60          # label horizon and purge gap, trading days
THRESHOLD = -0.10     # a fall of 10% or more counts as an event


def sector_index(prices: pd.DataFrame, rate_days: pd.Index, min_companies: int = 1,
                 stale_window: int = 63, stale_share: float = 0.10) -> tuple[pd.Series, pd.Series]:
    """Equal-weighted sector index from company closing prices.

    A company is excluded on days when more than `stale_share` of its last
    `stale_window` daily returns were exactly zero (a sign of a stale quote).
    Returns (index level, daily sector return).
    """
    r_all = prices.pct_change(fill_method=None)
    stale = (r_all == 0).astype(float).where(r_all.notna()).rolling(stale_window, min_periods=stale_window).mean() > stale_share
    days = rate_days.intersection(prices.index)
    r = prices.reindex(days).pct_change(fill_method=None).mask(stale.reindex(days).fillna(False).astype(bool))
    n_co = r.notna().sum(axis=1)
    sector_ret = r.mean(axis=1).where(n_co >= min_companies).dropna()
    return (1 + sector_ret).cumprod(), sector_ret


def forward_min_return(level: pd.Series, horizon: int = HORIZON) -> pd.Series:
    """Lowest close over the next `horizon` trading days, relative to today's close.

    This is a drawdown measure, not the return on day `horizon`. Days without a
    full forward window are left missing.
    """
    fwd = pd.concat([level.shift(-k) for k in range(1, horizon + 1)], axis=1).min(axis=1) / level - 1
    return fwd.where(level.shift(-horizon).notna())


def past_min_return(level: pd.Series, horizon: int = HORIZON) -> pd.Series:
    """Lowest close over the last `horizon` days relative to the close `horizon` days ago.

    Known at today's close. Used for the persistence benchmark.
    """
    return pd.concat([level.shift(k) for k in range(0, horizon)], axis=1).min(axis=1) / level.shift(horizon) - 1


def build_features(level: pd.Series, sector_ret: pd.Series, rates: pd.DataFrame, equity_index: pd.Series) -> pd.DataFrame:
    """Thirteen features known at today's close.

    rates needs columns 'y10' (10-year gilt yield, %) and 'short' (Bank Rate, %).
    """
    idx = level.index
    y10 = rates["y10"].reindex(idx)
    bank = rates["short"].reindex(rates.index.union(idx)).ffill().reindex(idx)
    ft = equity_index.reindex(equity_index.index.union(idx)).ffill().reindex(idx)
    F = pd.DataFrame(index=idx)
    F["ret_21d"] = level.pct_change(21)
    F["ret_63d"] = level.pct_change(63)
    F["ret_126d"] = level.pct_change(126)
    F["vol_21d"] = sector_ret.rolling(21).std() * np.sqrt(252)
    F["vol_63d"] = sector_ret.rolling(63).std() * np.sqrt(252)
    F["dd_252d"] = level / level.rolling(252).max() - 1
    F["rel_ftse_63d"] = level.pct_change(63) - ft.pct_change(63)
    yl = y10.shift(1)
    F["gilt_10y"] = yl
    F["gilt_chg_21d"] = yl.diff(21)
    F["gilt_chg_63d"] = yl.diff(63)
    F["bank_rate"] = bank.shift(1)
    F["slope_10y_bank"] = yl - bank.shift(1)
    dy = y10.diff()
    F["gilt_beta_252d"] = sector_ret.rolling(252).cov(dy) / dy.rolling(252).var()
    return F


def make_panel(level: pd.Series, sector_ret: pd.Series, rates: pd.DataFrame, equity_index: pd.Series,
               horizon: int = HORIZON, threshold: float = THRESHOLD):
    """Features, label and persistence benchmark on complete rows only.

    Returns (X, y, persistence, dates, feature_names, panel).
    """
    F = build_features(level, sector_ret, rates, equity_index)
    feats = list(F.columns)
    F["fwd_min"] = forward_min_return(level, horizon)
    F["past_min"] = past_min_return(level, horizon)
    F = F.dropna()
    y = (F.fwd_min <= threshold).astype(int).to_numpy()
    persistence = (F.past_min <= threshold).astype(int).to_numpy()
    return F[feats].to_numpy(), y, persistence, F.index, feats, F
