"""Model definitions and hyperparameter grids (Modules 7 and 8).

Sources: M7_Capstone_Oversampling_CV.ipynb, cell 12 (logistic regression and
random forest); M8_400m_Capstone.ipynb, section 11 (KNN, logistic regression,
random forest and gradient boosting grids, tuned on Brier score with
date-ordered folds and a 30-session gap).
"""
from __future__ import annotations

from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, TimeSeriesSplit
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

SEED = 42


def logistic(C: float = 1.0):
    """Scaled logistic regression. Scaling matters because features differ in units."""
    return make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=2000))


def forest(depth=6, leaf=25, trees=200, seed=SEED):
    """Random forest. Depth and leaf size limit how closely trees fit the training dates."""
    return RandomForestClassifier(n_estimators=trees, max_depth=depth, min_samples_leaf=leaf,
                                  random_state=seed, n_jobs=-1)


def knn(k: int = 81, p: int = 2):
    """K-nearest neighbours on standardised features (p=2 Euclidean, p=1 Manhattan)."""
    return make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k, p=p))


# Grids used in Module 8, section 11
GRIDS = {
    "KNN": (KNeighborsClassifier(), {"n_neighbors": [5, 11, 21, 41, 81], "p": [1, 2]}),
    "Logit": (LogisticRegression(max_iter=2000), {"C": [0.01, 0.1, 1]}),
    "Forest": (RandomForestClassifier(n_estimators=90, random_state=8),
               {"min_samples_leaf": [10, 40], "max_depth": [3, 6]}),
    "Boost": (GradientBoostingClassifier(random_state=8, max_depth=1),
              {"n_estimators": [30, 80], "learning_rate": [0.03, 0.1]}),
}


def tune(name: str, X_train, y_train, n_splits: int = 5, gap: int = 30):
    """Grid search on date-ordered folds with a gap, scored by Brier score.

    Only training dates are passed in. The test period is not used to choose
    settings.
    """
    model, grid = GRIDS[name]
    pipe = make_pipeline(StandardScaler(), model)
    step = pipe.steps[-1][0]
    grid = {f"{step}__{k}": v for k, v in grid.items()}
    cv = TimeSeriesSplit(n_splits=n_splits, gap=gap)
    return GridSearchCV(pipe, grid, cv=cv, scoring="neg_brier_score").fit(X_train, y_train)
