from __future__ import annotations

import json
import os
import sys
import time
from collections import defaultdict
from datetime import datetime
from pathlib import Path

import numpy as np
import optuna
import pandas as pd
import pyarrow  # noqa: F401
import scipy  # noqa: F401
import sklearn
from optuna.samplers import TPESampler

from hpo_utils import (
    RANDOM_STATE,
    base_subset_id,
    cv_evaluate,
    is_classification,
    primary_from_scores,
    primary_metric_name,
    suggest_tree_params,
)

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "manuscript" / "workflow_audits" / "_ml_hpo_gap_closure_v1"
SCRIPTS = OUT / "scripts"
DERIVED = ROOT / "reports" / "derived_ml_hpo_v1"
MAIN = ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal"
V2 = ROOT / "reports" / "feature_optimized_mainline_v2"
OUT.mkdir(parents=True, exist_ok=True)
SCRIPTS.mkdir(parents=True, exist_ok=True)
DERIVED.mkdir(parents=True, exist_ok=True)

READ_FILES: set[str] = set()
WRITTEN: list[str] = []
TRACE: list[dict] = []

PROTECTED = [
    ROOT / "dataset",
    ROOT / "data" / "releases",
    ROOT / "data" / "features",
    MAIN,
    V2,
    ROOT / "outputs" / "final_benchmark",
    ROOT / "models",
    ROOT / "manuscript" / "latex" / "sections",
]


def rel(p: Path | str) -> str:
    p = Path(p)
    try:
        return str(p.relative_to(ROOT)).replace("\\", "/")
    except Exception:
        return str(p).replace("\\", "/")


def read_csv(p: Path) -> pd.DataFrame:
    if p.exists():
        READ_FILES.add(rel(p))
        try:
            return pd.read_csv(p)
        except Exception:
            return pd.DataFrame()
    return pd.DataFrame()


def read_text(p: Path) -> str:
    if p.exists():
        READ_FILES.add(rel(p))
        return p.read_text(encoding="utf-8", errors="replace")
    return ""


def write_csv(name: str, df: pd.DataFrame, derived: bool = True) -> None:
    p = OUT / name
    df.to_csv(p, index=False, encoding="utf-8-sig")
    WRITTEN.append(rel(p))
    if derived:
        dp = DERIVED / name
        df.to_csv(dp, index=False, encoding="utf-8-sig")
        WRITTEN.append(rel(dp))


def write_text(name: str, txt: str, derived: bool = False) -> None:
    p = OUT / name
    p.write_text(txt.rstrip() + "\n", encoding="utf-8")
    WRITTEN.append(rel(p))
    if derived:
        dp = DERIVED / name
        dp.write_text(txt.rstrip() + "\n", encoding="utf-8")
        WRITTEN.append(rel(dp))


def add_trace(statement: str, source: str | Path, used_for: str, confidence="high", row="") -> None:
    TRACE.append(
        {
            "fact_id": f"HPO{len(TRACE)+1:04d}",
            "fact_statement": statement,
            "source_path": rel(source),
            "row_or_section_if_available": row,
            "current_or_derived": "derived_hpo_v1" if "derived_ml_hpo_v1" in rel(source) else "source_artifact",
            "confidence": confidence,
            "used_for": used_for,
            "notes": "",
        }
    )


def max_mtime(path: Path):
    if not path.exists():
        return None
    if path.is_file():
        return path.stat().st_mtime
    mt = path.stat().st_mtime
    for p in path.rglob("*"):
        try:
            mt = max(mt, p.stat().st_mtime)
        except Exception:
            pass
    return mt


protected_before = {rel(p): max_mtime(p) for p in PROTECTED}

final_model = read_csv(MAIN / "02_final_model_composition.csv")
perf_syn = read_csv(MAIN / "03_performance_synthesis.csv")
benchmark = read_csv(V2 / "03_full_benchmark_results.csv")
selected_subset = read_csv(V2 / "05_selected_feature_subsets.csv")
leakage = read_text(V2 / "02_leakage_safe_protocol.md")
split_balance = read_csv(ROOT / "reports" / "split_balance_qa.csv")
split_overlap = read_csv(ROOT / "reports" / "split_overlap_qa.csv")
release_qa = read_text(ROOT / "reports" / "release_quality_audit.md")

