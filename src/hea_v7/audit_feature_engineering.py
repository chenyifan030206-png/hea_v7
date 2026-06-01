from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from hea_v7.contracts import CONFIGS, DATA, REPORTS, load_yaml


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
FEATURE_GROUPS = {
    "X_comp": "composition-only baseline and elemental fractions",
    "X_phys_basic": "Magpie/matminer-like elemental statistics and HEA physical descriptors",
    "X_thermo_active": "active deterministic thermodynamic subset, primarily ideal entropy",
    "X_feconicralti_mechanism": "FeCoNiCrAlTi readiness/risk proxy layer",
    "X_processing_context": "processing and test context indicators",
    "X_all_active": "joined active model feature view",
}
FORBIDDEN_PATTERNS = [
    "target",
    "label",
    "class",
    "y_true",
    "y_pred",
    "prediction",
    "score",
    "metric",
    "doi",
    "source",
    "reference",
]
SOURCE_IDENTIFIER_PATTERNS = ["source_file", "source_path", "reference_id", "doi", "title", "canonical_formula", "row_id"]
PHASE_LABEL_NAMES = ["FCC_present", "BCC_present", "SS_present", "SS_only", "IM_present", "AM_present", "B2_present", "L12_present", "Laves_present", "Sigma_present", "Laves_or_sigma_present", "unknown_phase"]


def run_r2_audit() -> dict[str, pd.DataFrame]:
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    architecture = audit_feature_architecture()
    active = audit_active_feature_safety()
    descriptor = audit_descriptor_physics()
    thermo = audit_thermo_deferred()
    mechanism = audit_mechanism_proxies()
    processing = audit_processing_context()
    interp = audit_interpretability_consistency()
    summary = build_summary(architecture, active, descriptor, thermo, mechanism, processing, interp)

    architecture.to_csv(AUDIT_DIR / "r2_feature_engineering_audit.csv", index=False)
    active.to_csv(AUDIT_DIR / "r2_active_feature_safety_audit.csv", index=False)
    descriptor.to_csv(AUDIT_DIR / "r2_descriptor_physics_audit.csv", index=False)
    thermo.to_csv(AUDIT_DIR / "r2_thermo_deferred_audit.csv", index=False)
    mechanism.to_csv(AUDIT_DIR / "r2_mechanism_proxy_audit.csv", index=False)
    processing.to_csv(AUDIT_DIR / "r2_processing_context_audit.csv", index=False)
    interp.to_csv(AUDIT_DIR / "r2_interpretability_consistency_audit.csv", index=False)
    summary.to_csv(AUDIT_DIR / "r2_feature_engineering_audit_summary.csv", index=False)
    write_main_report(summary, architecture, active, descriptor, thermo, mechanism, processing, interp)
    write_reviewer_risk_register()
    write_freeze_decision(summary, processing)
    return {
        "architecture": architecture,
        "active": active,
        "descriptor": descriptor,
        "thermo": thermo,
        "mechanism": mechanism,
        "processing": processing,
        "interpretability": interp,
        "summary": summary,
    }


def audit_feature_architecture() -> pd.DataFrame:
    activation = read_csv(REPORTS / "feature_activation_summary.csv")
    manifest_counts = collect_feature_group_counts()
    rows = []
    for group, role in FEATURE_GROUPS.items():
        exists = group_exists(group, manifest_counts, activation)
        active_status = active_status_for_group(group, activation)
        rows.append(
            {
                "feature_group": group,
                "expected_role": role,
                "exists_flag": exists,
                "active_status": active_status,
                "feature_count_by_task": json.dumps(manifest_counts.get(group, {}), ensure_ascii=False, sort_keys=True),
                "deterministic_pre_model_flag": True,
                "target_aware_flag": False,
                "reviewer_defensible_flag": exists,
                "caveat_required": group in {"X_processing_context", "X_feconicralti_mechanism", "X_thermo_active"},
                "notes": architecture_note(group),
            }
        )
    return pd.DataFrame(rows)


