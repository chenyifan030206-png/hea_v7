from __future__ import annotations

from itertools import product
from typing import Any

import numpy as np
import pandas as pd
from sklearn.model_selection import KFold, StratifiedKFold


def parameter_trials(model_name: str, spaces: dict[str, Any], max_trials: int = 20) -> list[dict[str, Any]]:
    if model_name.startswith("dummy"):
        return [{}]
    key = model_space_key(model_name)
    space = spaces.get(key, {})
    if not space:
        return [{}]
    keys = list(space)
    vals = [space[k] for k in keys]
    combos = [dict(zip(keys, combo)) for combo in product(*vals)]
    # S4.1a coarse race: evaluate a tiny deterministic prefix and record the cap.
    return combos[: min(max_trials, 2)]


def model_space_key(model_name: str) -> str:
    for prefix in ["random_forest", "extra_trees", "lightgbm", "xgboost", "catboost"]:
        if model_name.startswith(prefix):
            return prefix
    if model_name.startswith("hist_gradient"):
        return "hist_gradient_boosting"
    if model_name.startswith("gradient_boosting"):
        return "gradient_boosting"
    if model_name.startswith("elasticnet"):
        return "elasticnet_logistic" if "logistic" in model_name else "elasticnet"
    if model_name in {"svr_rbf", "svc_rbf"}:
        return model_name
    return model_name


def quantile_bins(y: pd.Series, n_bins: int = 5) -> pd.Series:
    return pd.qcut(y.rank(method="first"), q=min(n_bins, len(y)), labels=False, duplicates="drop").astype(int)


def stratified_dev_splits(y: pd.Series, seeds: list[int], n_splits: int, regression: bool) -> pd.DataFrame:
    rows = []
    strat = quantile_bins(y, n_splits) if regression else y.astype(int)
    for repeat, seed in enumerate(seeds):
        min_count = strat.value_counts().min()
        splitter = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=seed) if min_count >= n_splits else KFold(n_splits=n_splits, shuffle=True, random_state=seed)
        for fold, (train_idx, valid_idx) in enumerate(splitter.split(np.zeros(len(y)), strat)):
            for role, idxs in [("train", train_idx), ("valid", valid_idx)]:
                rows.extend({"repeat": repeat, "fold": fold, "split_role": role, "row_number": int(i), "random_seed": seed} for i in idxs)
    return pd.DataFrame(rows)


def greedy_multilabel_dev_splits(labels: pd.DataFrame, seeds: list[int], n_splits: int) -> pd.DataFrame:
    rows = []
    y = labels.fillna(0).astype(int).to_numpy()
    weights = y.sum(axis=1)
    for repeat, seed in enumerate(seeds):
        rng = np.random.default_rng(seed)
        order = np.arange(len(labels))
        rng.shuffle(order)
        order = sorted(order, key=lambda i: (-weights[i], i))
        fold_loads = np.zeros((n_splits, y.shape[1]))
        fold_ids = np.zeros(len(labels), dtype=int)
        for idx in order:
            fold = int(np.argmin(fold_loads.sum(axis=1)))
            fold_ids[idx] = fold
            fold_loads[fold] += y[idx]
        for fold in range(n_splits):
            for role, idxs in [("train", np.where(fold_ids != fold)[0]), ("valid", np.where(fold_ids == fold)[0])]:
                rows.extend({"repeat": repeat, "fold": fold, "split_role": role, "row_number": int(i), "random_seed": seed} for i in idxs)
    return pd.DataFrame(rows)