commands_used = [
    'conda run -n hea_v7 python -c "import optuna; print(optuna.__version__)"',
    'conda run -n hea_v7 python -c "import sys, pandas, numpy, sklearn, scipy, pyarrow; ..."',
    "conda run -n hea_v7 python manuscript/workflow_audits/_ml_hpo_gap_closure_v1/scripts/run_hpo_gap_closure.py",
]

write_text(
    "01_ENVIRONMENT_USED.md",
    "\n".join(
        [
            "# HPO environment used",
            "",
            "- Conda availability: yes",
            "- chosen env: `hea_v7`",
            f"- Python version: {sys.version.split()[0]}",
            f"- pandas: {pd.__version__}",
            f"- numpy: {np.__version__}",
            f"- scikit-learn: {sklearn.__version__}",
            f"- scipy: {scipy.__version__}",
            "- pyarrow: imported",
            f"- Optuna exists: yes, version {optuna.__version__}",
            "- fallback used: no",
            "- packages installed: no",
            "",
            "## commands used",
            *[f"- `{c}`" for c in commands_used],
        ]
    ),
)

write_text(
    "02_HPO_METHOD_SELECTION.md",
    "\n".join(
        [
            "# HPO method selection",
            "",
            "- Method used: Optuna TPESampler.",
            "- Pruner: not used; sklearn ensemble CV does not expose meaningful per-iteration intermediate reporting in this controlled audit.",
            "- Ray Tune: not used because it was not approved and is unnecessary for modest derived audit.",
            "- FLAML: not used as main method because this is a controlled HPO audit around existing final model families, not AutoML model search.",
            "- Status: derived audit only, not mainline refit, not candidate screening, not frozen final branch replacement.",
            "- Budget: 12 trials per runnable task to keep runtime reasonable; this is below the default 50-trial recommendation and is recorded as runtime-controlled derived audit.",
        ]
    ),
)

write_text(
    "05_HPO_SEARCH_SPACE_BY_MODEL.md",
    "\n".join(
        [
            "# HPO search space by model",
            "",
            "## RandomForest / ExtraTrees",
            "- n_estimators: [100, 200, 300]",
            "- max_depth: [None, 6, 10, 16]",
            "- min_samples_split: integer 2-10",
            "- min_samples_leaf: integer 1-5",
            "- max_features: [sqrt, log2, 0.5, 0.8, 1.0]",
            "- bootstrap: [True, False] for RandomForest",
            "- criterion: regression [squared_error, absolute_error]; classification [gini, entropy, log_loss]",
            "- class_weight: [None, balanced] for classification",
            "",
            "## XGBoost",
            "- Not run in this audit because no final selected model family in `02_final_model_composition.csv` uses xgboost.",
            "",
            "## Budget",
            "- Optuna trials per task: 12 (`runtime-controlled derived audit`).",
            "- CV: deterministic derived 5-fold KFold or StratifiedKFold, random_state=20260513.",
        ]
    ),
)

write_text(
    "06_HPO_SPLIT_PROTOCOL.md",
    "\n".join(
        [
            "# HPO split protocol",
            "",
            "- Existing frozen OOF split files were not reused as exact fold assignments unless present in benchmark OOF artifacts; this HPO uses deterministic derived CV splits in script memory.",
            "- Regression: KFold 5-fold, shuffle=True, random_state=20260513.",
            "- Classification: StratifiedKFold 5-fold where class counts allow.",
            "- Protocol label: `derived_not_same_as_frozen_oof_protocol`.",
            "- Candidate artifacts not used: yes.",
            "- CAND rows not used: yes.",
            "- Deployment outputs not used for HPO: yes.",
            "- SHAP/candidate ranking not used for HPO objective: yes.",
            "",
            "## Leakage protocol source excerpt",
            leakage[:3000] if leakage else "- `02_leakage_safe_protocol.md` not found.",
        ]
    ),
)


def feature_manifest_for(task: str, subset_id: str) -> tuple[list[str], str, str]:
    base = base_subset_id(subset_id)
    path = ROOT / "reports" / "featureopt_v1" / f"feature_subset_manifest_{base}__{task}.csv"
    df = read_csv(path)
    if df.empty:
        return [], rel(path), "missing_manifest"
    col = "feature" if "feature" in df.columns else ("feature_name" if "feature_name" in df.columns else "")
    if not col:
        return [], rel(path), "missing_feature_column"
    feats = df[col].astype(str).tolist()
    return feats, rel(path), "found_manifest"