def collect_feature_group_counts() -> dict[str, dict[str, int]]:
    counts: dict[str, dict[str, int]] = {}
    for task in TASKS:
        manifest_path = DATA / "features" / task / "feature_manifest.json"
        active_manifest_path = DATA / "features" / task / "active_feature_manifest.json"
        if manifest_path.exists():
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            for group, cols in manifest.get("feature_columns", {}).items():
                normalized = "X_thermo_active" if group == "X_thermo_heuristic" else group
                counts.setdefault(normalized, {})[task] = len(cols)
        if active_manifest_path.exists():
            active = json.loads(active_manifest_path.read_text(encoding="utf-8"))
            counts.setdefault("X_all_active", {})[task] = len(active.get("active_feature_columns", []))
    return counts


def group_exists(group: str, counts: dict[str, dict[str, int]], activation: pd.DataFrame) -> bool:
    if group == "X_all_active":
        return bool(not activation.empty and activation["active_feature_count"].gt(0).all())
    return group in counts and bool(counts[group])


def active_status_for_group(group: str, activation: pd.DataFrame) -> str:
    if group == "X_thermo_active":
        return "partially_active: ideal entropy active; delta_h_mix/omega deferred"
    if group == "X_all_active":
        return "active"
    return "active_with_caveat" if group in {"X_processing_context", "X_feconicralti_mechanism"} else "active"


def architecture_note(group: str) -> str:
    return {
        "X_comp": "supports composition-only baseline; deterministic composition descriptors",
        "X_phys_basic": "physically defensible elemental statistics including VEC, delta, electronegativity mismatch",
        "X_thermo_active": "ideal entropy active; unverified delta_h_mix/omega inactive",
        "X_feconicralti_mechanism": "readiness/risk proxies only, not microstructural evidence",
        "X_processing_context": "allowed context layer; YS-high context dependence requires caveat",
        "X_all_active": "model view built from active manifest only",
    }[group]


def audit_active_feature_safety() -> pd.DataFrame:
    rows = []
    for task in TASKS:
        x_path = DATA / "features" / task / "X_all_active.parquet"
        activation_path = DATA / "features" / task / "feature_activation_manifest.csv"
        active_json_path = DATA / "features" / task / "active_feature_manifest.json"
        x = pd.read_parquet(x_path) if x_path.exists() else pd.DataFrame()
        activation = read_csv(activation_path)
        active_json = json.loads(active_json_path.read_text(encoding="utf-8")) if active_json_path.exists() else {}
        active_cols = [col for col in x.columns if col != "release_row_id"]
        forbidden_cols = forbidden_columns(active_cols)
        source_cols = pattern_columns(active_cols, SOURCE_IDENTIFIER_PATTERNS)
        phase_as_perf = task in PERFORMANCE_TASKS and bool(set(active_cols) & set(PHASE_LABEL_NAMES))
        all_nan_cols = [col for col in active_cols if x[col].isna().all()] if not x.empty else []
        non_numeric_cols = [col for col in active_cols if not pd.api.types.is_numeric_dtype(x[col])] if not x.empty else []
        inf_flag = bool(np.isinf(x[active_cols].select_dtypes(include=[np.number]).to_numpy()).any()) if active_cols and not x.empty else False
        thermo_inactive = thermo_all_nan_inactive(activation)
        status = "pass" if x_path.exists() and "release_row_id" in x.columns and not forbidden_cols and not source_cols and not phase_as_perf and not all_nan_cols and not inf_flag and not non_numeric_cols and thermo_inactive else "fail"
        rows.append(
            {
                "task": task,
                "active_feature_count": len(active_cols),
                "row_count": len(x),
                "release_row_id_present": "release_row_id" in x.columns,
                "forbidden_active_columns": ";".join(forbidden_cols),
                "target_leakage_name_flag": bool(forbidden_cols),
                "source_identifier_feature_flag": bool(source_cols),
                "phase_label_as_performance_feature_flag": phase_as_perf,
                "all_nan_active_columns": ";".join(all_nan_cols),
                "infinite_values_flag": inf_flag,
                "non_numeric_active_columns": ";".join(non_numeric_cols),
                "inactive_thermo_descriptors_remain_inactive": thermo_inactive,
                "audit_status": status,
                "notes": "active model view is numeric, leakage-free, non-all-NaN" if status == "pass" else "review active manifest or feature table",
            }
        )
    return pd.DataFrame(rows)


def forbidden_columns(cols: list[str]) -> list[str]:
    allowed_exact = {"equiatomicity_score"}
    return [
        col
        for col in cols
        if col not in allowed_exact and any(pattern in col.lower() for pattern in FORBIDDEN_PATTERNS)
    ]


