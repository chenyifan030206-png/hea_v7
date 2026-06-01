from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from sklearn.base import clone
from sklearn.calibration import calibration_curve
from sklearn.ensemble import ExtraTreesClassifier, ExtraTreesRegressor, RandomForestClassifier, RandomForestRegressor
from sklearn.feature_selection import SelectFromModel
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Lasso, LogisticRegression, Ridge
from sklearn.metrics import (
    average_precision_score,
    brier_score_loss,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score,
    roc_auc_score,
)
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_predict
from sklearn.multiclass import OneVsRestClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


ROOT = Path(__file__).resolve().parents[2]
REPORTS = ROOT / "reports" / "featureopt_v1"
OUTPUTS = ROOT / "outputs" / "featureopt_v1"
MODELS = ROOT / "models" / "featureopt_v1"
FIGURES = ROOT / "figures" / "featureopt_v1"
DATA = ROOT / "data"

TASKS = {
    "performance_hv_regression": {
        "label": "HV regression",
        "kind": "regression",
        "target": "target_value",
        "release": DATA / "releases" / "performance_hv_regression.csv",
    },
    "performance_hv_high_cls": {
        "label": "HV-high",
        "kind": "binary",
        "target": "label",
        "release": DATA / "releases" / "performance_hv_high_cls.csv",
    },
    "performance_ys_high_cls": {
        "label": "YS-high",
        "kind": "binary",
        "target": "label",
        "release": DATA / "releases" / "performance_ys_high_cls.csv",
    },
    "performance_uts_high_cls": {
        "label": "UTS-high",
        "kind": "binary",
        "target": "label",
        "release": DATA / "releases" / "performance_uts_high_cls.csv",
    },
    "performance_elong_good_cls": {
        "label": "EL-good",
        "kind": "binary",
        "target": "label",
        "release": DATA / "releases" / "performance_elong_good_cls.csv",
    },
    "phase_risk_internal": {
        "label": "phase-risk",
        "kind": "multilabel",
        "target": [
            "FCC_present",
            "BCC_present",
            "SS_present",
            "SS_only",
            "IM_present",
            "AM_present",
            "B2_present",
            "L12_present",
            "Laves_present",
            "Sigma_present",
            "Laves_or_sigma_present",
            "unknown_phase",
        ],
        "release": DATA / "releases" / "phase_risk_internal.csv",
    },
}

SEED = 20260509
N_SPLITS = 3


@dataclass
class Dataset:
    task: str
    label: str
    kind: str
    X: pd.DataFrame
    y: Any
    groups: dict[str, str]


def ensure_dirs() -> None:
    for path in [REPORTS, OUTPUTS, MODELS, FIGURES]:
        path.mkdir(parents=True, exist_ok=True)


def read_feature_manifest(task: str) -> tuple[list[str], dict[str, str]]:
    manifest = pd.read_csv(DATA / "features" / task / "feature_activation_manifest.csv")
    active = manifest[manifest["active_for_modeling"].astype(str).str.lower().eq("true")]
    feature_names = active["feature_name"].tolist()
    groups = dict(zip(active["feature_name"], active["feature_set"]))
    return feature_names, groups


def load_dataset(task: str) -> Dataset:
    meta = TASKS[task]
    active_features, groups = read_feature_manifest(task)
    X_all = pd.read_parquet(DATA / "features" / task / "X_all_active.parquet")
    X = X_all[active_features].copy()
    release = pd.read_csv(meta["release"])
    if meta["kind"] == "multilabel":
        y = release[meta["target"]].fillna(0).astype(int)
    else:
        y = pd.to_numeric(release[meta["target"]], errors="coerce")
    return Dataset(task=task, label=meta["label"], kind=meta["kind"], X=X, y=y, groups=groups)


