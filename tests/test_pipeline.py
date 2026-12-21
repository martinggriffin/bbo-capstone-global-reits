"""Checks on the leakage controls and label definitions. Run with: pytest -q"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from labels import forward_min_return, past_min_return  # noqa: E402
from validation import check_purged, oversample, split_dev_holdout, walk_forward  # noqa: E402


def test_forward_min_is_lowest_close_not_end_point():
    level = pd.Series([100, 95, 80, 90, 100, 100], dtype=float)
    fwd = forward_min_return(level, horizon=3)
    assert np.isclose(fwd.iloc[0], 80 / 100 - 1)      # lowest of next three closes
    assert fwd.iloc[-3:].isna().all()                  # no full forward window


def test_past_min_uses_only_known_prices():
    level = pd.Series(np.arange(1, 11, dtype=float))
    past = past_min_return(level, horizon=3)
    level2 = level.copy(); level2.iloc[-1] = 0.5        # change a later price
    assert past.iloc[:-1].equals(past_min_return(level2, horizon=3).iloc[:-1])


def test_holdout_purge_gap():
    dev, hold = split_dev_holdout(1000, frac=0.2, horizon=60)
    assert dev.max() + 60 < hold.min()


def test_walk_forward_folds_are_purged_and_ordered():
    folds = list(walk_forward(np.arange(900), k=5, horizon=60))
    check_purged(folds, horizon=60)
    for tr, va in folds:
        assert tr.max() < va.min()


def test_oversampling_touches_training_rows_only():
    rng = np.random.default_rng(0)
    X = np.arange(20).reshape(-1, 1).astype(float); y = np.r_[np.ones(4), np.zeros(16)].astype(int)
    Xo, yo = oversample(X, y, 1.0, rng)
    assert yo.sum() == 16 and set(Xo[yo == 1].ravel()) <= set(X[y == 1].ravel())
    assert oversample(X, y, 0, rng)[0] is X
