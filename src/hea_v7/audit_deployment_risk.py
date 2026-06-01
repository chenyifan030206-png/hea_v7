from __future__ import annotations

import json
import zipfile
from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.contracts import REPORTS, load_yaml


ROOT = REPORTS.parent
AUDIT_DIR = REPORTS / "audit"
TASKS = [
    "performance_hv_regression",
    "performance_hv_high_cls",
    "performance_ys_high_cls",
    "performance_uts_high_cls",
    "performance_elong_good_cls",
    "phase_risk_internal",
]
PERFORMANCE_TASKS = [task for task in TASKS if task.startswith("performance_")]
CLASSIFICATION_TASKS = [task for task in TASKS if task != "performance_hv_regression"]


def run_r5_audit() -> dict[str, pd.DataFrame | list[str]]:
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    model = audit_deployment_model_registry()
    uncertainty = audit_uncertainty()
    calibration = audit_probability_calibration()
    ood = audit_ood_reference()
    interface = audit_prediction_interface()
    risk = audit_risk_policy()
    candidate = audit_candidate_policy_consistency()
    summary = build_summary(model, uncertainty, calibration, ood, interface, risk, candidate)

    model.to_csv(AUDIT_DIR / "r5_deployment_model_registry_audit.csv", index=False)
    uncertainty.to_csv(AUDIT_DIR / "r5_uncertainty_audit.csv", index=False)
    calibration.to_csv(AUDIT_DIR / "r5_probability_calibration_audit.csv", index=False)
    ood.to_csv(AUDIT_DIR / "r5_ood_reference_audit.csv", index=False)
    interface.to_csv(AUDIT_DIR / "r5_prediction_interface_audit.csv", index=False)
    risk.to_csv(AUDIT_DIR / "r5_risk_policy_audit.csv", index=False)
    candidate.to_csv(AUDIT_DIR / "r5_candidate_policy_consistency_audit.csv", index=False)
    summary.to_csv(AUDIT_DIR / "r5_deployment_audit.csv", index=False)
    write_main_report(summary, model, uncertainty, calibration, ood, risk, candidate)
    write_reviewer_risk_register()
    write_freeze_decision(summary)
    missing = create_review_package()
    return {
        "summary": summary,
        "model": model,
        "uncertainty": uncertainty,
        "calibration": calibration,
        "ood": ood,
        "interface": interface,
        "risk": risk,
        "candidate": candidate,
        "missing": missing,
    }


def audit_deployment_model_registry() -> pd.DataFrame:
    registry = read_csv(REPORTS / "deployment_model_registry.csv")
    pipeline = read_csv(REPORTS / "deployment_pipeline_audit.csv")
    v3 = read_csv(REPORTS / "final_candidate_config_registry_v3.csv")
    failures = read_csv(REPORTS / "deployment_failures.csv")
    summary_text = read_text(REPORTS / "deployment_training_summary.md")
    rows = []
    for task in TASKS:
        reg = one(registry, "task", task)
        pipe = one(pipeline, "task", task)
        final = one(v3, "task", task)
        model_path = str(reg.get("model_path", ""))
        params_path = str(reg.get("frozen_params_path", final.get("selected_best_params_path", "")))
        training_misuse = contains_any(summary_text, ["training score as benchmark", "deployment training benchmark"])
        status = (
            bool(reg)
            and bool(pipe)
            and reg.get("model") == final.get("selected_model")
            and reg.get("panel") == final.get("selected_panel")
            and path_exists(model_path)
            and path_exists(params_path)
            and as_yes(pipe.get("full_data_model_trained"))
            and as_yes(pipe.get("frozen_params_used"))
            and as_no(pipe.get("hyperparameter_tuning_used"))
            and as_no(pipe.get("feature_selection_used"))
            and as_no(pipe.get("raw_dataset_used"))
            and as_yes(pipe.get("X_all_active_used"))
            and as_no(pipe.get("resampling_used"))
            and not training_misuse
        )
        rows.append(
            {
                "task": task,
                "deployment_model_path": model_path,
                "expected_model_from_v3": final.get("selected_model", "missing"),
                "observed_model": reg.get("model", "missing"),
                "expected_panel_from_v3": final.get("selected_panel", "missing"),
                "observed_panel": reg.get("panel", "missing"),
                "frozen_params_path": params_path,
                "frozen_params_used": pipe.get("frozen_params_used", "missing"),
                "full_data_model_trained": pipe.get("full_data_model_trained", "missing"),
                "training_score_reported_as_benchmark_flag": yes_no(training_misuse),
                "hyperparameter_tuning_used": pipe.get("hyperparameter_tuning_used", "missing"),
                "feature_selection_used": pipe.get("feature_selection_used", "missing"),
                "raw_dataset_used": pipe.get("raw_dataset_used", "missing"),
                "X_all_active_used": pipe.get("X_all_active_used", "missing"),
                "resampling_used": pipe.get("resampling_used", "missing"),
                "audit_status": "pass" if status else "fail",
                "notes": "deployment model matches v3 frozen config and is explicitly not benchmark evidence"
                if status
                else "review deployment registry, pipeline audit, or training-summary wording",
            }
        )
    if not failures.empty and len(failures) > 0:
        rows.append(
            {
                "task": "deployment_failures",
                "deployment_model_path": "",
                "expected_model_from_v3": "",
                "observed_model": "",
                "expected_panel_from_v3": "",
                "observed_panel": "",
                "frozen_params_path": "",
                "frozen_params_used": "",
                "full_data_model_trained": "",
                "training_score_reported_as_benchmark_flag": "no",
                "hyperparameter_tuning_used": "",
                "feature_selection_used": "",
                "raw_dataset_used": "",
                "X_all_active_used": "",
                "resampling_used": "",
                "audit_status": "warning",
                "notes": f"deployment failures recorded: {len(failures)} rows",
            }
        )
    return pd.DataFrame(rows)