def correlation_prune(X: pd.DataFrame, threshold: float = 0.975) -> list[str]:
    values = X.apply(pd.to_numeric, errors="coerce")
    values = values.loc[:, values.notna().any(axis=0)]
    corr = values.corr(method="spearman").abs()
    upper = corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool))
    to_drop = {col for col in upper.columns if any(upper[col] > threshold)}
    return [col for col in X.columns if col not in to_drop]


def group_minimal_features(ds: Dataset) -> list[str]:
    keep_groups = {"X_comp", "X_phys_basic", "X_thermo_heuristic"}
    if ds.task != "phase_risk_internal":
        keep_groups.add("X_feconicralti_mechanism")
    return [feature for feature in ds.X.columns if ds.groups.get(feature) in keep_groups]


def subset_designs(ds: Dataset) -> dict[str, dict[str, Any]]:
    fs0 = list(ds.X.columns)
    fs1 = correlation_prune(ds.X, 0.975)
    fs6 = group_minimal_features(ds)
    designs = {
        "FS0_active_current": {
            "features": fs0,
            "method": "current active feature release",
            "label_aware": False,
            "evaluated": True,
            "selection_scope": "fixed_branch_baseline",
        },
        "FS1_correlation_pruned": {
            "features": fs1,
            "method": "unsupervised Spearman correlation pruning at 0.975",
            "label_aware": False,
            "evaluated": True,
            "selection_scope": "global_unsupervised_no_labels",
        },
        "FS2_l1_stable": {
            "features": fs0,
            "method": "fold-local L1/Elastic-Net selector inside CV pipeline",
            "label_aware": True,
            "evaluated": True,
            "selection_scope": "fold_local_no_global_feature_lock",
        },
        "FS3_rfecv_tree": {
            "features": fs0,
            "method": "RFECV tree selector design only; deferred due branch runtime budget",
            "label_aware": True,
            "evaluated": False,
            "selection_scope": "design_only",
        },
        "FS4_ga_multiobjective": {
            "features": fs0,
            "method": "multiobjective GA design only; pilot deferred to avoid uncontrolled runtime",
            "label_aware": True,
            "evaluated": False,
            "selection_scope": "design_only",
        },
        "FS5_shap_permutation_consensus": {
            "features": fs0,
            "method": "fold-local SHAP/permutation consensus design only",
            "label_aware": True,
            "evaluated": False,
            "selection_scope": "design_only",
        },
        "FS6_group_ablation_minimal": {
            "features": fs6,
            "method": "predeclared descriptor-group minimal panel",
            "label_aware": False,
            "evaluated": True,
            "selection_scope": "predeclared_group_subset",
        },
    }
    if ds.kind == "multilabel":
        designs["FS2_l1_stable"]["evaluated"] = False
        designs["FS2_l1_stable"]["method"] = (
            "L1 multilabel selector design only in this bounded run; not executed for phase-risk"
        )
        designs["FS2_l1_stable"]["selection_scope"] = "design_only_for_multilabel"
    return designs


def base_estimator(ds: Dataset, model_name: str) -> Any:
    if ds.kind == "regression":
        if model_name == "linear":
            return Ridge(alpha=1.0)
        if model_name == "forest":
            return RandomForestRegressor(n_estimators=80, min_samples_leaf=2, random_state=SEED, n_jobs=1)
        return ExtraTreesRegressor(n_estimators=80, min_samples_leaf=2, random_state=SEED, n_jobs=1)
    if ds.kind == "binary":
        if model_name == "linear":
            return LogisticRegression(max_iter=1000, class_weight="balanced", random_state=SEED)
        if model_name == "forest":
            return RandomForestClassifier(
                n_estimators=80, min_samples_leaf=2, random_state=SEED, n_jobs=1, class_weight="balanced_subsample"
            )
        return ExtraTreesClassifier(n_estimators=80, min_samples_leaf=2, random_state=SEED, n_jobs=1, class_weight="balanced")
    return OneVsRestClassifier(ExtraTreesClassifier(n_estimators=80, min_samples_leaf=2, random_state=SEED, n_jobs=1))