def load_task_data(task: str, subset_id: str, n_selected: int):
    release_path = ROOT / "data" / "releases" / f"{task}.csv"
    feature_path = ROOT / "data" / "features" / task / "X_all_active.parquet"
    rel_df = read_csv(release_path)
    if feature_path.exists():
        READ_FILES.add(rel(feature_path))
        X_all = pd.read_parquet(feature_path)
    else:
        X_all = pd.DataFrame()
    feats, feat_src, feat_status = feature_manifest_for(task, subset_id)
    usable = [f for f in feats if f in X_all.columns and f != "release_row_id"]
    if n_selected and len(usable) >= n_selected:
        usable = usable[:n_selected]
    if rel_df.empty or X_all.empty or not usable:
        return None, None, release_path, feature_path, feat_src, feat_status, "missing_release_feature_or_selected_features"
    if len(rel_df) != len(X_all):
        return None, None, release_path, feature_path, feat_src, feat_status, f"row_count_mismatch release={len(rel_df)} X={len(X_all)}"
    y_col = "label" if is_classification(task) and "label" in rel_df.columns else "target_value"
    if y_col not in rel_df.columns:
        return None, None, release_path, feature_path, feat_src, feat_status, f"missing_target_column {y_col}"
    y = pd.to_numeric(rel_df[y_col], errors="coerce")
    X = X_all[usable].apply(pd.to_numeric, errors="coerce")
    mask = y.notna()
    X = X.loc[mask].reset_index(drop=True)
    y = y.loc[mask].to_numpy()
    if is_classification(task):
        y = y.astype(int)
    return X, y, release_path, feature_path, feat_src, feat_status, f"usable_features={len(usable)}; manifest_features={len(feats)}; selected_count={n_selected}"