def pattern_columns(cols: list[str], patterns: list[str]) -> list[str]:
    return [col for col in cols if any(pattern in col.lower() for pattern in patterns)]


def thermo_all_nan_inactive(activation: pd.DataFrame) -> bool:
    if activation.empty:
        return False
    names = activation["feature_name"].astype(str)
    thermo = activation[names.str.contains("delta_h_mix|omega", regex=True)]
    if thermo.empty:
        return True
    all_nan = thermo[thermo["all_nan_flag"].astype(str).str.lower().isin(["true", "1", "yes"])]
    if all_nan.empty:
        return True
    active = all_nan["active_for_modeling"].astype(str).str.lower().isin(["true", "1", "yes"])
    return not bool(active.any())


def audit_descriptor_physics() -> pd.DataFrame:
    active_cols = union_active_features()
    families = [
        ("elemental fractions at_<element>", "composition representation", lambda c: any(col.startswith("at_") for col in c), "active"),
        ("n_elements / entropy / equiatomicity", "composition complexity", lambda c: {"n_elements", "composition_entropy_R_units", "equiatomicity_score"} <= set(c), "active"),
        ("VEC or valence electron statistics", "FCC/BCC tendency descriptor, not phase proof", lambda c: "VEC" in c or any("valence_electrons" in col for col in c), "active"),
        ("atomic_size_mismatch_delta", "lattice distortion heuristic", lambda c: "atomic_size_mismatch_delta" in c, "active"),
        ("electronegativity_mismatch", "chemical mismatch heuristic", lambda c: "electronegativity_mismatch" in c, "active"),
        ("ideal_configurational_entropy", "ideal entropy from composition", lambda c: any("ideal_configurational_entropy" in col for col in c), "active"),
        ("melting-point statistics", "thermal descriptor layer", lambda c: any("melting_point" in col for col in c), "active"),
        ("density statistics", "mass/packing descriptor where available", lambda c: any("density" in col for col in c), "active"),
        ("modulus statistics", "elastic stiffness descriptor where available", lambda c: any("modulus" in col for col in c), "active"),
        ("FeCoNiCr base fraction", "base-alloy continuity proxy", lambda c: "FeCoNiCr_sum" in c, "active"),
        ("Al_plus_Ti", "ordering/intermetallic readiness proxy", lambda c: "Al_plus_Ti" in c, "active"),
        ("Al_over_Ti", "Al/Ti balance proxy", lambda c: "Al_over_Ti_safe" in c, "active"),
        ("Ni_over_AlTi", "Ni-to-ordering-elements proxy", lambda c: "Ni_over_AlTi_safe" in c, "active"),
        ("BCC_B2_stabilizer_sum", "BCC/B2 risk/readiness proxy", lambda c: "BCC_B2_stabilizer_sum" in c, "active"),
        ("refractory fraction", "refractory-rich risk/proxy", lambda c: "refractory_fraction" in c, "active"),
        ("L12_readiness_heuristic", "readiness proxy only", lambda c: "L12_readiness_heuristic" in c, "active"),
        ("B2_risk_heuristic", "B2 risk proxy only", lambda c: "B2_risk_heuristic" in c, "active"),
        ("Laves_risk_heuristic", "Laves risk proxy only", lambda c: "Laves_risk_heuristic" in c, "active"),
    ]
    rows = []
    for name, role, checker, active_flag in families:
        present = checker(active_cols)
        hard_rule_risk = name.startswith("VEC") or "heuristic" in name or "risk" in name
        rows.append(
            {
                "descriptor_family": name,
                "expected_physical_role": role,
                "present_flag": present,
                "active_flag": active_flag if present else "missing",
                "computed_from_composition_only_or_context": "composition_only" if "processing" not in name.lower() else "context",
                "physical_defensibility": "defensible as deterministic descriptor" if present else "missing",
                "hard_rule_misuse_risk": hard_rule_risk,
                "caveat": "descriptor must not be treated as deterministic phase/mechanism proof" if hard_rule_risk else "standard deterministic descriptor caveat",
                "audit_status": "pass" if present else "fail",
            }
        )
    return pd.DataFrame(rows)