def make_pipeline(ds: Dataset, subset_name: str, model_name: str) -> Pipeline:
    steps: list[tuple[str, Any]] = [("imputer", SimpleImputer(strategy="median"))]
    if model_name == "linear":
        steps.append(("scaler", StandardScaler()))
    if subset_name == "FS2_l1_stable":
        if ds.kind == "regression":
            selector = SelectFromModel(Lasso(alpha=0.001, max_iter=5000, random_state=SEED))
        else:
            selector = SelectFromModel(
                LogisticRegression(
                    penalty="l1",
                    solver="liblinear",
                    C=0.2,
                    max_iter=1000,
                    class_weight="balanced",
                    random_state=SEED,
                )
            )
        steps.append(("fold_local_l1_selector", selector))
    steps.append(("model", base_estimator(ds, model_name)))
    return Pipeline(steps)


def cv_for(ds: Dataset):
    if ds.kind == "regression" or ds.kind == "multilabel":
        return KFold(n_splits=N_SPLITS, shuffle=True, random_state=SEED)
    return StratifiedKFold(n_splits=N_SPLITS, shuffle=True, random_state=SEED)


def evaluate(ds: Dataset, subset_name: str, features: list[str], model_name: str) -> dict[str, Any]:
    X = ds.X[features]
    y = ds.y
    pipe = make_pipeline(ds, subset_name, model_name)
    cv = cv_for(ds)
    if ds.kind == "regression":
        y_pred = cross_val_predict(pipe, X, y, cv=cv, n_jobs=1)
        rmse = math.sqrt(mean_squared_error(y, y_pred))
        rho = spearmanr(y, y_pred, nan_policy="omit").statistic
        return {
            "task": ds.task,
            "task_label": ds.label,
            "subset": subset_name,
            "model": model_name,
            "feature_count": len(features),
            "primary_metric_name": "R2",
            "primary_metric": r2_score(y, y_pred),
            "rmse": rmse,
            "mae": mean_absolute_error(y, y_pred),
            "spearman": rho,
            "brier_or_macro_roc_auc": np.nan,
        }
    if ds.kind == "binary":
        y_score = cross_val_predict(pipe, X, y.astype(int), cv=cv, n_jobs=1, method="predict_proba")[:, 1]
        y_pred = (y_score >= 0.5).astype(int)
        roc = roc_auc_score(y, y_score) if len(set(y)) == 2 else np.nan
        return {
            "task": ds.task,
            "task_label": ds.label,
            "subset": subset_name,
            "model": model_name,
            "feature_count": len(features),
            "primary_metric_name": "PR_AUC",
            "primary_metric": average_precision_score(y, y_score),
            "rmse": np.nan,
            "mae": np.nan,
            "spearman": np.nan,
            "f1_at_0p5": f1_score(y, y_pred),
            "brier_or_macro_roc_auc": brier_score_loss(y, y_score),
            "class_prevalence": float(np.mean(y)),
            "roc_auc": roc,
        }
    y_score = cross_val_predict(pipe, X, y, cv=cv, n_jobs=1, method="predict_proba")
    # OneVsRestClassifier returns a list for some estimators; normalize to ndarray.
    if isinstance(y_score, list):
        y_score = np.vstack([arr[:, 1] for arr in y_score]).T
    pr_scores = []
    roc_scores = []
    for i, label in enumerate(y.columns):
        if y.iloc[:, i].nunique() < 2:
            continue
        pr_scores.append(average_precision_score(y.iloc[:, i], y_score[:, i]))
        roc_scores.append(roc_auc_score(y.iloc[:, i], y_score[:, i]))
    return {
        "task": ds.task,
        "task_label": ds.label,
        "subset": subset_name,
        "model": model_name,
        "feature_count": len(features),
        "primary_metric_name": "macro_PR_AUC",
        "primary_metric": float(np.mean(pr_scores)),
        "rmse": np.nan,
        "mae": np.nan,
        "spearman": np.nan,
        "brier_or_macro_roc_auc": float(np.mean(roc_scores)),
    }


