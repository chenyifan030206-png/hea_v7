from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss


@dataclass
class IdentityCalibrator:
    reason: str = "identity"

    def predict(self, values):
        return np.asarray(values, dtype=float)

    def predict_proba(self, values):
        x = np.asarray(values, dtype=float)
        return np.column_stack([1.0 - x, x])


@dataclass
class PlattCalibrator:
    model: LogisticRegression

    def predict(self, values):
        x = np.asarray(values, dtype=float).reshape(-1, 1)
        return self.model.predict_proba(x)[:, 1]


@dataclass
class IsotonicCalibrator:
    model: IsotonicRegression

    def predict(self, values):
        return self.model.predict(np.asarray(values, dtype=float))


def calibration_bins(y_true, y_score, n_bins: int = 10) -> pd.DataFrame:
    df = pd.DataFrame({"y_true": y_true, "y_score": y_score}).dropna()
    if df.empty:
        return pd.DataFrame()
    df["bin"] = pd.cut(df["y_score"], bins=np.linspace(0, 1, n_bins + 1), include_lowest=True)
    out = (
        df.groupby("bin", observed=False)
        .agg(count=("y_true", "size"), mean_predicted=("y_score", "mean"), observed_rate=("y_true", "mean"))
        .reset_index()
    )
    out["bin"] = out["bin"].astype(str)
    return out


def fit_probability_calibrator(y_true, y_score):
    y = pd.Series(y_true).astype(int)
    score = pd.Series(y_score).astype(float).clip(0.0, 1.0)
    if y.nunique() < 2 or len(y) < 20 or y.sum() < 5 or (len(y) - y.sum()) < 5:
        return IdentityCalibrator("insufficient positive/negative support"), "identity", "insufficient_support"
    if len(y) >= 100 and y.sum() >= 10 and (len(y) - y.sum()) >= 10:
        model = IsotonicRegression(out_of_bounds="clip")
        model.fit(score, y)
        return IsotonicCalibrator(model), "isotonic", "ok"
    model = LogisticRegression(max_iter=1000)
    model.fit(score.to_numpy().reshape(-1, 1), y)
    return PlattCalibrator(model), "platt", "ok"


def brier_safe(y_true, y_score) -> float:
    y = pd.Series(y_true).astype(int)
    score = pd.Series(y_score).astype(float).clip(0.0, 1.0)
    if y.nunique() < 2:
        return float("nan")
    return float(brier_score_loss(y, score))
