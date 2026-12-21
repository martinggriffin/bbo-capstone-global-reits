"""Date-ordered validation, oversampling inside folds and scoring.

Source: M7_Capstone_Oversampling_CV.ipynb, cells 9 and 12.

Rules the functions enforce:
- the final share of dates is held back and scored once;
- a purge gap of `horizon` days separates each training block from the block it
  is scored on, so no training label window overlaps a validation date;
- oversampling is applied to training rows only, inside each fold.
"""
from __future__ import annotations

import numpy as np
from sklearn.metrics import confusion_matrix, matthews_corrcoef, roc_auc_score
from sklearn.model_selection import KFold

from labels import HORIZON


def split_dev_holdout(n: int, frac: float = 0.20, horizon: int = HORIZON):
    """Development positions and holdout positions, with a purge gap between them."""
    h0 = int(round(n * (1 - frac)))
    return np.arange(h0 - horizon), np.arange(h0, n)


def walk_forward(idx: np.ndarray, k: int = 5, horizon: int = HORIZON):
    """Expanding-window folds. Each validation block follows its training data,
    with `horizon` positions removed between them."""
    for block in np.array_split(idx, k + 1)[1:]:
        yield idx[idx < block[0] - horizon], block


def shuffled(idx: np.ndarray, k: int = 5, seed: int = 42):
    """Shuffled k-fold. Included only to show how it overstates skill on time series."""
    for tr, va in KFold(k, shuffle=True, random_state=seed).split(idx):
        yield idx[tr], idx[va]


def check_purged(folds, horizon: int = HORIZON) -> None:
    """Raise if any training label window reaches into its validation block."""
    for tr, va in folds:
        if len(tr) and tr.max() + horizon >= va.min():
            raise AssertionError("training labels overlap the validation block")


def oversample(X: np.ndarray, y: np.ndarray, ratio: float, rng: np.random.Generator):
    """Random oversampling of label-1 rows to `ratio` positives per negative.

    Call on training rows only. ratio=0 returns the data unchanged.
    """
    if not ratio:
        return X, y
    pos, neg = np.where(y == 1)[0], np.where(y == 0)[0]
    need = int(round(ratio * len(neg))) - len(pos)
    if len(pos) == 0 or need <= 0:
        return X, y
    keep = np.concatenate([np.arange(len(y)), rng.choice(pos, need, replace=True)])
    return X[keep], y[keep]


def scores(y_true: np.ndarray, pred: np.ndarray, prob: np.ndarray | None = None) -> dict:
    """Accuracy, sensitivity, specificity, precision, MCC, share flagged and AUC."""
    tn, fp, fn, tp = confusion_matrix(y_true, pred, labels=[0, 1]).ravel()
    out = dict(
        accuracy=(tp + tn) / len(y_true),
        sensitivity=tp / (tp + fn) if tp + fn else np.nan,
        specificity=tn / (tn + fp) if tn + fp else np.nan,
        precision=tp / (tp + fp) if tp + fp else np.nan,
        mcc=matthews_corrcoef(y_true, pred),
        flagged=(tp + fp) / len(y_true),
    )
    if prob is not None and len(np.unique(y_true)) == 2:
        out["auc"] = roc_auc_score(y_true, prob)
    return out


def run_cv(X, y, folds, make_model, ratio: float = 0.0, seed: int = 42, threshold: float = 0.5) -> dict:
    """Score a model across folds, oversampling inside each training block.

    Returns pooled out-of-fold scores plus the MCC of each fold.
    """
    rng = np.random.default_rng(seed)
    ys, probs, fold_mcc = [], [], []
    for tr, va in folds:
        Xt, yt = oversample(X[tr], y[tr], ratio, rng)
        if len(np.unique(yt)) < 2:
            raise ValueError("a training block holds only one class; use fewer folds or a longer history")
        p = make_model().fit(Xt, yt).predict_proba(X[va])[:, 1]
        ys.append(y[va]); probs.append(p)
        fold_mcc.append(matthews_corrcoef(y[va], (p >= threshold).astype(int)))
    ys, probs = np.concatenate(ys), np.concatenate(probs)
    out = scores(ys, (probs >= threshold).astype(int), probs)
    out["fold_mcc"] = fold_mcc
    return out


def block_bootstrap_mcc(y_true, pred, block: int = 60, n: int = 2000, seed: int = 42):
    """95% interval for MCC from a circular block bootstrap, which keeps the
    serial dependence that overlapping 60-day labels create."""
    rng = np.random.default_rng(seed)
    m = len(y_true)
    nblocks = int(np.ceil(m / block))
    vals = []
    for _ in range(n):
        starts = rng.integers(0, m, nblocks)
        ix = ((starts[:, None] + np.arange(block)) % m).ravel()[:m]
        vals.append(matthews_corrcoef(y_true[ix], pred[ix]))
    return tuple(np.quantile(vals, [0.025, 0.975]))