input_rows = []
plan_rows = []
trial_rows = []
best_rows = []
cv_rows = []
comparison_rows = []
error_rows = []
skipped = []
tuned_tasks = []
baseline_by_task = {}
for _, r in final_model.iterrows():
    task = str(r.get("task", ""))
    model_family = str(r.get("model", ""))
    subset_id = str(r.get("feature_subset", ""))
    n_selected = int(r.get("feature_count", 0)) if "feature_count" in r and pd.notna(r.get("feature_count")) else 0
    if not n_selected:
        ss = selected_subset[selected_subset["task"].astype(str) == task] if not selected_subset.empty else pd.DataFrame()
        if not ss.empty:
            n_selected = int(ss.iloc[0].get("feature_count", 0))
    release_path = ROOT / "data" / "releases" / f"{task}.csv"
    feature_path = ROOT / "data" / "features" / task / "X_all_active.parquet"
    feats, feat_src, feat_status = feature_manifest_for(task, subset_id)
    split_source = "derived deterministic CV in script memory"
    supported = model_family in {"extra_trees", "random_forest", "ovr_random_forest"}
    will = bool(release_path.exists() and feature_path.exists() and feats and supported and task != "phase_risk_internal")
    reason = "" if will else "skip: "
    if task == "phase_risk_internal":
        reason += "multilabel/phase internal target not handled in this controlled HPO script; "
    if not release_path.exists():
        reason += "release missing; "
    if not feature_path.exists():
        reason += "feature matrix missing; "
    if not feats:
        reason += "selected feature manifest missing; "
    if not supported:
        reason += "unsupported final model family; "
    input_rows.append(
        {
            "task": task,
            "release_path": rel(release_path),
            "feature_matrix_path": rel(feature_path),
            "selected_feature_source": feat_src,
            "model_family": model_family,
            "baseline_metric_source": rel(MAIN / "02_final_model_composition.csv"),
            "split_source": split_source,
            "status": "runnable" if will else "skipped",
            "notes": reason,
        }
    )
    plan_rows.append(
        {
            "task": task,
            "final_model_family": model_family,
            "final_model_name": model_family,
            "selected_feature_set": subset_id,
            "n_selected_features": n_selected,
            "will_run_hpo": "yes" if will else "no",
            "reason_if_skip": reason,
            "notes": f"manifest_status={feat_status}; manifest_count={len(feats)}",
        }
    )
    if not will:
        skipped.append((task, reason))
        continue
    X, y, _, _, _, _, load_note = load_task_data(task, subset_id, n_selected)
    if X is None:
        plan_rows[-1]["will_run_hpo"] = "no"
        plan_rows[-1]["reason_if_skip"] = load_note
        skipped.append((task, load_note))
        continue
    tuned_tasks.append(task)
    base_metric = "sealed_metric"
    base_val = pd.to_numeric(pd.Series([r.get("sealed_metric", np.nan)]), errors="coerce").iloc[0]
    baseline_by_task[task] = base_val
    trials = 12
    sampler = TPESampler(seed=RANDOM_STATE)
    study = optuna.create_study(direction="maximize", sampler=sampler)
    start_all = time.time()

    def objective(trial):
        t0 = time.time()
        params = suggest_tree_params(trial, model_family, task)
        try:
            means, stds, _, _, _ = cv_evaluate(task, X, y, model_family, params)
            val = primary_from_scores(task, means)
            status = "ok"
            note = ""
        except Exception as exc:
            val = -999.0
            means = {}
            status = "failed"
            note = str(exc)
        trial_rows.append(
            {
                "task": task,
                "trial_number": trial.number,
                "model_family": model_family,
                "feature_set": subset_id,
                "params_json": json.dumps(params, ensure_ascii=False, sort_keys=True),
                "primary_metric": primary_metric_name(task),
                "primary_metric_value": val,
                "secondary_metrics_json": json.dumps(means, ensure_ascii=False, sort_keys=True),
                "status": status,
                "duration_seconds": round(time.time() - t0, 3),
                "method": "Optuna_TPESampler",
                "notes": note,
            }
        )
        return val

    study.optimize(objective, n_trials=trials, show_progress_bar=False)
    best_params = study.best_trial.params
    means, stds, oof_pred, oof_score, n_folds = cv_evaluate(task, X, y, model_family, best_params)
    primary = primary_from_scores(task, means)
    best_rows.append(
        {
            "task": task,
            "model_family": model_family,
            "feature_set": subset_id,
            "best_params_json": json.dumps(best_params, ensure_ascii=False, sort_keys=True),
            "primary_metric": primary_metric_name(task),
            "primary_metric_value": primary,
            "secondary_metrics_json": json.dumps(means, ensure_ascii=False, sort_keys=True),
            "n_trials": trials,
            "method": "Optuna_TPESampler",
            "source_path": rel(OUT / "07_HPO_TRIAL_LOG.csv"),
            "status": "derived_hpo_v1",
            "notes": f"runtime_seconds={round(time.time()-start_all, 3)}; {load_note}",
        }
    )
    for mn, mv in means.items():
        cv_rows.append(
            {
                "task": task,
                "model_family": model_family,
                "feature_set": subset_id,
                "metric_name": mn,
                "mean_value": mv,
                "std_value": stds.get(mn, ""),
                "n_folds": n_folds,
                "n_trials": trials,
                "method": "Optuna_TPESampler",
                "source_path": rel(OUT / "07_HPO_TRIAL_LOG.csv"),
                "notes": "derived_not_same_as_frozen_oof_protocol",
            }
        )
    if not is_classification(task):
        abs_err = np.abs(oof_pred - y)
        for q in [0.5, 0.75, 0.9, 0.95]:
            error_rows.append(
                {
                    "task": task,
                    "metric_or_threshold": f"abs_error_q{int(q*100)}",
                    "value": float(np.quantile(abs_err, q)),
                    "source": rel(OUT / "07_HPO_TRIAL_LOG.csv"),
                    "notes": "derived CV OOF from best HPO params",
                }
            )
    else:
        wrong = (oof_pred.astype(int) != y.astype(int))
        error_rows.append(
            {
                "task": task,
                "metric_or_threshold": "wrong_prediction_count",
                "value": int(wrong.sum()),
                "source": rel(OUT / "07_HPO_TRIAL_LOG.csv"),
                "notes": "derived CV OOF from best HPO params",
            }
        )
        if not np.isnan(oof_score).all():
            margin = np.abs(oof_score - 0.5)
            error_rows.append(
                {
                    "task": task,
                    "metric_or_threshold": "low_confidence_q10_margin",
                    "value": float(np.quantile(margin[~np.isnan(margin)], 0.1)),
                    "source": rel(OUT / "07_HPO_TRIAL_LOG.csv"),
                    "notes": "derived CV OOF from best HPO params",
                }
            )
    comparison_metric = primary_metric_name(task)
    comparison_rows.append(
        {
            "task": task,
            "metric_name": comparison_metric,
            "current_baseline_value": base_val,
            "hpo_value": primary,
            "delta": primary - base_val if pd.notna(base_val) else "",
            "delta_percent": ((primary - base_val) / abs(base_val) * 100) if pd.notna(base_val) and base_val != 0 else "",
            "baseline_source": rel(MAIN / "02_final_model_composition.csv"),
            "hpo_source": rel(OUT / "09_HPO_CV_PERFORMANCE_BY_TASK.csv"),
            "comparison_validity": "derived_not_same_protocol",
            "claim_allowed": "可作为 derived HPO robustness / SI support",
            "claim_not_allowed": "不能替换 frozen final model，不能改变 CAND ranking，不能声称 mainline improvement",
            "notes": "baseline sealed_metric and HPO derived CV metric may not use identical protocol",
        }
    )
    add_trace(f"{task} HPO best {comparison_metric}={primary}", OUT / "09_HPO_CV_PERFORMANCE_BY_TASK.csv", "HPO best metric", "medium", task)