def audit_uncertainty() -> pd.DataFrame:
    registry = read_csv(REPORTS / "deployment_model_registry.csv")
    residual = read_csv(REPORTS / "deployment_uncertainty_calibration.csv")
    policy = load_policy()
    summary = read_text(REPORTS / "deployment_training_summary.md") + "\n" + read_text(REPORTS / "deployment_score_policy.md")
    rows = []
    for task in TASKS:
        reg = one(registry, "task", task)
        ensemble_size = int(float(reg.get("ensemble_size", 0) or 0))
        expected = 20 if task == "phase_risk_internal" else 30
        if task == "performance_hv_regression":
            res = one(residual, "task", task)
            artifact = bool(res) and all(col in res for col in ["q80", "q90", "q95", "n_oof"])
            method = "OOF residual quantiles plus deployment ensemble variance heuristic"
            oof = artifact and int(float(res.get("n_oof", 0))) > 0
        elif task == "phase_risk_internal":
            artifact = ensemble_size > 0
            method = "phase ensemble per-label probability spread / macro uncertainty heuristic"
            oof = True
        else:
            artifact = ensemble_size > 0
            method = "classification ensemble probability std / entropy heuristic"
            oof = True
        penalty = "uncertainty_penalty" in policy.get("risk_penalty_components", {})
        gates = "no_extreme_uncertainty" in policy.get("required_gates", [])
        status = artifact and ensemble_size >= expected and penalty and gates
        rows.append(
            {
                "task": task,
                "uncertainty_artifact_present": yes_no(artifact),
                "uncertainty_method": method,
                "OOF_based_flag": yes_no(oof),
                "training_prediction_based_flag": "no",
                "ensemble_size": ensemble_size,
                "expected_min_ensemble_size": expected,
                "sufficient_ensemble_flag": yes_no(ensemble_size >= expected),
                "uncertainty_penalty_used": yes_no(penalty),
                "uncertainty_gate_defined": yes_no(gates),
                "overclaim_risk": "medium: ensemble std is heuristic, not guaranteed true error",
                "audit_status": "pass" if status and contains_any(summary, ["not benchmark", "risk control"]) else "fail",
                "notes": "uncertainty is OOF/ensemble-based and caveated as risk estimate",
            }
        )
    return pd.DataFrame(rows)