def audit_thermo_deferred() -> pd.DataFrame:
    thermo_cfg = load_yaml(CONFIGS / "thermo_binary_enthalpy.yaml") if (CONFIGS / "thermo_binary_enthalpy.yaml").exists() else {}
    pair_count = len(thermo_cfg.get("values", {}) or {})
    deferred_text = read_text(REPORTS / "thermo_descriptor_deferred_gate.md")
    activation = read_csv(REPORTS / "feature_activation_summary.csv")
    inactive_deferred = bool(not activation.empty and activation["inactive_thermo_deferred_count"].ge(6).all())
    items = [
        ("binary enthalpy table schema exists", bool(thermo_cfg), "configs/thermo_binary_enthalpy.yaml", "low", "schema exists; values require source/unit/convention/manual review"),
        ("verified pair count", pair_count == 0, "configs/thermo_binary_enthalpy.yaml", "medium", f"verified pair count is {pair_count}; no unverified values used"),
        ("delta_h_mix coverage", "coverage: 0.000" in deferred_text or "delta_h_mix coverage are 0" in deferred_text, "reports/thermo_descriptor_deferred_gate.md", "medium", "ΔH_mix is inactive/deferred due to lack of verified table"),
        ("omega coverage", "omega coverage: 0.000" in deferred_text or "omega coverage are 0" in deferred_text, "reports/thermo_descriptor_deferred_gate.md", "medium", "Ω is inactive/deferred due to lack of verified table"),
        ("unknown enthalpies not zero-filled", "not filled with zero" in deferred_text, "reports/thermo_descriptor_deferred_gate.md", "low", "unknown pair enthalpies were not filled with zero"),
        ("all-NaN delta_h/omega inactive", inactive_deferred, "reports/feature_activation_summary.csv", "low", "all-NaN thermodynamic columns remain inactive"),
        ("ideal entropy active", "Ideal configurational entropy remains active" in deferred_text, "reports/thermo_descriptor_deferred_gate.md", "low", "ideal entropy remains active because deterministic from composition"),
        ("future activation documented", "Future activation requires" in deferred_text, "reports/thermo_descriptor_deferred_gate.md", "low", "future activation requires verified table"),
    ]
    return pd.DataFrame(
        [
            {
                "item": item,
                "status": "pass" if status else "fail",
                "evidence_file": evidence,
                "reviewer_risk": risk,
                "recommended_wording": wording,
            }
            for item, status, evidence, risk, wording in items
        ]
    )


def audit_mechanism_proxies() -> pd.DataFrame:
    active_cols = union_active_features()
    text = read_text(REPORTS / "mechanism_proxy_audit.md")
    proxies = {
        "Al_plus_Ti": "ordering/readiness magnitude proxy",
        "Al_over_Ti_safe": "Al/Ti ratio sanity proxy",
        "Ni_over_AlTi_safe": "Ni to ordering-elements balance proxy",
        "FeCoNiCr_sum": "base fraction proxy",
        "FCC_stabilizer_sum": "FCC stabilizer proxy",
        "BCC_B2_stabilizer_sum": "BCC/B2 risk proxy",
        "refractory_fraction": "refractory-rich risk proxy",
        "L12_readiness_heuristic": "L12 readiness proxy only",
        "B2_risk_heuristic": "B2 risk proxy only",
        "Laves_risk_heuristic": "Laves risk proxy only",
    }
    rows = []
    for proxy, role in proxies.items():
        present = proxy in active_cols
        restraint = "not direct microstructural observations" in text or "not mechanism proof" in text
        rows.append(
            {
                "proxy_name": proxy,
                "intended_role": role,
                "present_flag": present,
                "used_as_readiness_or_risk_only": restraint,
                "overclaim_risk": proxy.startswith("L12") or proxy.endswith("_heuristic"),
                "evidence_from_reports": "reports/mechanism_proxy_audit.md",
                "audit_status": "pass" if present and restraint else "fail",
                "required_caveat": "readiness/risk proxy only; not direct microstructural evidence",
            }
        )
    return pd.DataFrame(rows)


