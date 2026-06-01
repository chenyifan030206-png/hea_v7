from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.model_selection import KFold, StratifiedKFold

from hea_v7.contracts import DATA, REPORTS, ensure_output_dirs, load_yaml
from hea_v7.io import write_markdown
from hea_v7.phase_labels import PHASE_LABELS


PERFORMANCE_TASK_FILES = {
    "performance_hv_regression": "performance_hv_regression.csv",
    "performance_hv_high_cls": "performance_hv_high_cls.csv",
    "performance_ys_high_cls": "performance_ys_high_cls.csv",
    "performance_uts_high_cls": "performance_uts_high_cls.csv",
    "performance_elong_good_cls": "performance_elong_good_cls.csv",
}


def plan_all_splits() -> dict[str, Any]:
    ensure_output_dirs()
    cfg = load_yaml(Path("configs") / "split_protocols.yaml")
    perf_dir = DATA / "splits" / "rcv_lb_2026" / "performance"
    phase_dir = DATA / "splits" / "rcv_lb_2026" / "phase"
    planned: dict[str, int] = {}

    for task, file_name in PERFORMANCE_TASK_FILES.items():
        df = pd.read_csv(DATA / "releases" / file_name)
        is_regression = task.endswith("_regression")
        section = cfg["performance_regression"] if is_regression else cfg["performance_classification"]
        split_df = performance_splits(df, task, section, is_regression)
        split_df.to_parquet(perf_dir / f"{task}.parquet", index=False)
        planned[task] = len(split_df)

    phase = pd.read_csv(DATA / "releases" / "phase_risk_internal.csv")
    phase_split = phase_splits(phase, "phase_risk_internal", cfg["phase_multilabel"])
    phase_split.to_parquet(phase_dir / "phase_risk_internal.parquet", index=False)
    planned["phase_risk_internal"] = len(phase_split)

    write_markdown(
        REPORTS / "split_plan_rcv_lb_2026.md",
        "Split plan RCV-LB-2026",
        [
            "- Protocol: Repeated Cross-Validated Literature Benchmark 2026.",
            "- Interpretation: interpolation benchmark.",
            "- No model predictions are created.",
            "- Performance regression: 10 folds x 50 repeats, stratified by target quantile bins.",
            "- Performance classification: 10 folds x 50 repeats, stratified by predeclared labels.",
            "- Phase multilabel: 5 folds x 20 repeats, deterministic greedy multilabel stratification.",
            "- Stress-test plans documented: DOI GroupKFold, alloy-family GroupKFold, source-held-out phase split.",
            "",
            "Planned split-row counts:",
            *[f"- {task}: {count}" for task, count in planned.items()],
        ],
    )
    return {"tasks": planned}


def performance_splits(
    df: pd.DataFrame, task: str, section: dict[str, Any], is_regression: bool
) -> pd.DataFrame:
    n_splits = int(section["n_splits"])
    seeds = list(range(int(section["seed_start"]), int(section["seed_stop_inclusive"]) + 1))
    y = make_regression_bins(df["target_value"], n_splits) if is_regression else df["label"].astype(int)
    rows: list[pd.DataFrame] = []
    for repeat, seed in enumerate(seeds):
        splitter = safe_stratified_splitter(y, n_splits, seed)
        for fold, (train_idx, test_idx) in enumerate(splitter.split(np.zeros(len(df)), y)):
            rows.append(split_rows(df, task, repeat, fold, "train", train_idx, seed))
            rows.append(split_rows(df, task, repeat, fold, "test", test_idx, seed))
    return pd.concat(rows, ignore_index=True)


def make_regression_bins(target: pd.Series, n_splits: int) -> pd.Series:
    bins = min(10, max(2, len(target) // max(n_splits, 1)))
    labels = pd.qcut(target.rank(method="first"), q=bins, labels=False, duplicates="drop")
    return labels.astype(int)


def safe_stratified_splitter(y: pd.Series, n_splits: int, seed: int):
    counts = Counter(y.tolist())
    min_count = min(counts.values()) if counts else 0
    if min_count >= n_splits and len(counts) > 1:
        return StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=seed)
    return KFold(n_splits=min(n_splits, len(y)), shuffle=True, random_state=seed)


def split_rows(
    df: pd.DataFrame,
    task: str,
    repeat: int,
    fold: int,
    split_role: str,
    indices,
    seed: int,
) -> pd.DataFrame:
    part = df.iloc[list(indices)]
    return pd.DataFrame(
        {
            "task": task,
            "repeat": repeat,
            "fold": fold,
            "split_role": split_role,
            "row_id": part["row_id"].to_numpy(),
            "source_dataset": part["source_dataset"].to_numpy(),
            "random_seed": seed,
        }
    )


def phase_splits(df: pd.DataFrame, task: str, section: dict[str, Any]) -> pd.DataFrame:
    n_splits = int(section["n_splits"])
    seeds = list(range(int(section["seed_start"]), int(section["seed_stop_inclusive"]) + 1))
    rows: list[pd.DataFrame] = []
    label_frame = df[[label for label in PHASE_LABELS if label in df.columns]].fillna(0).astype(int)
    for repeat, seed in enumerate(seeds):
        fold_ids = greedy_multilabel_folds(label_frame, n_splits, seed)
        for fold in range(n_splits):
            test_idx = np.flatnonzero(fold_ids == fold)
            train_idx = np.flatnonzero(fold_ids != fold)
            rows.append(split_rows(df, task, repeat, fold, "train", train_idx, seed))
            rows.append(split_rows(df, task, repeat, fold, "test", test_idx, seed))
    return pd.concat(rows, ignore_index=True)


def greedy_multilabel_folds(labels: pd.DataFrame, n_splits: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    order = np.arange(len(labels))
    weights = labels.sum(axis=1).to_numpy()
    rng.shuffle(order)
    order = sorted(order, key=lambda idx: (-weights[idx], idx))
    fold_loads = np.zeros((n_splits, labels.shape[1]), dtype=float)
    fold_sizes = np.zeros(n_splits, dtype=int)
    assignments = np.zeros(len(labels), dtype=int)
    values = labels.to_numpy(dtype=float)
    for idx in order:
        scores = fold_loads.sum(axis=1) + fold_sizes / max(1, len(labels))
        fold = int(np.argmin(scores))
        assignments[idx] = fold
        fold_loads[fold] += values[idx]
        fold_sizes[fold] += 1
    return assignments