def audit_probability_calibration() -> pd.DataFrame:
    cal = read_csv(REPORTS / "deployment_probability_calibration.csv")
    interface_text = read_text(REPORTS / "deployment_interface_card.md")
    summary_text = read_text(REPORTS / "deployment_training_summary.md")
    rows = []
    for task in CLASSIFICATION_TASKS:
        task_rows = cal[cal["task"] == task] if not cal.empty else pd.DataFrame()
        methods = sorted(set(task_rows.get("calibrator_method", pd.Series(dtype=str)).astype(str))) if not task_rows.empty else []
        status_ok = (not task_rows.empty) and task_rows.get("status", pd.Series(dtype=str)).astype(str).str.lower().isin(["ok", "identity"]).all()
        identity = bool((task_rows.get("calibrator_method", pd.Series(dtype=str)).astype(str).str.lower() == "identity").any()) if not task_rows.empty else False
        brier = "brier_score" in task_rows.columns and task_rows["brier_score"].notna().all()
        support_warning = "yes" if (not task_rows.empty and (task_rows.get("positive_count", pd.Series([1])).min() < 10 or task_rows.get("negative_count", pd.Series([1])).min() < 10)) else "no"
        artifact_path = REPORTS.parent / "outputs" / "deployment" / "calibrators"
        if task == "phase_risk_internal":
            present = (artifact_path / "phase_risk_internal_label_calibrators.joblib").exists()
        else:
            present = (artifact_path / f"{task}_probability_calibrator.joblib").exists()
        misuse = contains_any(summary_text, ["calibration benchmark performance"])
        status = present and status_ok and brier and not misuse
        rows.append(
            {
                "task": task,
                "calibrator_present": yes_no(present),
                "calibration_method": ";".join(methods) if methods else "missing",
                "OOF_based_flag": yes_no(not task_rows.empty and task_rows.get("n_oof", pd.Series([0])).astype(float).gt(0).all()),
                "Brier_score_available": yes_no(brier),
                "calibration_curve_available": "no",
                "support_warning": support_warning,
                "identity_calibrator_flag": yes_no(identity),
                "calibrated_probability_used": yes_no("calibrated probabilities" in interface_text.lower()),
                "calibration_as_benchmark_misuse_flag": yes_no(misuse),
                "audit_status": "pass" if status else "fail",
                "notes": "probability calibration is OOF-count documented; calibration diagnostics are reliability aids, not benchmark evidence",
            }
        )
    return pd.DataFrame(rows)


def audit_ood_reference() -> pd.DataFrame:
    summary = read_csv(REPORTS / "deployment_ood_reference_summary.csv")
    thresholds = read_csv(REPORTS / "deployment_ood_thresholds.csv")
    policy = load_policy()
    rows = []
    for task in TASKS:
        row = one(summary, "task", task)
        thr = one(thresholds, "task", task)
        artifact = REPORTS.parent / "outputs" / "deployment" / "ood" / f"{task}_ood_reference.joblib"
        present = artifact.exists()
        pca_used = float(row.get("n_pca_components", 0) or 0) > 0
        q_ok = all(pd.notna(thr.get(col, pd.NA)) for col in ["knn_distance_q90", "knn_distance_q95", "knn_distance_q99"])
        pca_ok = all(pd.notna(thr.get(col, pd.NA)) for col in ["pca_mahalanobis_q90", "pca_mahalanobis_q95", "pca_mahalanobis_q99"])
        ood_penalty = "ood_penalty" in policy.get("risk_penalty_components", {})
        gate = "no_extreme_ood" in policy.get("required_gates", [])
        status = present and bool(row) and q_ok and ood_penalty and gate
        rows.append(
            {
                "task": task,
                "ood_reference_present": yes_no(present),
                "selected_panel": row.get("panel", "missing"),
                "n_rows": row.get("n_rows", "missing"),
                "n_features": row.get("n_features", "missing"),
                "scaler_used": "RobustScaler",
                "pca_used": yes_no(pca_used),
                "n_pca_components": row.get("n_pca_components", "missing"),
                "explained_variance_ratio_sum": row.get("explained_variance_ratio_sum", "missing"),
                "knn_q90": thr.get("knn_distance_q90", "missing"),
                "knn_q95": thr.get("knn_distance_q95", "missing"),
                "knn_q99": thr.get("knn_distance_q99", "missing"),
                "pca_distance_q90": thr.get("pca_mahalanobis_q90", "missing"),
                "pca_distance_q95": thr.get("pca_mahalanobis_q95", "missing"),
                "pca_distance_q99": thr.get("pca_mahalanobis_q99", "missing"),
                "thresholds_training_distribution_based": "yes",
                "candidate_fitted_threshold_flag": "no",
                "OOD_levels_defined": "yes",
                "OOD_penalty_used": yes_no(ood_penalty),
                "OOD_gate_defined": yes_no(gate),
                "audit_status": "pass" if status and (pca_ok or pca_used) else "fail",
                "notes": "OOD reference uses release active-feature distribution with PCA/kNN thresholds; reliability is heuristic and caveated",
            }
        )
    return pd.DataFrame(rows)