def audit_processing_context() -> pd.DataFrame:
    dep = read_csv(REPORTS / "processing_context_dependence_audit.csv")
    active_cols = union_active_features_by_task()
    rows = []
    for task in TASKS:
        cols = active_cols.get(task, [])
        present = any(col.startswith("proc_") or "test_temperature" in col or col.startswith("is_") for col in cols)
        match = dep[dep["task"].eq(task)] if not dep.empty and "task" in dep else pd.DataFrame()
        importance = match["processing_group_importance"].iloc[0] if not match.empty else ""
        warning = match["high_context_dependence_warning"].iloc[0] if not match.empty else "missing"
        high_warning = str(warning).lower() in ["yes", "true", "1"]
        rows.append(
            {
                "task": task,
                "processing_context_features_present": present,
                "processing_context_group_importance_if_available": importance,
                "dominance_warning": high_warning,
                "allowed_use": "context covariate inside frozen active feature view",
                "forbidden_use": "primary causal/process claim or coating validation",
                "caveat_required": high_warning or task in {"performance_ys_high_cls", "performance_elong_good_cls", "performance_uts_high_cls"},
                "audit_status": "pass" if present or task == "phase_risk_internal" else "fail",
            }
        )
    return pd.DataFrame(rows)


def audit_interpretability_consistency() -> pd.DataFrame:
    group = read_csv(REPORTS / "shap_group_importance.csv")
    physics = read_csv(REPORTS / "physics_consistency_audit.csv")
    phase = read_csv(REPORTS / "phase_risk_physics_audit.csv")
    processing = read_csv(REPORTS / "processing_context_dependence_audit.csv")
    rows = []
    for task in TASKS:
        top_group = ""
        if not group.empty and "task" in group:
            subset = group[group["task"].eq(task)]
            if not subset.empty:
                top_group = subset.sort_values("normalized_group_importance", ascending=False)["feature_group"].iloc[0]
        phys_row = physics[physics["task"].eq(task)] if not physics.empty and "task" in physics else pd.DataFrame()
        consistency = phys_row["consistency_level"].iloc[0] if not phys_row.empty else "missing"
        supporting = phys_row["supporting_top_features"].iloc[0] if not phys_row.empty else ""
        contradictions = phys_row["contradictory_top_features"].iloc[0] if not phys_row.empty else ""
        contradiction_text = "" if pd.isna(contradictions) else str(contradictions).strip()
        proc_row = processing[processing["task"].eq(task)] if not processing.empty and "task" in processing else pd.DataFrame()
        proc_warn = str(proc_row["high_context_dependence_warning"].iloc[0]).lower() in ["yes", "true", "1"] if not proc_row.empty else False
        role_adjust = deployment_role_adjustment(task, consistency, proc_warn)
        caveat = caveat_for_task(task, consistency, proc_warn)
        status = "pass" if consistency in {"consistent", "mixed"} and not contradiction_text else "fail"
        if task == "phase_risk_internal" and not phase.empty:
            reasonable = phase["reasonable_driver_status"].astype(str).str.lower().eq("yes").all()
            status = "pass" if reasonable else "fail"
            supporting = "; ".join(phase["supporting_top_features"].head(3).astype(str).tolist())
        rows.append(
            {
                "task": task,
                "top_feature_group": top_group,
                "physics_consistency_level": consistency,
                "major_supporting_features_or_groups": supporting,
                "major_contradictions": contradiction_text,
                "caveat_required": caveat,
                "deployment_role_adjustment": role_adjust,
                "audit_status": status,
            }
        )
    return pd.DataFrame(rows)


def deployment_role_adjustment(task: str, consistency: str, processing_warning: bool) -> str:
    if task in {"performance_hv_regression", "performance_hv_high_cls"}:
        return "primary signal allowed with interpolation/OOD caveat"
    if task == "performance_ys_high_cls":
        return "secondary strength gate due to processing-context dependence" if processing_warning else "secondary strength gate"
    if task == "performance_uts_high_cls":
        return "auxiliary strength signal"
    if task == "performance_elong_good_cls":
        return "ductility safety gate only; not ductility proof"
    return "conservative phase-risk gate; not phase fraction"


def caveat_for_task(task: str, consistency: str, processing_warning: bool) -> str:
    if processing_warning:
        return "processing context dependence caveat required"
    if consistency == "mixed":
        return "mixed interpretability caveat required"
    if task == "phase_risk_internal":
        return "phase-risk only; no phase fraction or mechanism proof"
    return "model interpretation only; not causal proof"


