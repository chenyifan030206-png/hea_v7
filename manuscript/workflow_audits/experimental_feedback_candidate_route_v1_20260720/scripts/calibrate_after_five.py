"""Readiness-gated transparent calibration for five completed candidates.

This script intentionally refuses to fit unless exactly five complete,
candidate-level rows are supplied. It never writes into the model directory.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("candidate_table", type=Path)
    parser.add_argument("--prior-column", required=True)
    parser.add_argument("--experimental-column", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    data = pd.read_csv(args.candidate_table)
    complete = data.dropna(subset=[args.prior_column, args.experimental_column]).copy()
    if len(complete) != 5 or complete["candidate_id"].nunique() != 5:
        raise SystemExit("READINESS_BLOCKED: exactly five complete candidate-level rows are required")
    x = complete[args.prior_column].to_numpy(float)
    y = complete[args.experimental_column].to_numpy(float)
    slope, intercept = np.polyfit(x, y, 1)
    loo_errors = []
    for index in range(5):
        keep = np.arange(5) != index
        loo_slope, loo_intercept = np.polyfit(x[keep], y[keep], 1)
        loo_errors.append(y[index] - (loo_slope * x[index] + loo_intercept))
    status = "NUMERICAL_CALIBRATION_ALLOWED" if slope > 0 and np.std(loo_errors, ddof=1) <= np.std(y, ddof=1) else "FALLBACK_TO_RANK_ACQUISITION"
    pd.DataFrame([{
        "prior_column": args.prior_column,
        "experimental_column": args.experimental_column,
        "n_candidates": 5,
        "slope": slope,
        "intercept": intercept,
        "loo_rmse": float(np.sqrt(np.mean(np.square(loo_errors)))),
        "decision": status,
        "claim_boundary": "candidate-level calibration only; no global accuracy claim",
    }]).to_csv(args.output, index=False)


if __name__ == "__main__":
    main()