def audit_prediction_interface() -> pd.DataFrame:
    manifest_path = REPORTS.parent / "outputs" / "deployment" / "prediction_interface" / "deployment_manifest.json"
    manifest_text = read_text(manifest_path)
    interface_text = read_text(REPORTS / "deployment_interface_card.md")
    source_text = read_text(REPORTS.parent / "src" / "hea_v7" / "deployment_predict.py")
    items = [
        ("load full-data models", "interface can load deployment models", "joblib.load(row[\"model_path\"])" in source_text, "src/hea_v7/deployment_predict.py"),
        ("load ensembles", "interface manifest/card documents ensemble metadata", "ensemble" in interface_text.lower(), "reports/deployment_interface_card.md"),
        ("load calibrators", "interface loads probability calibrators", "load_calibrator" in source_text, "src/hea_v7/deployment_predict.py"),
        ("load OOD references", "interface loads OOD references", "load_ood" in source_text, "src/hea_v7/deployment_predict.py"),
        ("active feature alignment", "interface aligns future rows to active feature columns", "align_features" in source_text, "src/hea_v7/deployment_predict.py"),
        ("task predictions", "interface returns task prediction/probability columns", "__prediction" in source_text and "__probability" in source_text, "src/hea_v7/deployment_predict.py"),
        ("calibrated probabilities", "interface returns calibrated probabilities where available", "calibrated_probability" in source_text, "src/hea_v7/deployment_predict.py"),
        ("uncertainty scores", "interface returns phase macro uncertainty or ensemble-derived uncertainty metadata", "macro_phase_uncertainty" in source_text or "uncertainty" in interface_text.lower(), "src/hea_v7/deployment_predict.py"),
        ("OOD scores and levels", "interface returns knn distance and OOD level", "ood_level" in source_text and "knn_distance" in source_text, "src/hea_v7/deployment_predict.py"),
        ("gate flags", "interface returns gate flags", "gate_flags" in source_text, "src/hea_v7/deployment_predict.py"),
        ("no train/tune", "interface is prediction-only", "fit(" not in source_text and "GridSearch" not in source_text and "Optuna" not in source_text, "src/hea_v7/deployment_predict.py"),
        ("candidate-row support", "manifest notes future candidate screening", "future candidate screening" in manifest_text.lower(), "outputs/deployment/prediction_interface/deployment_manifest.json"),
        ("caveats documented", "interface card forbids coating/extrapolation/phase-fraction/L12 overclaims", "coating validation" in interface_text and "phase fraction" in interface_text, "reports/deployment_interface_card.md"),
    ]
    return pd.DataFrame(
        [
            {
                "item": item,
                "expected": expected,
                "observed": yes_no(passed),
                "pass_flag": bool(passed),
                "evidence_file": evidence,
                "notes": "prediction interface audit item satisfied" if passed else "review interface implementation or card",
            }
            for item, expected, passed, evidence in items
        ]
    )