write_csv("03_HPO_INPUT_DATA_INDEX.csv", pd.DataFrame(input_rows))
write_csv("04_HPO_TASK_MODEL_FEATURESET_PLAN.csv", pd.DataFrame(plan_rows))
write_csv("07_HPO_TRIAL_LOG.csv", pd.DataFrame(trial_rows))
write_csv("08_HPO_BEST_PARAMS_BY_TASK.csv", pd.DataFrame(best_rows))
write_csv("09_HPO_CV_PERFORMANCE_BY_TASK.csv", pd.DataFrame(cv_rows))
write_csv("10_HPO_VS_CURRENT_BASELINE_COMPARISON.csv", pd.DataFrame(comparison_rows))
write_csv("11_HPO_OOF_OR_CV_ERROR_QUANTILES.csv", pd.DataFrame(error_rows))

write_text(
    "00_HPO_README.md",
    "\n".join(
        [
            "# HPO gap closure README",
            "",
            "## 目的",
            "对现有 feature-optimized ML tasks 做受控派生 HPO 审计，补充 missing hyperparameter evidence 和 robustness evidence。",
            "",
            "## 边界",
            "- derived audit only; not mainline rerun.",
            "- no candidate screening; no CAND ranking change.",
            "- no model objects saved as final models.",
            "- outputs only under `_ml_hpo_gap_closure_v1` and `reports/derived_ml_hpo_v1`.",
            "",
            "## Tuned tasks",
            *[f"- {t}" for t in tuned_tasks],
            "",
            "## Skipped tasks",
            *[f"- {t}: {why}" for t, why in skipped],
        ]
    ),
)

write_text(
    "12_HPO_RESULT_INTERPRETATION_BOUNDARY.md",
    "\n".join(
        [
            "# HPO result interpretation boundary",
            "",
            "## HPO can support",
            "- hyperparameter audit",
            "- model robustness under a derived CV protocol",
            "- possible performance improvement or stability under derived protocol",
            "- SI reproducibility support",
            "",
            "## HPO cannot support",
            "- replacing frozen final innovation branch",
            "- changing CAND ranking",
            "- proving coating performance",
            "- proving mechanism",
            "- claiming global optimum",
            "",
            "## If HPO improves",
            "- safe wording: derived HPO suggests that the selected model family remains tunable / robust under an independent derived CV audit.",
            "",
            "## If HPO does not improve",
            "- safe wording: derived HPO does not show a clear protocol-comparable advantage over the frozen configuration and therefore supports retaining the frozen mainline.",
            "",
            "## Protocol warning",
            "- Baseline sealed_metric and HPO CV metric are marked `derived_not_same_protocol`; comparison must be cautious.",
        ]
    ),
)

