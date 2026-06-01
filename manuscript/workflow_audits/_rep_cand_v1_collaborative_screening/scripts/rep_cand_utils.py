from __future__ import annotations

from collections import defaultdict

import numpy as np
import pandas as pd


def robust_percentile_high(values: pd.Series) -> pd.Series:
    s = pd.Series(values, dtype=float)
    return s.rank(method="average", pct=True).fillna(0.0)


def robust_percentile_low(values: pd.Series) -> pd.Series:
    return 1.0 - robust_percentile_high(values)


def minmax(values: pd.Series) -> pd.Series:
    s = pd.Series(values, dtype=float)
    lo, hi = s.min(), s.max()
    if not np.isfinite(lo) or not np.isfinite(hi) or hi == lo:
        return pd.Series(np.zeros(len(s)), index=s.index)
    return (s - lo) / (hi - lo)


def spearman_pairs(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    corr = df[cols].corr(method="spearman")
    rows = []
    for i, a in enumerate(cols):
        for b in cols[i + 1 :]:
            rho = corr.loc[a, b]
            decision = "group_if_same_role" if pd.notna(rho) and abs(rho) > 0.85 else "keep_separate"
            rows.append(
                {
                    "signal_a": a,
                    "signal_b": b,
                    "spearman_rho": rho,
                    "grouping_decision": decision,
                    "reason": "abs(rho)>0.85" if decision == "group_if_same_role" else "correlation below grouping threshold or cross-role signal",
                }
            )
    return pd.DataFrame(rows)


class SparseFenwick2D:
    """Prefix max Fenwick tree over compressed rank coordinates."""

    def __init__(self, n_x: int, n_y: int):
        self.n_x = n_x
        self.n_y = n_y
        self.tree: dict[int, dict[int, int]] = defaultdict(dict)

    def update(self, x: int, y: int, value: int) -> None:
        xi = x
        while xi <= self.n_x:
            row = self.tree[xi]
            yi = y
            while yi <= self.n_y:
                old = row.get(yi)
                if old is None or value > old:
                    row[yi] = value
                yi += yi & -yi
            xi += xi & -xi

    def query(self, x: int, y: int) -> int | None:
        best = None
        xi = x
        while xi > 0:
            row = self.tree.get(xi, {})
            yi = y
            while yi > 0:
                val = row.get(yi)
                if val is not None and (best is None or val > best):
                    best = val
                yi -= yi & -yi
            xi -= xi & -xi
        return best


def _descending_ranks(values: np.ndarray) -> np.ndarray:
    unique = np.unique(values)
    unique_sorted = np.sort(unique)[::-1]
    mapper = {v: i + 1 for i, v in enumerate(unique_sorted)}
    return np.array([mapper[v] for v in values], dtype=np.int32)


def first_front_mask(objectives: np.ndarray) -> np.ndarray:
    """Exact nondominated mask for maximization in four dimensions.

    Uses sorting by the first objective and sparse 2D Fenwick prefix queries over
    the second/third objectives storing best fourth-objective rank.
    """

    n = objectives.shape[0]
    ranks = np.column_stack([_descending_ranks(objectives[:, i]) for i in range(objectives.shape[1])])
    order = np.lexsort((ranks[:, 3], ranks[:, 2], ranks[:, 1], ranks[:, 0]))
    tree = SparseFenwick2D(int(ranks[:, 1].max()), int(ranks[:, 2].max()))
    dominated = np.zeros(n, dtype=bool)
    # Lower rank is better; store -rank4, so higher stored value means better or equal rank4.
    for idx in order:
        r1, r2, r3, r4 = ranks[idx]
        best_neg_r4 = tree.query(int(r2), int(r3))
        if best_neg_r4 is not None and best_neg_r4 >= -int(r4):
            dominated[idx] = True
        tree.update(int(r2), int(r3), -int(r4))
    return ~dominated


def assign_first_k_fronts(df: pd.DataFrame, objective_cols: list[str], k: int = 3) -> pd.Series:
    ranks = pd.Series(np.full(len(df), k, dtype=int), index=df.index)
    remaining = df.index.to_numpy()
    for front in range(k):
        if len(remaining) == 0:
            break
        obj = df.loc[remaining, objective_cols].to_numpy(dtype=float)
        mask = first_front_mask(obj)
        front_idx = remaining[mask]
        ranks.loc[front_idx] = front
        remaining = remaining[~mask]
    return ranks


def composition_l1(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.abs(a - b).sum())


def nominal_string(row: pd.Series) -> str:
    vals = {el: int(round(float(row[el]))) for el in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]}
    return f"Fe{vals['Fe']}Co{vals['Co']}Ni{vals['Ni']}Cr{vals['Cr']}Al{vals['Al']}Ti{vals['Ti']}"