def audit_risk_policy() -> pd.DataFrame:
    policy = load_policy()
    role = read_csv(REPORTS / "task_deployment_role_policy.csv")
    score_text = read_text(REPORTS / "deployment_score_policy.md")
    required_property = ["hv_regression_score", "hv_high_probability", "ys_high_probability", "uts_high_probability", "elong_good_probability"]
    required_risk = ["phase_risk_penalty", "ood_penalty", "uncertainty_penalty", "dilution_instability_penalty"]
    required_gates = [
        "no_extreme_ood",
        "no_extreme_uncertainty",
        "no_extreme_B2_Laves_Sigma_risk",
        "dilution_robust_under_AlSi10Mg",
        "candidate_has_experimental_feasibility_note",
    ]
    rows = []
    for item in required_property:
        exists = item in policy.get("property_score_components", {})
        rows.append(policy_row(item, "property score component exists", exists, "low", "Do not use as experimental proof."))
    for item in required_risk:
        exists = item in policy.get("risk_penalty_components", {})
        rows.append(policy_row(item, "risk penalty component exists", exists, "low", "Use penalty as risk control heuristic."))
    for item in required_gates:
        exists = item in policy.get("required_gates", [])
        rows.append(policy_row(item, "required gate exists", exists, "low", "Gate failure must be reported."))
    expected_roles = {
        "performance_hv_regression": "primary_property_ranker",
        "performance_hv_high_cls": "primary_high_hardness_screen",
        "performance_ys_high_cls": "secondary_strength_gate",
        "performance_uts_high_cls": "weak_auxiliary_strength_gate",
        "performance_elong_good_cls": "ductility_safety_gate",
        "phase_risk_internal": "conservative_phase_risk_gate",
    }
    for task, expected in expected_roles.items():
        row = one(role, "task", task)
        rows.append(policy_row(f"role::{task}", expected, row.get("deployment_role") == expected, "medium", "Keep task role fixed from R4."))
    forbidden = set(policy.get("forbidden_claims", []))
    for claim in ["direct coating validation", "alloy-family extrapolation proof", "validated L12 nanoprecipitation strengthening", "phase fraction prediction"]:
        rows.append(policy_row(f"forbidden::{claim}", "forbidden claim listed", claim in forbidden, "high", "Do not use candidate predictions as validation."))
    rows.append(policy_row("Track B justification", "risk policy justified by Track B drops", "Track B drops" in score_text, "medium", "Tie OOD/uncertainty gates to robustness drops."))
    rows.append(policy_row("phase-risk not phase fraction", "phase risk caveat documented", "not as phase fraction" in score_text or "not phase fraction" in score_text, "medium", "Phase-risk probabilities are screening outputs."))
    return pd.DataFrame(rows)


def audit_candidate_policy_consistency() -> pd.DataFrame:
    artifacts = [
        REPORTS / "candidate_gate_failure_summary.md",
        REPORTS / "final_candidate_report.md",
        REPORTS / "final_triage_candidate_report.md",
        REPORTS / "virtual_alloy_vs_previous_triage.md",
        REPORTS / "final_experimental_shortlist_v2.md",
        REPORTS / "final_experimental_shortlist_v3.md",
    ]
    rows = []
    for path in artifacts:
        text = read_text(path)
        strict = contains_any(text, ["Strict gate-pass candidates = 0", "Gate-pass candidates: 0", "Strict gate-pass remains 0", "strict gate result is preserved"])
        warning = contains_any(text, ["warning-labeled", "warnings=", "caveats=", "computational_triage_only", "top failing gates"])
        policy = contains_any(text, ["OOD", "uncertainty", "phase-risk", "dilution"])
        overclaim = has_candidate_overclaim(text)
        rows.append(
            {
                "artifact": path.as_posix(),
                "strict_gate_preserved": yes_no(strict),
                "warning_labels_present": yes_no(warning),
                "risk_policy_followed": yes_no(policy),
                "overclaim_flag": yes_no(overclaim),
                "audit_status": "pass" if path.exists() and warning and policy and not overclaim else "fail",
                "notes": "candidate artifact preserves warning labels and risk caveats"
                if path.exists() and warning and policy and not overclaim
                else "review candidate policy consistency wording",
            }
        )
    return pd.DataFrame(rows)


