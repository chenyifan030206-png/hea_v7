from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.impute import SimpleImputer
from sklearn.neighbors import NearestNeighbors
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import RobustScaler


@dataclass
class OODReference:
    task: str
    feature_columns: list[str]
    pipeline: Pipeline
    neighbor_index: NearestNeighbors
    thresholds: dict[str, float]
    element_set_union: list[str]
    element_set_signatures: list[str]
    feature_ranges: dict[str, dict[str, float]]
    pca_enabled: bool
    notes: str

    def transform(self, frame: pd.DataFrame) -> np.ndarray:
        return self.pipeline.transform(frame[self.feature_columns])

    def score(self, frame: pd.DataFrame) -> pd.DataFrame:
        z = self.transform(frame)
        distances, _ = self.neighbor_index.kneighbors(z, n_neighbors=1)
        knn = distances[:, 0]
        mahal = np.sqrt(np.sum(z**2, axis=1))
        return pd.DataFrame(
            {
                "knn_distance": knn,
                "pca_mahalanobis": mahal,
                "ood_level": [ood_level(v, self.thresholds) for v in knn],
            }
        )


def fit_ood_reference(task: str, x: pd.DataFrame, release: pd.DataFrame, feature_columns: list[str]) -> tuple[OODReference, dict[str, float]]:
    n_features = len(feature_columns)
    n_components = min(30, n_features, max(1, len(x) - 1))
    pipe = Pipeline(
        [
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", RobustScaler()),
            ("pca", PCA(n_components=n_components, random_state=7000)),
        ]
    )
    transformed = pipe.fit_transform(x[feature_columns])
    pca = pipe.named_steps["pca"]
    explained = float(np.sum(pca.explained_variance_ratio_))
    if explained < 0.95 and n_components < min(n_features, len(x) - 1):
        n_components = min(n_features, len(x) - 1, max(n_components, int(np.searchsorted(np.cumsum(pca.explained_variance_ratio_), 0.95) + 1)))
        pipe = Pipeline(
            [
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", RobustScaler()),
                ("pca", PCA(n_components=n_components, random_state=7000)),
            ]
        )
        transformed = pipe.fit_transform(x[feature_columns])
        pca = pipe.named_steps["pca"]
        explained = float(np.sum(pca.explained_variance_ratio_))
    n_neighbors = 2 if len(x) > 1 else 1
    nn = NearestNeighbors(n_neighbors=n_neighbors)
    nn.fit(transformed)
    distances, _ = nn.kneighbors(transformed)
    loo_knn = distances[:, 1] if n_neighbors > 1 else distances[:, 0]
    mahal = np.sqrt(np.sum(transformed**2, axis=1))
    thresholds = {
        "knn_distance_q50": float(np.quantile(loo_knn, 0.50)),
        "knn_distance_q90": float(np.quantile(loo_knn, 0.90)),
        "knn_distance_q95": float(np.quantile(loo_knn, 0.95)),
        "knn_distance_q99": float(np.quantile(loo_knn, 0.99)),
        "pca_mahalanobis_q90": float(np.quantile(mahal, 0.90)),
        "pca_mahalanobis_q95": float(np.quantile(mahal, 0.95)),
        "pca_mahalanobis_q99": float(np.quantile(mahal, 0.99)),
    }
    full_nn = NearestNeighbors(n_neighbors=1)
    full_nn.fit(transformed)
    element_sets = sorted(set(release.get("element_set_signature", pd.Series(dtype=str)).dropna().astype(str)))
    element_union = sorted({part for sig in element_sets for part in sig.split("-") if part})
    ranges = {
        col: {
            "min": float(pd.to_numeric(x[col], errors="coerce").min()),
            "max": float(pd.to_numeric(x[col], errors="coerce").max()),
            "q01": float(pd.to_numeric(x[col], errors="coerce").quantile(0.01)),
            "q99": float(pd.to_numeric(x[col], errors="coerce").quantile(0.99)),
        }
        for col in feature_columns
    }
    ref = OODReference(
        task=task,
        feature_columns=feature_columns,
        pipeline=pipe,
        neighbor_index=full_nn,
        thresholds=thresholds,
        element_set_union=element_union,
        element_set_signatures=element_sets,
        feature_ranges=ranges,
        pca_enabled=True,
        notes="PCA-RobustScaler-kNN OOD reference fitted on active deployment features.",
    )
    summary = {
        "n_pca_components": int(n_components),
        "explained_variance_ratio_sum": explained,
        **thresholds,
        "element_set_count": int(len(element_sets)),
    }
    return ref, summary


def ood_level(knn_distance: float, thresholds: dict[str, float]) -> str:
    if knn_distance <= thresholds["knn_distance_q90"]:
        return "in_domain"
    if knn_distance <= thresholds["knn_distance_q95"]:
        return "near_domain"
    if knn_distance <= thresholds["knn_distance_q99"]:
        return "out_of_domain"
    return "extreme_ood"