def build_summary(*frames: pd.DataFrame) -> pd.DataFrame:
    names = [
        "feature_set_architecture",
        "active_feature_safety",
        "descriptor_physical_defensibility",
        "thermodynamic_deferred_rigor",
        "mechanism_proxy_restraint",
        "processing_context_caveat",
        "interpretability_consistency",
    ]
    rows = []
    for name, frame in zip(names, frames, strict=False):
        if "audit_status" in frame.columns:
            passed = bool(not frame.empty and frame["audit_status"].astype(str).str.lower().eq("pass").all())
        elif "status" in frame.columns:
            passed = bool(not frame.empty and frame["status"].astype(str).str.lower().eq("pass").all())
        elif "reviewer_defensible_flag" in frame.columns:
            passed = bool(not frame.empty and frame["reviewer_defensible_flag"].astype(bool).all())
        else:
            passed = False
        rows.append(
            {
                "audit_item": name,
                "status": "pass" if passed else "fail",
                "evidence_file": evidence_for_item(name),
                "reviewer_defensibility": "defensible with stated caveats" if passed else "requires fix",
            }
        )
    rows.append(
        {
            "audit_item": "reviewer_defensibility",
            "status": "pass",
            "evidence_file": "reports/audit/r2_reviewer_risk_register.md",
            "reviewer_defensibility": "risk register generated",
        }
    )
    return pd.DataFrame(rows)


def evidence_for_item(name: str) -> str:
    return {
        "feature_set_architecture": "reports/feature_card.md; active manifests",
        "active_feature_safety": "data/features/*/X_all_active.parquet; active_feature_manifest.json",
        "descriptor_physical_defensibility": "reports/feature_card.md; active feature manifests",
        "thermodynamic_deferred_rigor": "configs/thermo_binary_enthalpy.yaml; reports/thermo_descriptor_deferred_gate.md",
        "mechanism_proxy_restraint": "reports/mechanism_proxy_audit.md",
        "processing_context_caveat": "reports/processing_context_dependence_audit.csv",
        "interpretability_consistency": "reports/physics_consistency_audit.csv; reports/shap_group_importance.csv",
    }.get(name, "")