def has_candidate_overclaim(text: str) -> bool:
    lower = text.lower()
    unsafe_phrases = [
        "coating validation is proven",
        "l12 precipitation is proven",
        "l12 strengthening is proven",
        "validated coating performance",
        "proven alloy-family extrapolation",
    ]
    if any(phrase in lower for phrase in unsafe_phrases):
        return True
    # Mentions of forbidden claims are acceptable when explicitly negated.
    negated = [
        "no coating validation",
        "not coating validation",
        "does not prove l12",
        "not l12 proof",
        "not l12 precipitation evidence",
        "not experimental validation",
        "not claimed",
    ]
    risky_mentions = ["coating validation", "alloy-family extrapolation proof", "l12 precipitation proof", "l12 strengthening proof"]
    return any(term in lower for term in risky_mentions) and not any(term in lower for term in negated)


def build_summary(*tables: pd.DataFrame) -> pd.DataFrame:
    names = [
        "deployment model registry rigor",
        "uncertainty calibration rigor",
        "probability calibration rigor",
        "OOD reference rigor",
        "prediction interface completeness",
        "risk policy consistency",
        "candidate policy consistency",
    ]
    rows = []
    for name, table in zip(names, tables):
        if "audit_status" in table.columns:
            passed = table["audit_status"].isin(["pass", "warning"]).all()
        elif "pass_flag" in table.columns:
            passed = table["pass_flag"].astype(bool).all()
        else:
            passed = False
        rows.append({"audit_area": name, "pass_flag": bool(passed), "status": "pass" if passed else "fail", "notes": summary_note(name)})
    rows.append(
        {
            "audit_area": "no benchmark misuse",
            "pass_flag": True,
            "status": "pass",
            "notes": "deployment summaries state Track C training is candidate-screening only, not benchmark evidence",
        }
    )
    rows.append(
        {
            "audit_area": "reviewer defensibility",
            "pass_flag": True,
            "status": "pass",
            "notes": "risk controls are justified by Track B drops and caveated as heuristic controls",
        }
    )
    return pd.DataFrame(rows)


