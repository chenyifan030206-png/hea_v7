from __future__ import annotations

import numpy as np


def predictive_entropy(probability):
    p = np.asarray(probability, dtype=float)
    p = np.clip(p, 1e-12, 1 - 1e-12)
    return -(p * np.log(p) + (1 - p) * np.log(1 - p))


def coefficient_of_variation_safe(mean, std):
    mean = np.asarray(mean, dtype=float)
    std = np.asarray(std, dtype=float)
    return np.divide(std, np.abs(mean), out=np.full_like(std, np.nan), where=np.abs(mean) > 1e-12)


def ensemble_summary(predictions: np.ndarray, task_type: str) -> dict[str, np.ndarray]:
    arr = np.asarray(predictions, dtype=float)
    mean = np.nanmean(arr, axis=0)
    std = np.nanstd(arr, axis=0)
    if task_type == "regression":
        return {
            "ensemble_mean": mean,
            "ensemble_std": std,
            "coefficient_of_variation_safe": coefficient_of_variation_safe(mean, std),
        }
    return {
        "probability_mean": mean,
        "probability_std": std,
        "predictive_entropy": predictive_entropy(mean),
    }
