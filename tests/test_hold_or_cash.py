"""Checks on the Module 8 hold-or-cash test. Run with: pytest -q"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from hold_or_cash import FEATURES, candidates, cutoff, monthly_table, performance, positions  # noqa: E402


def make(days=1800, seed=1):
    rng = np.random.default_rng(seed)
    ix = pd.bdate_range("2012-01-02", periods=days)
    y10 = 3 + np.cumsum(rng.normal(0, .03, days))
    return pd.Series(rng.normal(.0003, .012, days), index=ix), pd.DataFrame({"y10": y10, "short": 1.0}, index=ix)


def test_features_do_not_use_later_prices():
    r, q = make()
    d = monthly_table(r, q)
    month = d.index[-6]
    r2, q2 = r.copy(), q.copy()
    later = r.index[r.index.to_period("M") == month][-1]      # last trading day, after the decision
    r2.loc[later:] = .05; q2.loc[later:, "y10"] = 9.0
    d2 = monthly_table(r2, q2)
    assert np.allclose(d.loc[:month, FEATURES], d2.loc[:month, FEATURES])


def test_decision_does_not_depend_on_later_months():
    d = monthly_table(*make())
    start = str(d.index[-10])
    model = candidates()[1][2]
    changed = d.copy(); changed.iloc[-4:, changed.columns.get_loc("R")] = -.5; changed.iloc[-4:, changed.columns.get_loc("y")] = 1
    a, b = positions(d, model, start), positions(changed, model, start)
    assert a.iloc[:-3].equals(b.iloc[:-3])


def test_costs_are_charged_once_for_buy_and_hold():
    d = monthly_table(*make()).iloc[-24:]
    hold = pd.Series(1, index=d.index)
    free, paid = performance(hold, d, 0, 0), performance(hold, d, .006, .001)
    assert paid["trades"] == 1
    assert np.isclose(paid["10,000 became"], free["10,000 became"] * (1 - .006), atol=1)


def test_cutoff_is_a_probability_and_grid_has_37_settings():
    assert 0 < cutoff(monthly_table(*make())) < 1
    assert len(candidates()) == 37