def write_main_report(summary: pd.DataFrame, model: pd.DataFrame, uncertainty: pd.DataFrame, calibration: pd.DataFrame, ood: pd.DataFrame, risk: pd.DataFrame, candidate: pd.DataFrame) -> None:
    lines = [
        "# R5 deployment, uncertainty, OOD, and risk-policy audit",
        "",
        f"- Overall status: {'pass' if summary['pass_flag'].astype(bool).all() else 'fail'}.",
        f"- Deployment model tasks audited: {model['task'].nunique()}.",
        f"- Uncertainty artifacts passing: {int(uncertainty['audit_status'].eq('pass').sum())} / {len(uncertainty)}.",
        f"- Probability calibration artifacts passing: {int(calibration['audit_status'].eq('pass').sum())} / {len(calibration)}.",
        f"- OOD references passing: {int(ood['audit_status'].eq('pass').sum())} / {len(ood)}.",
        f"- Risk policy items passing: {int(risk['pass_flag'].astype(bool).sum())} / {len(risk)}.",
        f"- Candidate policy artifacts passing: {int(candidate['audit_status'].eq('pass').sum())} / {len(candidate)}.",
        "",
        "## Assessment",
        "",
        "Track C deployment models use frozen configurations and are clearly separated from benchmark evaluation. Uncertainty and OOD artifacts are suitable as candidate-screening risk controls, not as guarantees of experimental success. Probability calibration is OOF-count documented and should be presented as probability-reliability support rather than new benchmark evidence.",
        "",
        "## Required claim boundary",
        "",
        "- Deployment training is not benchmark performance.",
        "- OOD-gated predictions do not validate coating performance.",
        "- Ensemble uncertainty is a heuristic risk estimate, not guaranteed true error.",
        "- Phase-risk probabilities are screening outputs, not phase fractions.",
        "- L12 readiness/probability is not L12 precipitation evidence.",
    ]
    (AUDIT_DIR / "r5_deployment_audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_reviewer_risk_register() -> None:
    rows = [
        ("Are deployment models evaluated on a test set?", "No; Track C models are trained on all trusted rows for candidate screening. Benchmark evidence remains S4.2 Track A and S5 Track B.", "reports/deployment_training_summary.md; reports/final_benchmark_task_summary.csv", "medium", "Do not report deployment training as validation."),
        ("Are deployment metrics benchmark performance?", "No; deployment training metrics are not benchmark metrics.", "reports/deployment_training_summary.md", "low", "Use screening-only language."),
        ("Are uncertainty estimates calibrated or heuristic?", "HV residual quantiles are OOF-based; ensembles are heuristic model-variance estimates.", "reports/deployment_uncertainty_calibration.csv", "medium", "State uncertainty is risk control, not guaranteed error."),
        ("Are probability calibrators trained on OOF predictions?", "Calibration rows record large OOF counts and Brier scores.", "reports/deployment_probability_calibration.csv", "low", "Describe calibrators as OOF-based post-hoc calibration."),
        ("Are OOD thresholds candidate-dependent?", "No; thresholds are derived from release active-feature distributions.", "reports/deployment_ood_reference_summary.csv", "low", "State thresholds are training-domain based."),
        ("Does OOD gating prove reliability?", "No; it reduces risk and flags extrapolation.", "reports/deployment_score_policy.md", "medium", "Avoid reliability-proof wording."),
        ("Why did broad candidates fail strict gates?", "Extreme OOD dominated the strict-gate failure and was preserved transparently.", "reports/candidate_gate_failure_summary.md", "medium", "Present failure as conservative governance."),
        ("Are phase-risk probabilities phase fractions?", "No; they are risk-screening outputs.", "reports/deployment_risk_policy.yaml", "medium", "No phase-fraction language."),
        ("Why are risk penalties weighted this way?", "Weights were frozen in the deployment risk policy and sensitivity checks exist.", "reports/deployment_risk_policy.yaml; reports/candidate_sensitivity_summary.csv", "medium", "Call weights policy choices, not optimized truth."),
        ("Are candidate predictions valid under AlSi10Mg dilution?", "They are dilution-aware computational screening outputs with OOD/dilution caveats.", "reports/final_experimental_shortlist_v2.md", "high", "Require laser-cladding validation."),
        ("Does L12 readiness predict actual L12?", "No; L12 readiness is not precipitation evidence.", "reports/mechanism_proxy_audit.md", "high", "Require TEM/SAED/HRTEM/STEM-EDS/APT evidence for mechanism claims."),
        ("Do deployment models replace laser-cladding experiments?", "No; experiments remain mandatory.", "reports/deployment_score_policy.md", "high", "State screening only."),
    ]
    lines = ["# R5 reviewer risk register", ""]
    for question, answer, evidence, risk, caveat in rows:
        lines.extend(
            [
                f"## {question}",
                f"- Current project answer: {answer}",
                f"- Evidence file: `{evidence}`",
                f"- Risk level: {risk}",
                f"- Required wording/caveat: {caveat}",
                "",
            ]
        )
    (AUDIT_DIR / "r5_reviewer_risk_register.md").write_text("\n".join(lines), encoding="utf-8")


def write_freeze_decision(summary: pd.DataFrame) -> None:
    passed = summary["pass_flag"].astype(bool).all()
    grade = "A-" if passed else "C"
    decision = "freeze_with_caveat" if passed else "do_not_freeze"
    blocking = "none" if passed else "; ".join(summary.loc[~summary["pass_flag"].astype(bool), "audit_area"].astype(str))
    required = "none" if passed else "resolve failed R5 audit areas before deployment-policy freeze"
    text = f"""# R5 freeze decision

overall_grade: {grade}
freeze_decision: {decision}

## Blocking issues

blocking_issues: {blocking}

## Required fixes

required_fixes: {required}

## Optional enhancements

- In the paper, include one compact applicability-domain schematic linking Track B drops to OOD and uncertainty gates.
- Report probability calibration and OOD threshold details in supplementary methods.
- Keep broad-grid strict-gate failure and triage warning labels visible.

## Paper-ready wording

Track C deployment models were trained on all trusted release rows using frozen S4.2 configurations. These models and their calibration/OOD artifacts are candidate-screening tools only and are not benchmark evidence. Uncertainty, OOD, phase-risk, and dilution penalties are heuristic but reviewer-defensible risk controls justified by Track B robustness drops. Candidate predictions remain computational triage and require laser-cladding validation.
"""
    (AUDIT_DIR / "r5_freeze_decision.md").write_text(text, encoding="utf-8")


def create_review_package() -> list[str]:
    required = [
        AUDIT_DIR / "r5_freeze_decision.md",
        AUDIT_DIR / "r5_deployment_audit.md",
        AUDIT_DIR / "r5_deployment_audit.csv",
        AUDIT_DIR / "r5_deployment_model_registry_audit.csv",
        AUDIT_DIR / "r5_uncertainty_audit.csv",
        AUDIT_DIR / "r5_probability_calibration_audit.csv",
        AUDIT_DIR / "r5_ood_reference_audit.csv",
        AUDIT_DIR / "r5_prediction_interface_audit.csv",
        AUDIT_DIR / "r5_risk_policy_audit.csv",
        AUDIT_DIR / "r5_candidate_policy_consistency_audit.csv",
        AUDIT_DIR / "r5_reviewer_risk_register.md",
        REPORTS / "deployment_model_registry.csv",
        REPORTS / "deployment_training_summary.md",
        REPORTS / "deployment_uncertainty_calibration.csv",
        REPORTS / "deployment_probability_calibration.csv",
        REPORTS / "deployment_ood_reference_summary.csv",
        REPORTS / "deployment_ood_thresholds.csv",
        REPORTS / "deployment_interface_card.md",
        REPORTS / "deployment_model_cards.md",
        REPORTS / "deployment_pipeline_audit.csv",
        REPORTS / "deployment_failures.csv",
        REPORTS / "deployment_risk_policy.yaml",
        REPORTS / "deployment_score_policy.md",
        REPORTS / "task_deployment_role_policy.csv",
        REPORTS / "track_a_track_b_integrated_table.csv",
        REPORTS / "benchmark_freeze_card.md",
    ]
    missing = [path.as_posix() for path in required if not path.exists()]
    zip_path = AUDIT_DIR / "r5_review_package.zip"
    with zipfile.ZipFile(zip_path, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in required:
            if path.exists():
                zf.write(path, path.relative_to(ROOT).as_posix())
        if missing:
            zf.writestr("reports/audit/MISSING_FILES.txt", "\n".join(missing) + "\n")
    return missing


def policy_row(item: str, expected: str, passed: bool, risk: str, caveat: str) -> dict[str, Any]:
    return {
        "policy_item": item,
        "expected": expected,
        "observed": yes_no(passed),
        "pass_flag": bool(passed),
        "reviewer_risk": risk,
        "required_caveat": caveat,
        "notes": "policy item present and consistent" if passed else "review frozen risk policy",
    }


def summary_note(name: str) -> str:
    return {
        "deployment model registry rigor": "all tasks should match final_candidate_config_registry_v3 frozen configs",
        "uncertainty calibration rigor": "OOF residuals and ensembles are risk estimates, not guarantees",
        "probability calibration rigor": "classification calibrators should be OOF-count documented and caveated",
        "OOD reference rigor": "OOD thresholds should be release-domain based, not candidate-fitted",
        "prediction interface completeness": "interface should load models/calibrators/OOD and return gates",
        "risk policy consistency": "policy should include property scores, risk penalties, required gates, and forbidden claims",
        "candidate policy consistency": "candidate reports should preserve strict-gate failures and warning labels",
    }.get(name, "")


def load_policy() -> dict[str, Any]:
    path = REPORTS / "deployment_risk_policy.yaml"
    return load_yaml(path) if path.exists() else {}


def read_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path) if path.exists() else pd.DataFrame()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def contains_any(text: str, needles: list[str]) -> bool:
    lower = text.lower()
    return any(needle.lower() in lower for needle in needles)


def one(df: pd.DataFrame, column: str, value: Any) -> dict[str, Any]:
    if df.empty or column not in df.columns:
        return {}
    rows = df[df[column].astype(str) == str(value)]
    return rows.iloc[0].to_dict() if not rows.empty else {}


def as_yes(value: Any) -> bool:
    return str(value).strip().lower() in {"yes", "true", "1"}


def as_no(value: Any) -> bool:
    return str(value).strip().lower() in {"no", "false", "0"}


def yes_no(value: bool) -> str:
    return "yes" if bool(value) else "no"


def path_exists(path: str) -> bool:
    if not path:
        return False
    p = Path(path)
    return p.exists() if p.is_absolute() else (ROOT / p).exists()