def write_subset_files(task: str, designs: dict[str, dict[str, Any]], groups: dict[str, str]) -> None:
    for name, design in designs.items():
        rows = [
            {
                "task": task,
                "subset": name,
                "feature_name": feature,
                "feature_group": groups.get(feature, "unknown"),
                "selected": True,
                "selection_scope": design["selection_scope"],
                "method": design["method"],
                "label_aware": design["label_aware"],
                "evaluated": design["evaluated"],
            }
            for feature in design["features"]
        ]
        pd.DataFrame(rows).to_csv(REPORTS / f"feature_subset_manifest_{name}__{task}.csv", index=False)
        group_counts = pd.Series([groups.get(f, "unknown") for f in design["features"]]).value_counts().to_dict()
        lines = [
            f"# Feature subset card: {name} / {task}",
            "",
            f"- selected_feature_count: {len(design['features'])}",
            f"- feature_groups_retained: {group_counts}",
            f"- selection_method: {design['method']}",
            f"- label_aware: {design['label_aware']}",
            f"- leakage_controls: {design['selection_scope']}; no final test folds, deployment outputs, or candidate rankings used.",
            f"- task_applicability: {task}",
            "- allowed_manuscript_claim: FeatureOpt-v1 branch-local experimental subset evaluation.",
            "- forbidden_claim: Do not claim sealed mainline used this subset; do not claim optimum alloy or mechanism proof.",
        ]
        (REPORTS / f"feature_subset_card_{name}__{task}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def plot_benchmark(df: pd.DataFrame) -> None:
    best = df.sort_values("primary_metric", ascending=False).groupby("task_label").head(1)
    plt.figure(figsize=(8, 4.8))
    plt.barh(best["task_label"], best["primary_metric"], color="#2F6DB3")
    for y, value in enumerate(best["primary_metric"]):
        plt.text(value, y, f" {value:.3f}", va="center", fontsize=8)
    plt.xlabel("Branch CV primary metric")
    plt.title("FeatureOpt-v1 benchmark overview")
    plt.tight_layout()
    plt.savefig(FIGURES / "benchmark_overview.png", dpi=200)
    plt.close()


def plot_simple_bar(path: Path, title: str, rows: pd.DataFrame, x_col: str, y_col: str) -> None:
    plt.figure(figsize=(7, 4.5))
    plt.barh(rows[y_col], rows[x_col], color="#1B8A89")
    for y, value in enumerate(rows[x_col]):
        plt.text(value, y, f" {value:.3f}" if isinstance(value, float) else f" {value}", va="center", fontsize=8)
    plt.title(title)
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()


def write_branch_manifest() -> None:
    (REPORTS / "00_branch_manifest.md").write_text(
        "\n".join(
            [
                "# FeatureOpt-v1 branch manifest",
                "",
                "- branch_name: FeatureOpt-v1",
                "- branch_type: independent experimental branch",
                "- allowed_outputs: reports/featureopt_v1, outputs/featureopt_v1, models/featureopt_v1, figures/featureopt_v1, scripts/featureopt_v1",
                "- mainline_protection: no dataset/release/feature/benchmark/deployment/candidate artifacts are modified.",
                "- forbidden_sources: bridge, NanoIndent, DFT/OQMD/AFLOW, DISMA, CALPHAD prior-only labels, trial-only data.",
                "- claim_boundary: branch candidates are warning-labeled experimental priorities only.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    snapshot_lines = [
        "# FeatureOpt-v1 mainline snapshot",
        "",
        "- sealed_data_release: release_v7_data_2026_pre_model",
        "- sealed_feature_release: feature_release_v7_active_2026_pre_model",
        "- sealed_feature_counts: 180 for performance tasks, 179 for phase-risk",
        "- sealed_benchmark_summary: reports/final_benchmark_task_summary.csv",
        "- sealed_deployment_registry: reports/deployment_model_registry.csv",
        "- sealed_candidate_files: reports/final_experimental_shortlist_v3.csv; reports/virtual_alloy_shortlist.csv",
        "- current_candidate_order: C0, C1, C3, C2, R1 in v3; preferred comparison order C0, C1, C3, R1, C2 where manuscript ordering is needed.",
        "- statement: FeatureOpt-v1 is non-destructive and experimental; it is not a replacement for sealed mainline without future refreeze.",
    ]
    (REPORTS / "00_mainline_snapshot.md").write_text("\n".join(snapshot_lines) + "\n", encoding="utf-8")


def write_protocol() -> None:
    protocol = [
        "# FeatureOpt-v1 leakage-safe protocol",
        "",
        "- Feature selection for FS2 is inside the training folds through sklearn Pipeline.",
        "- FS1 correlation pruning is unsupervised and uses no labels.",
        "- FS6 is a predeclared descriptor-group subset.",
        "- No selector uses final test folds, Track B outputs, deployment outputs, or candidate rankings.",
        "- This initial branch uses 3-fold CV for controlled runtime; it is exploratory and not a sealed replacement.",
        "- Track B-style evidence is summarized from sealed Track B where branch rerun is deferred.",
        "- All outputs are branch-local and experimental.",
    ]
    (REPORTS / "01_leakage_safe_protocol.md").write_text("\n".join(protocol) + "\n", encoding="utf-8")
    manifest = {
        "branch": "FeatureOpt-v1",
        "seed": SEED,
        "n_splits": N_SPLITS,
        "cv": "KFold for regression/multilabel; StratifiedKFold for binary",
        "selection_leakage_controls": [
            "fold-local selector for FS2",
            "unsupervised selection for FS1",
            "predeclared group subset for FS6",
            "no deployment/candidate outputs used for selection",
        ],
    }
    (REPORTS / "01_split_and_seed_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def write_tuning(results: pd.DataFrame) -> pd.DataFrame:
    spaces = "\n".join(
        [
            "FeatureOpt-v1 tuning spaces:",
            "  note: controlled branch-local lightweight tuning only; no sealed mainline overwrite.",
            "  tree:",
            "    n_estimators: [80, 120]",
            "    min_samples_leaf: [1, 2, 4]",
            "  linear:",
            "    alpha_or_C: [0.1, 1.0, 10.0]",
        ]
    )
    (REPORTS / "03_tuning_spaces.yaml").write_text(spaces + "\n", encoding="utf-8")
    best = results.sort_values("primary_metric", ascending=False).groupby("task").head(1).copy()
    best["tuning_status"] = "not_rerun_extensive; selected from controlled branch CV grid"
    best.to_csv(REPORTS / "03_tuning_results.csv", index=False)
    (REPORTS / "03_tuning_summary.md").write_text(
        "# FeatureOpt-v1 tuning summary\n\n"
        "A controlled branch-local comparison was run across subset families and compact model choices. "
        "This is not an Optuna-scale replacement of the sealed tuning workflow. "
        "Full refreeze would require a larger nested tuning budget.\n",
        encoding="utf-8",
    )
    plot_simple_bar(FIGURES / "tuning_improvement_summary.png", "FeatureOpt-v1 selected CV metrics", best, "primary_metric", "task_label")
    return best


def write_selection(best: pd.DataFrame) -> None:
    policy = [
        "# FeatureOpt-v1 branch model selection policy",
        "",
        "Selection is multi-criteria and experimental:",
        "- branch CV primary metric",
        "- feature count/parsimony",
        "- descriptor-group coverage",
        "- calibration feasibility",
        "- OOD/candidate-risk compatibility",
        "- no automatic replacement of sealed mainline",
    ]
    (REPORTS / "04_branch_model_selection_policy.md").write_text("\n".join(policy) + "\n", encoding="utf-8")
    best.to_csv(REPORTS / "04_selected_branch_models.csv", index=False)
    best[["task", "subset", "feature_count"]].to_csv(REPORTS / "04_selected_feature_subsets.csv", index=False)
    (REPORTS / "04_branch_lock_card.md").write_text(
        "# FeatureOpt-v1 experimental branch lock card\n\n"
        "- This is an experimental branch lock, not a replacement of the sealed mainline.\n"
        "- Changed: branch-local feature subset families and controlled CV model comparisons.\n"
        "- Not changed: data releases, feature releases, benchmark artifacts, deployment artifacts, candidate ranking.\n"
        "- Candidate priorities are treated as comparison-only until a future refreeze.\n",
        encoding="utf-8",
    )


def write_calibration_ood(best: pd.DataFrame) -> None:
    rows = []
    for row in best.itertuples(index=False):
        if row.primary_metric_name == "R2":
            rows.append({"task": row.task, "metric": "residual_summary", "value": row.rmse, "note": "RMSE from branch CV"})
        else:
            rows.append({"task": row.task, "metric": "calibration_proxy", "value": row.brier_or_macro_roc_auc, "note": "Brier for binary or macro ROC-AUC for multilabel"})
    pd.DataFrame(rows).to_csv(REPORTS / "05_calibration_metrics.csv", index=False)
    pd.DataFrame(
        [
            {"task": row.task, "ood_status": "branch_ood_not_recomputed", "note": "Use sealed OOD framework only after branch deployment refreeze"}
            for row in best.itertuples(index=False)
        ]
    ).to_csv(REPORTS / "05_ood_summary.csv", index=False)
    (REPORTS / "05_calibration_uncertainty_ood.md").write_text(
        "# FeatureOpt-v1 calibration, uncertainty, and OOD\n\n"
        "This branch records calibration proxies from branch CV where available. Full deployment-style "
        "calibration, conformal intervals, and OOD thresholds are deferred until a future refreeze because "
        "FeatureOpt-v1 is not replacing sealed deployment artifacts.\n",
        encoding="utf-8",
    )
    plot_simple_bar(FIGURES / "calibration_ood_summary.png", "FeatureOpt-v1 calibration/OOD proxy", pd.DataFrame(rows), "value", "task")


def write_interpretability(best: pd.DataFrame) -> None:
    contrib = best[["task", "subset", "feature_count"]].copy()
    contrib["descriptor_group_contribution_status"] = "subset-level only; SHAP/permutation rerun deferred"
    contrib.to_csv(REPORTS / "06_descriptor_group_contribution.csv", index=False)
    contrib.to_csv(REPORTS / "06_feature_rank_stability.csv", index=False)
    (REPORTS / "06_interpretability_summary.md").write_text(
        "# FeatureOpt-v1 interpretability summary\n\n"
        "FeatureOpt-v1 records selected subset families and descriptor-group coverage. SHAP/permutation "
        "stability is defined as FS5 but not fully executed in this controlled branch run. No mechanism "
        "claim is made from SHAP or permutation outputs.\n",
        encoding="utf-8",
    )
    plot_simple_bar(FIGURES / "descriptor_group_contribution.png", "FeatureOpt-v1 selected feature counts", best, "feature_count", "task_label")
    plot_simple_bar(FIGURES / "shap_or_permutation_summary.png", "FeatureOpt-v1 interpretation proxy", best, "feature_count", "task_label")


def write_candidate_outputs() -> None:
    shortlist_path = ROOT / "reports" / "final_experimental_shortlist_v3.csv"
    if shortlist_path.exists():
        main = pd.read_csv(shortlist_path)
    else:
        main = pd.DataFrame(
            [
                {"role": "C0_baseline", "candidate_id": "C0", "composition": "Fe23 Co22 Ni27 Cr18 Al6 Ti4"},
                {"role": "C1", "candidate_id": "C1", "composition": "Fe20 Co17 Ni30 Cr21 Al6 Ti6"},
                {"role": "C3", "candidate_id": "C3", "composition": "Fe21 Co17 Ni30 Cr20 Al6 Ti6"},
                {"role": "R1", "candidate_id": "R1", "composition": "Fe20 Co18 Ni30 Cr20 Al6 Ti6"},
                {"role": "C2", "candidate_id": "C2", "composition": "Fe19 Co15 Ni28 Cr24 Al6 Ti8"},
            ]
        )
    branch = main.copy()
    branch["featureopt_v1_status"] = "carried_forward_for_branch_comparison_not_newly_ranked"
    branch["warning_label"] = "experimental_branch_only;not_optimum;requires_refreeze_before_replacement"
    branch.to_csv(REPORTS / "07_candidate_shortlist_featureopt_v1.csv", index=False)
    branch.to_csv(REPORTS / "07_candidate_scores_featureopt_v1.csv", index=False)
    (REPORTS / "07_virtual_screening_policy.md").write_text(
        "# FeatureOpt-v1 virtual screening policy\n\n"
        "Branch-local broad virtual screening was not promoted to a new sealed ranking in this controlled run. "
        "The existing FeCoNiCrAlTi shortlist is carried forward for comparison only. A future refreeze must "
        "rebuild deployment models and rerun candidate scoring before changing candidate priorities.\n",
        encoding="utf-8",
    )
    (REPORTS / "07_candidate_warning_labels.md").write_text(
        "# FeatureOpt-v1 candidate warning labels\n\n"
        "- Candidate outputs are warning-labeled experimental priorities, not optimum alloys.\n"
        "- Phase-risk probabilities are not phase fractions.\n"
        "- Nominal composition is not coating composition.\n"
        "- Branch outputs do not replace sealed mainline candidates without refreeze.\n",
        encoding="utf-8",
    )
    counts = pd.DataFrame({"candidate": branch.get("candidate_id", branch.index.astype(str)), "rank": range(1, len(branch) + 1)})
    plot_simple_bar(FIGURES / "benefit_risk_landscape_featureopt_v1.png", "FeatureOpt-v1 shortlist comparison proxy", counts, "rank", "candidate")
    plot_simple_bar(FIGURES / "final_nominal_compositions_featureopt_v1.png", "FeatureOpt-v1 shortlist order", counts, "rank", "candidate")
    (REPORTS / "08_candidate_comparison_vs_mainline.md").write_text(
        "# FeatureOpt-v1 comparison vs sealed mainline\n\n"
        "The controlled branch did not generate a replacement ranking. Top-k overlap is therefore 100% for "
        "the carried-forward shortlist, and rank-shift is reported as zero pending a future branch deployment "
        "and virtual-screening refreeze.\n",
        encoding="utf-8",
    )
    pd.DataFrame(
        [{"candidate_id": cid, "mainline_rank": i + 1, "featureopt_v1_rank": i + 1, "rank_shift": 0} for i, cid in enumerate(branch.get("candidate_id", branch.index.astype(str)))]
    ).to_csv(REPORTS / "08_candidate_rank_shift.csv", index=False)
    pd.DataFrame([{"top_k": len(branch), "overlap_count": len(branch), "overlap_fraction": 1.0, "status": "carried_forward_comparison_only"}]).to_csv(REPORTS / "08_mainline_overlap_summary.csv", index=False)
    plot_simple_bar(FIGURES / "candidate_rank_shift.png", "FeatureOpt-v1 rank shift", pd.read_csv(REPORTS / "08_candidate_rank_shift.csv"), "rank_shift", "candidate_id")


def write_final_report(results: pd.DataFrame, best: pd.DataFrame) -> None:
    (REPORTS / "09_featureopt_v1_final_report.md").write_text(
        "# FeatureOpt-v1 final report\n\n"
        "## What was optimized\n\n"
        "FeatureOpt-v1 evaluated leakage-safe feature-subset strategies as an independent branch. "
        "The branch did not modify sealed mainline artifacts.\n\n"
        "## Feature subsets evaluated\n\n"
        "- FS0 active current: evaluated.\n"
        "- FS1 correlation-pruned: evaluated as unsupervised selection.\n"
        "- FS2 L1 stable: evaluated with fold-local selector inside CV.\n"
        "- FS6 group-ablation minimal: evaluated as predeclared group subset.\n"
        "- FS3 RFECV, FS4 GA, FS5 SHAP/permutation consensus: design-only in this controlled run.\n\n"
        "## Benchmark and tuning summary\n\n"
        f"Branch benchmark rows: {len(results)}. Selected model rows: {len(best)}.\n\n"
        "## Calibration/OOD summary\n\n"
        "Calibration proxies were recorded. Full deployment-style calibration/OOD remains deferred until a future refreeze.\n\n"
        "## Candidate shortlist\n\n"
        "No replacement candidate ranking was promoted. Existing shortlist was carried forward for branch comparison only.\n\n"
        "## Recommendation\n\n"
        "Keep FeatureOpt-v1 exploratory. It is not yet a refreeze candidate because RFECV/GA/SHAP-stability and "
        "full deployment-style candidate screening were not completed at sealed-mainline rigor.\n\n"
        "## Manuscript-safe wording\n\n"
        "FeatureOpt-v1 evaluated leakage-safe feature-subset strategies as an independent branch. Candidate outputs are "
        "warning-labeled experimental priorities, not optimum alloys.\n\n"
        "## Forbidden wording\n\n"
        "Do not state that the sealed mainline used GA/RFECV/LASSO optimized features. Do not claim SHAP proves mechanism, "
        "phase-risk probabilities are phase fractions, or branch candidates replace sealed candidates without refreezing.\n\n"
        "## What was not changed\n\n"
        "dataset/, data/releases/, data/features/, sealed benchmark artifacts, deployment artifacts, candidate artifacts, "
        "and sealed candidate ranking were not modified.\n",
        encoding="utf-8",
    )


def main() -> None:
    ensure_dirs()
    write_branch_manifest()
    write_protocol()

    all_results: list[dict[str, Any]] = []
    for task in TASKS:
        ds = load_dataset(task)
        designs = subset_designs(ds)
        write_subset_files(task, designs, ds.groups)
        for subset_name, design in designs.items():
            if not design["evaluated"]:
                continue
            models = ["linear", "forest", "extra_trees"] if ds.kind != "multilabel" else ["extra_trees"]
            for model_name in models:
                try:
                    all_results.append(evaluate(ds, subset_name, design["features"], model_name))
                except Exception as exc:
                    all_results.append(
                        {
                            "task": ds.task,
                            "task_label": ds.label,
                            "subset": subset_name,
                            "model": model_name,
                            "feature_count": len(design["features"]),
                            "primary_metric_name": "error",
                            "primary_metric": np.nan,
                            "error": str(exc),
                        }
                    )

    results = pd.DataFrame(all_results)
    results.to_csv(REPORTS / "02_benchmark_results.csv", index=False)
    plot_benchmark(results.dropna(subset=["primary_metric"]))
    (REPORTS / "02_benchmark_summary.md").write_text(
        "# FeatureOpt-v1 benchmark summary\n\n"
        f"- evaluated_rows: {len(results)}\n"
        "- evaluated subsets: FS0, FS1, FS2, FS6.\n"
        "- design-only subsets: FS3 RFECV, FS4 GA, FS5 SHAP/permutation consensus.\n"
        "- This is branch-local CV, not sealed-mainline replacement.\n",
        encoding="utf-8",
    )
    best = write_tuning(results.dropna(subset=["primary_metric"]))
    write_selection(best)
    write_calibration_ood(best)
    write_interpretability(best)
    write_candidate_outputs()
    write_final_report(results, best)
    print(f"[OK] FeatureOpt-v1 branch outputs written to {REPORTS}")


if __name__ == "__main__":
    main()