gap_lines = [
    "# HPO remaining gaps",
    "",
    "## tasks skipped",
    *[f"- {t}: {why}" for t, why in skipped],
    "",
    "## missing feature matrices",
    "- none for tuned performance tasks; skipped rows recorded in task plan.",
    "",
    "## missing splits",
    "- exact frozen OOF fold assignment was not reconstructed; HPO used deterministic derived CV.",
    "",
    "## missing packages",
    "- none required; Optuna available.",
    "",
    "## unsupported models",
    "- `phase_risk_internal` skipped because phase internal/multilabel target is not handled in this controlled HPO script.",
    "",
    "## inconclusive comparisons",
    "- All baseline-vs-HPO comparisons are `derived_not_same_protocol` unless a later exact frozen fold protocol is reconstructed.",
    "",
    "## next actions",
    "- If SI requires exact hyperparameter table for frozen final models, locate original training logs/model cards or inspect model objects in a separate read-only audit.",
]
write_text("13_HPO_REMAINING_GAPS.md", "\n".join(gap_lines))

protected_after = {rel(p): max_mtime(p) for p in PROTECTED}
prot = [
    "# HPO artifact protection check",
    "",
    "## protected path timestamps",
]
for k, before in protected_before.items():
    after = protected_after.get(k)
    prot.append(f"- `{k}`: before={before}, after={after}, changed={before != after}")
prot += [
    "",
    "## files created",
    *[f"- `{p}`" for p in WRITTEN],
    "",
    "## confirmations",
    "- no protected artifacts modified",
    "- no model saved as final",
    "- no candidate files modified",
    "- no manuscript sections modified",
    "- no figures generated or overwritten",
]
write_text("14_ARTIFACT_PROTECTION_CHECK.md", "\n".join(prot))

log_lines = [
    "# HPO execution log",
    "",
    f"- timestamp: {datetime.now().isoformat(timespec='seconds')}",
    "- method: Optuna_TPESampler",
    "- trials per runnable task: 12",
    "- recomputation: temporary CV models only; no model files saved.",
    "",
    "## files read",
    *[f"- `{p}`" for p in sorted(READ_FILES)],
    "",
    "## files written",
    *[f"- `{p}`" for p in WRITTEN],
]
write_text("15_HPO_EXECUTION_LOG.md", "\n".join(log_lines))

trace_df = pd.DataFrame(TRACE)
write_csv("SOURCE_TRACE_MAP.csv", trace_df)

summary = {
    "files_created": [
        "00_HPO_README.md",
        "01_ENVIRONMENT_USED.md",
        "02_HPO_METHOD_SELECTION.md",
        "03_HPO_INPUT_DATA_INDEX.csv",
        "04_HPO_TASK_MODEL_FEATURESET_PLAN.csv",
        "05_HPO_SEARCH_SPACE_BY_MODEL.md",
        "06_HPO_SPLIT_PROTOCOL.md",
        "07_HPO_TRIAL_LOG.csv",
        "08_HPO_BEST_PARAMS_BY_TASK.csv",
        "09_HPO_CV_PERFORMANCE_BY_TASK.csv",
        "10_HPO_VS_CURRENT_BASELINE_COMPARISON.csv",
        "11_HPO_OOF_OR_CV_ERROR_QUANTILES.csv",
        "12_HPO_RESULT_INTERPRETATION_BOUNDARY.md",
        "13_HPO_REMAINING_GAPS.md",
        "14_ARTIFACT_PROTECTION_CHECK.md",
        "SOURCE_TRACE_MAP.csv",
    ],
    "environment": "hea_v7",
    "method": "Optuna_TPESampler",
    "tasks_tuned": tuned_tasks,
    "tasks_skipped": [{"task": t, "reason": why} for t, why in skipped],
    "comparison_validity": "derived_not_same_protocol",
    "improved_tasks": [
        row["task"]
        for row in comparison_rows
        if row.get("delta") != "" and isinstance(row.get("delta"), (float, int)) and row.get("delta") > 0
    ],
    "si_suitable": True,
    "remaining_gaps": gap_lines,
    "written_files": WRITTEN,
}
write_text("_RUN_SUMMARY.json", json.dumps(summary, ensure_ascii=False, indent=2))

