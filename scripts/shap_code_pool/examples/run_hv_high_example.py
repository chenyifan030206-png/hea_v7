"""
HEA_v7 HV-high example — reproduce final advanced intrinsic SHAP panel.

Usage:
    python -m scripts.shap_code_pool.examples.run_hv_high_example

This script loads the frozen HV-high model, computes intrinsic-only SHAP,
and generates the main-text 2x2 composite figure.

Safety: No retraining. No HPO. Frozen model READ-ONLY.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))

from scripts.shap_code_pool.config import load_config, resolve_paths, get_task_id
from scripts.shap_code_pool.io_utils import ensure_dir
from scripts.shap_code_pool.model_utils import load_frozen_pipeline, get_estimator_from_pipeline, predict_model_score
from scripts.shap_code_pool.shap_compute import compute_tree_shap, get_positive_class_shap, sample_explanation_rows
from scripts.shap_code_pool.feature_labels import apply_feature_labels
from scripts.shap_code_pool.feature_filtering import filter_intrinsic, audit_feature_filtering
from scripts.shap_code_pool.plotting_style import apply_matplotlib_style
from scripts.shap_code_pool.plot_composite import plot_maintext_2x2_version
from scripts.shap_code_pool import io_utils
import pandas as pd, numpy as np

def main():
    apply_matplotlib_style()
    config_path = os.path.join(os.path.dirname(__file__), "hea_v7_hv_high_config.yaml")
    cfg = load_config(config_path)
    cfg = resolve_paths(cfg)
    cfg["task_id"] = get_task_id(cfg)

    print(f"=== HEA_v7 HV-high SHAP Example ===")
    print(f"  Task: {cfg['task_name']} ({cfg['task_id']})")
    print(f"  Model: {cfg['model_path']}")

    # 1. Load frozen model
    pipe, bundle = load_frozen_pipeline(cfg["model_path"])
    model = get_estimator_from_pipeline(pipe)
    features_all = bundle.get("features", [])
    print(f"  Pipeline loaded. Features in bundle: {len(features_all)}")

    # 2. Load data
    X_full = pd.read_parquet(cfg["X_data_path"])
    if features_all:
        X_full = X_full[[f for f in features_all if f in X_full.columns]]
    print(f"  X shape: {X_full.shape}")

    # 3. Preprocess
    def preprocess(X):
        if hasattr(pipe, "named_steps") and "impute" in pipe.named_steps:
            return pipe.named_steps["impute"].transform(X)
        return X.values

    X_exp = sample_explanation_rows(X_full, n=cfg["n_explain_samples"], random_state=cfg["random_state"])
    Xp = preprocess(X_exp)
    proba = predict_model_score(model, Xp)

    # 4. Compute SHAP
    raw_shap = compute_tree_shap(model, Xp, task_type="classification")
    sv = get_positive_class_shap(raw_shap)
    print(f"  SHAP shape: {sv.shape}")

    # 5. Feature filtering
    feature_names = list(X_exp.columns)
    audit_feature_filtering(feature_names)
    sv_int, X_int, fn_int, groups_int, n_excl = filter_intrinsic(sv, X_exp, feature_names)
    print(f"  Intrinsic features: {len(fn_int)} (excluded: {n_excl})")

    # 6. Labels
    labels = apply_feature_labels(fn_int)

    # 7. Assemble data dict
    data = {"sv": sv_int, "X": X_int, "fn": fn_int, "proba": proba}

    # 8. Generate figure
    ensure_dir(cfg["output_dir"])
    output_stem = os.path.join(cfg["output_dir"], "shap_HV_high_intrinsic_panel_example")
    plot_maintext_2x2_version(data, labels, output_stem, cfg)
    print(f"\n=== Done. Output: {output_stem} ===")

if __name__ == "__main__":
    main()