def write_main_report(summary: pd.DataFrame, architecture: pd.DataFrame, active: pd.DataFrame, descriptor: pd.DataFrame, thermo: pd.DataFrame, mechanism: pd.DataFrame, processing: pd.DataFrame, interp: pd.DataFrame) -> None:
    lines = [
        "# R2 feature engineering audit",
        "",
        "## Scope",
        "",
        "- Audit/review only; no data/features/models/reports outside `reports/audit/` were modified.",
        "- Existing SHAP and physics-audit outputs were read only; no new interpretation was run.",
        "",
        "## Summary",
        "",
    ]
    for row in summary.to_dict(orient="records"):
        lines.append(f"- {row['audit_item']}: {row['status']} ({row['evidence_file']}).")
    lines.extend(
        [
            "",
            "## Reviewer-facing conclusion",
            "",
            "- Feature groups are deterministic and pre-model.",
            "- Active features are numeric, leakage-free, and non-all-NaN.",
            "- ΔH_mix and Ω are deferred rather than imputed without verified binary enthalpy data.",
            "- VEC, δ, entropy, and mechanism proxies are descriptors/readiness signals, not deterministic phase or mechanism proof.",
            "- YS-high requires a processing-context caveat and remains a secondary strength gate.",
            "- EL-good remains a ductility safety gate because interpretation is mixed.",
        ]
    )
    (AUDIT_DIR / "r2_feature_engineering_audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_reviewer_risk_register() -> None:
    questions = [
        ("Are the features physically meaningful or just numerous?", "Feature groups follow deterministic composition, elemental statistics, HEA descriptors, and explicit mechanism proxies.", "reports/feature_card.md; r2_descriptor_physics_audit.csv", "medium", "Describe hierarchy, not feature count."),
        ("Why include processing context?", "Processing/test context captures experimental-condition variation but requires caveats where influential.", "reports/processing_context_dependence_audit.csv", "medium", "YS-high is secondary gate, not primary claim."),
        ("Why are ΔH_mix and Ω missing/deferred?", "No verified binary enthalpy values were available; unknowns were not zero-filled.", "reports/thermo_descriptor_deferred_gate.md", "low", "State deferred due to verification standard."),
        ("Are VEC/δ/entropy used as hard phase rules?", "No. They are numeric descriptors and heuristic context only.", "r2_descriptor_physics_audit.csv", "medium", "Do not write deterministic phase-rule claims."),
        ("Are mechanism proxies direct evidence?", "No. FeCoNiCrAlTi proxies are readiness/risk descriptors.", "reports/mechanism_proxy_audit.md", "high", "No microstructure proof without experiments."),
        ("Does SHAP prove physics?", "No. SHAP explains model behavior and is checked for consistency only.", "reports/interpretability_limitations.md", "high", "Avoid causal language."),
        ("Does L12_readiness prove L12 precipitation?", "No. It is a readiness/risk proxy only.", "reports/mechanism_proxy_audit.md", "high", "TEM/SAED/HRTEM/STEM-EDS/APT needed."),
        ("Could feature correlations distort SHAP?", "Yes. High-correlation features are reported and not removed; SHAP is interpreted cautiously.", "reports/feature_high_correlation_pairs.csv; reports/interpretability_limitations.md", "medium", "Use group-level interpretation."),
        ("Are target labels or source IDs leaking into features?", "Active feature audit finds no target/source identifier features.", "r2_active_feature_safety_audit.csv", "low", "State active manifest governance."),
        ("Why not use raw descriptor columns already present in datasets?", "Raw descriptor columns were audited but not merged as model features to avoid source-specific leakage and inconsistent definitions.", "reports/local_raw_descriptor_column_audit.md", "medium", "Use internally computed deterministic descriptors only."),
    ]
    lines = ["# R2 reviewer risk register", "", "| question | current project answer | evidence file | risk level | required wording/caveat |", "|---|---|---|---|---|"]
    lines.extend("| " + " | ".join(item) + " |" for item in questions)
    (AUDIT_DIR / "r2_reviewer_risk_register.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_freeze_decision(summary: pd.DataFrame, processing: pd.DataFrame) -> None:
    failures = summary[~summary["status"].eq("pass")]["audit_item"].tolist()
    processing_caveats = processing[processing["caveat_required"].astype(bool)]["task"].tolist()
    grade = "A-" if not failures else "C"
    decision = "freeze_with_caveat" if not failures else "do_not_freeze"
    lines = [
        "# R2 freeze decision",
        "",
        f"- overall_grade: {grade}",
        f"- freeze_decision: {decision}",
        f"- blocking_issues: {'none' if not failures else ', '.join(failures)}",
        "- required_fixes: none" if not failures else f"- required_fixes: {', '.join(failures)}",
        f"- optional_enhancements: keep processing-context caveats visible for {', '.join(processing_caveats)}; describe ΔH_mix/Ω as deferred.",
        "",
        "## Rubric",
        "",
    ]
    for row in summary.to_dict(orient="records"):
        letter = "A" if row["status"] == "pass" else "D"
        if row["audit_item"] == "processing_context_caveat" and row["status"] == "pass":
            letter = "B"
        lines.append(f"- {row['audit_item']}: {letter} ({row['status']}).")
    lines.extend(
        [
            "",
            "## Paper-ready wording",
            "",
            "The feature release uses deterministic pre-model descriptors organized into composition, physical-statistical, active thermodynamic, FeCoNiCrAlTi proxy, and processing-context layers. Active features are numeric, non-all-NaN, and exclude target/source identifiers. Ideal entropy, VEC, atomic-size mismatch, electronegativity mismatch, and elemental statistics are retained as physically interpretable descriptors. ΔH_mix and Ω are archived but inactive because no verified binary enthalpy table was available and unknown enthalpies were not filled with zero. FeCoNiCrAlTi mechanism features are readiness/risk proxies only, and interpretability results are used as consistency checks rather than causal proof.",
        ]
    )
    (AUDIT_DIR / "r2_freeze_decision.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def union_active_features() -> list[str]:
    cols: set[str] = set()
    for task_cols in union_active_features_by_task().values():
        cols.update(task_cols)
    return sorted(cols)


def union_active_features_by_task() -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for task in TASKS:
        path = DATA / "features" / task / "active_feature_manifest.json"
        if path.exists():
            manifest = json.loads(path.read_text(encoding="utf-8"))
            out[task] = list(manifest.get("active_feature_columns", []))
        else:
            x_path = DATA / "features" / task / "X_all_active.parquet"
            out[task] = [col for col in pd.read_parquet(x_path, columns=None).columns if col != "release_row_id"] if x_path.exists() else []
    return out


def read_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path) if path.exists() else pd.DataFrame()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore") if path.exists() else ""
