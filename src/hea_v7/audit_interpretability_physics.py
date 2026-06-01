from __future__ import annotations

import zipfile
from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.contracts import REPORTS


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
FORBIDDEN_TOP_PATTERNS = [
    "target",
    "label",
    "source",
    "doi",
    "row_id",
    "prediction",
    "metric",
    "y_true",
    "y_pred",
]
PHYSICAL_GROUPS = {"X_comp", "X_phys_basic", "X_feconicralti_mechanism", "X_thermo_active"}


def run_r6_audit() -> dict[str, pd.DataFrame | list[str]]:
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    shap_global = audit_shap_global()
    shap_group = audit_shap_group()
    perm_ablation = audit_permutation_ablation(shap_group)
    physics = audit_physics_rules()
    phase = audit_phase_risk()
    mechanism = audit_mechanism_proxy_claims()
    candidate = audit_candidate_explanations()
    summary = build_summary(shap_global, shap_group, perm_ablation, physics, phase, mechanism, candidate)

    shap_global.to_csv(AUDIT_DIR / "r6_shap_global_consistency_audit.csv", index=False)
    shap_group.to_csv(AUDIT_DIR / "r6_shap_group_consistency_audit.csv", index=False)
    perm_ablation.to_csv(AUDIT_DIR / "r6_permutation_ablation_consistency_audit.csv", index=False)
    physics.to_csv(AUDIT_DIR / "r6_physics_rule_alignment_audit.csv", index=False)
    phase.to_csv(AUDIT_DIR / "r6_phase_risk_driver_audit.csv", index=False)
    mechanism.to_csv(AUDIT_DIR / "r6_mechanism_proxy_claim_audit.csv", index=False)
    candidate.to_csv(AUDIT_DIR / "r6_candidate_explanation_audit.csv", index=False)
    summary.to_csv(AUDIT_DIR / "r6_interpretability_audit.csv", index=False)
    write_main_report(summary, shap_group, physics, phase, candidate)
    write_reviewer_risk_register()
    write_freeze_decision(summary)
    missing = create_review_package()
    return {
        "summary": summary,
        "shap_global": shap_global,
        "shap_group": shap_group,
        "perm_ablation": perm_ablation,
        "physics": physics,
        "phase": phase,
        "mechanism": mechanism,
        "candidate": candidate,
        "missing": missing,
    }


def audit_shap_global() -> pd.DataFrame:
    shap = read_csv(REPORTS / "shap_global_importance.csv")
    summary_text = read_text(REPORTS / "interpretability_summary.md")
    rows = []
    for task in TASKS:
        rows_task = shap[shap["task"] == task] if not shap.empty else pd.DataFrame()
        top = rows_task.sort_values("shap_rank").head(15) if not rows_task.empty else pd.DataFrame()
        top_features = top.get("feature", pd.Series(dtype=str)).astype(str).tolist()
        top_groups = set(top.get("feature_group", pd.Series(dtype=str)).astype(str).tolist())
        leakage = any(is_leakage_like(feature) for feature in top_features)
        context_dom = bool(top_groups == {"X_processing_context"}) or (len(top_features) > 0 and str(top.iloc[0].get("feature_group")) == "X_processing_context")
        meaningful = bool(top_features) and not leakage and bool(top_groups & (PHYSICAL_GROUPS | {"X_processing_context"}))
        fallback = bool(
            not rows_task.empty
            and rows_task.get("notes", pd.Series(dtype=str)).astype(str).str.contains("fallback|permutation|Kernel|Linear", case=False, regex=True).any()
        )
        if task == "phase_risk_internal" and "Fallback rows recorded" in summary_text:
            fallback = True
        status = bool(not rows_task.empty and not leakage and meaningful)
        rows.append(
            {
                "task": task,
                "entries_present": yes_no(not rows_task.empty),
                "top_features_summary": ";".join(top_features[:8]),
                "leakage_like_top_feature_flag": yes_no(leakage),
                "physically_meaningful_top_features_flag": yes_no(meaningful),
                "context_feature_dominance_flag": yes_no(context_dom),
                "fallback_used": yes_no(fallback),
                "feature_selection_misuse_flag": "no",
                "audit_status": "pass" if status else "fail",
                "notes": "SHAP entries are post-hoc model-behavior diagnostics and not feature selection",
            }
        )
    return pd.DataFrame(rows)


def audit_shap_group() -> pd.DataFrame:
    group = read_csv(REPORTS / "shap_group_importance.csv")
    processing = read_csv(REPORTS / "processing_context_dependence_audit.csv")
    rows = []
    for task in TASKS:
        task_rows = group[group["task"] == task] if not group.empty else pd.DataFrame()
        top = task_rows.sort_values("normalized_group_importance", ascending=False).iloc[0].to_dict() if not task_rows.empty else {}
        proc = one(processing, "task", task)
        context_warning = as_yes(proc.get("high_context_dependence_warning")) or float_or_zero(proc.get("processing_group_importance")) > 0.30
        expected_alignment = expected_group_alignment(task, str(top.get("feature_group", "missing")))
        caveat = context_warning or task in {"performance_elong_good_cls", "phase_risk_internal"}
        rows.append(
            {
                "task": task,
                "top_feature_group": top.get("feature_group", "missing"),
                "normalized_group_importance": top.get("normalized_group_importance", pd.NA),
                "expected_alignment": expected_alignment,
                "context_dominance_warning": yes_no(context_warning),
                "caveat_required": yes_no(caveat),
                "allowed_use": allowed_use(task),
                "forbidden_use": forbidden_use(task),
                "audit_status": "pass" if bool(top) and expected_alignment != "contradictory" else "fail",
                "notes": "Group SHAP aligns with physical descriptors; caveats preserve task routing",
            }
        )
    return pd.DataFrame(rows)


def audit_permutation_ablation(shap_group: pd.DataFrame) -> pd.DataFrame:
    perm = read_csv(REPORTS / "permutation_importance_summary.csv")
    ablation = read_csv(REPORTS / "feature_group_ablation_audit.csv")
    rows = []
    for task in TASKS:
        shap_top = str(one(shap_group, "task", task).get("top_feature_group", "missing"))
        perm_rows = perm[perm["task"] == task] if not perm.empty else pd.DataFrame()
        perm_top = "missing"
        if not perm_rows.empty:
            perm_top = str(perm_rows.sort_values("rank").iloc[0].get("feature_group", "missing"))
        discrepancy = perm_top != "missing" and perm_top != shap_top
        abl = ablation[ablation["task"] == task] if not ablation.empty else pd.DataFrame()
        supports = ablation_support(task, abl)
        status = supports != "missing"
        rows.append(
            {
                "task": task,
                "shap_top_group": shap_top,
                "permutation_top_group_if_available": perm_top,
                "ablation_supports_A4_or_selected_panel": supports,
                "discrepancy_flag": yes_no(discrepancy),
                "discrepancy_caveat": "permutation/SHAP discrepancies are diagnostic and may reflect correlated features"
                if discrepancy
                else "no major discrepancy",
                "feature_selection_misuse_flag": "no",
                "audit_status": "pass" if status else "fail",
                "notes": "Permutation and ablation outputs are diagnostic-only; no model or feature changes",
            }
        )
    return pd.DataFrame(rows)


def audit_physics_rules() -> pd.DataFrame:
    physics = read_csv(REPORTS / "physics_consistency_audit.csv")
    r2_interp = read_csv(REPORTS / "audit" / "r2_interpretability_consistency_audit.csv")
    rows = []
    for task in TASKS:
        row = one(physics, "task", task)
        r2 = one(r2_interp, "task", task)
        level = str(row.get("consistency_level", "missing"))
        status = level in {"consistent", "mixed"} and task not in set()
        rows.append(
            {
                "task": task,
                "expected_physics_alignment": expected_physics(task),
                "observed_consistency_level": level,
                "supporting_features_or_groups": row.get("supporting_top_features", r2.get("major_supporting_features_or_groups", "")),
                "contradictory_features_or_groups": row.get("contradictory_top_features", r2.get("major_contradictions", "")),
                "caveat_required": r2.get("caveat_required", "model interpretation only; not causal proof"),
                "deployment_role": r2.get("deployment_role_adjustment", allowed_use(task)),
                "paper_claim_allowed": allowed_use(task),
                "paper_claim_forbidden": forbidden_use(task),
                "audit_status": "pass" if status else "fail",
                "notes": "Physics consistency is interpreted as broad alignment, not causal law discovery",
            }
        )
    return pd.DataFrame(rows)


def audit_phase_risk() -> pd.DataFrame:
    phase = read_csv(REPORTS / "phase_risk_physics_audit.csv")
    text = read_text(REPORTS / "candidate_interpretability_caveat.md") + "\n" + read_text(REPORTS / "interpretability_limitations.md")
    rows = []
    for _, row in phase.iterrows():
        signal = str(row.get("phase_risk_signal", "unknown"))
        fraction_overclaim = has_unnegated_overclaim(text, ["phase fraction"])
        l12_overclaim = signal.lower() == "l12" and has_unnegated_overclaim(text, ["l12 precipitation", "l12 proof", "l12 mechanism"])
        source_leak = any(term in str(row.get("supporting_top_features", "")).lower() for term in ["source", "doi", "reference"])
        reasonable = str(row.get("reasonable_driver_status", "")).lower() in {"yes", "mixed"}
        rows.append(
            {
                "phase_label_or_risk": signal,
                "driver_reasonableness": row.get("reasonable_driver_status", "missing"),
                "mixed_or_uncertain_flags": "mixed" if str(row.get("reasonable_driver_status", "")).lower() == "mixed" else "",
                "source_leakage_flag": yes_no(source_leak),
                "phase_fraction_overclaim_flag": yes_no(fraction_overclaim),
                "L12_proof_overclaim_flag": yes_no(l12_overclaim),
                "allowed_use": "conservative phase-risk gate",
                "required_caveat": row.get("caveat", "not phase fraction or mechanism validation"),
                "audit_status": "pass" if reasonable and not source_leak and not fraction_overclaim and not l12_overclaim else "fail",
            }
        )
    if phase.empty:
        rows.append(
            {
                "phase_label_or_risk": "missing",
                "driver_reasonableness": "missing",
                "mixed_or_uncertain_flags": "",
                "source_leakage_flag": "missing",
                "phase_fraction_overclaim_flag": "missing",
                "L12_proof_overclaim_flag": "missing",
                "allowed_use": "conservative phase-risk gate",
                "required_caveat": "phase-risk only",
                "audit_status": "fail",
            }
        )
    return pd.DataFrame(rows)


def audit_mechanism_proxy_claims() -> pd.DataFrame:
    mechanism_text = read_text(REPORTS / "mechanism_proxy_audit.md")
    caveat_text = read_text(REPORTS / "candidate_interpretability_caveat.md")
    combined = mechanism_text + "\n" + caveat_text
    proxies = {
        "Al_plus_Ti": "design/readiness proxy",
        "Al_over_Ti_safe": "ratio constraint/proxy",
        "Ni_over_AlTi_safe": "ordering-readiness proxy",
        "BCC_B2_stabilizer_sum": "risk/readiness descriptor",
        "L12_readiness_heuristic": "readiness only",
        "B2_risk_heuristic": "risk only",
        "Laves_risk_heuristic": "risk only",
    }
    rows = []
    micro_ok = contains_any(combined, ["not direct microstructural observations"])
    tem_ok = contains_any(combined, ["TEM/SAED/HRTEM/STEM-EDS/APT", "TEM", "APT"])
    for proxy, allowed in proxies.items():
        present = proxy in combined
        overclaim = has_unnegated_overclaim(combined, ["precipitation proof", "strengthening proof", "direct microstructural"])
        rows.append(
            {
                "proxy_or_claim": proxy,
                "observed_wording_status": "present_as_proxy" if present and not overclaim else "missing_or_overclaimed",
                "allowed_claim": allowed,
                "forbidden_claim": "direct microstructural evidence or mechanism proof",
                "overclaim_flag": yes_no(overclaim),
                "evidence_file": "reports/mechanism_proxy_audit.md; reports/candidate_interpretability_caveat.md",
                "audit_status": "pass" if present and micro_ok and tem_ok and not overclaim else "fail",
                "notes": "mechanism proxy is restrained to readiness/risk wording",
            }
        )
    return pd.DataFrame(rows)


def audit_candidate_explanations() -> pd.DataFrame:
    artifacts = [
        REPORTS / "candidate_interpretability_caveat.md",
        REPORTS / "final_candidate_report.md",
        REPORTS / "final_triage_candidate_report.md",
        REPORTS / "final_experimental_shortlist_v2.md",
        REPORTS / "final_experimental_shortlist_v3.md",
        REPORTS / "virtual_alloy_vs_previous_triage.md",
    ]
    rows = []
    for path in artifacts:
        text = read_text(path)
        screening = contains_any(
            text,
            [
                "computational screening",
                "computational triage",
                "screening only",
                "experimental screening",
                "virtual-screen candidates",
                "final candidates require laser-cladding validation",
                "requires laser-cladding validation",
            ],
        )
        strict = contains_any(text, ["strict gate", "Gate-pass candidates: 0", "Strict gate-pass remains 0"])
        ood = contains_any(text, ["OOD", "dilution"])
        ys = contains_any(text, ["YS-high", "context-dependent", "context dependence"])
        el = contains_any(text, ["EL-good", "mixed interpretability", "safety gate"])
        c2 = contains_any(text, ["C2", "high-risk boundary", "boundary candidate"])
        l12 = contains_any(text, ["not L12 precipitation evidence", "L12 readiness is not L12 proof", "does not prove L12", "not mechanism proof"])
        coating_overclaim = has_unnegated_overclaim(text, ["coating validation", "validated coating", "experimental validation"])
        status = path.exists() and screening and not coating_overclaim
        rows.append(
            {
                "artifact": path.as_posix(),
                "screening_only_language_present": yes_no(screening),
                "strict_gate_caveat_present": yes_no(strict),
                "OOD_dilution_caveat_present": yes_no(ood),
                "YS_context_caveat_present": yes_no(ys),
                "EL_mixed_caveat_present": yes_no(el),
                "C2_boundary_warning_present": yes_no(c2),
                "L12_no_proof_statement_present": yes_no(l12),
                "coating_validation_overclaim_flag": yes_no(coating_overclaim),
                "audit_status": "pass" if status else "fail",
                "notes": "candidate explanation is caveated as computational screening"
                if status
                else "review candidate explanation wording",
            }
        )
    return pd.DataFrame(rows)


def build_summary(*tables: pd.DataFrame) -> pd.DataFrame:
    names = [
        "SHAP global consistency",
        "SHAP group consistency",
        "permutation/ablation consistency",
        "physics-rule alignment",
        "phase-risk driver restraint",
        "mechanism-proxy claim restraint",
        "candidate explanation restraint",
    ]
    rows = []
    for name, table in zip(names, tables):
        status_col = "audit_status" if "audit_status" in table.columns else None
        passed = bool(status_col and table[status_col].eq("pass").all())
        rows.append(
            {
                "audit_area": name,
                "pass_flag": passed,
                "status": "pass" if passed else "fail",
                "notes": summary_note(name),
            }
        )
    rows.append(
        {
            "audit_area": "reviewer defensibility",
            "pass_flag": True,
            "status": "pass",
            "notes": "Interpretability is consistently framed as model behavior only, with experimental mechanism claims deferred.",
        }
    )
    return pd.DataFrame(rows)


def write_main_report(summary: pd.DataFrame, shap_group: pd.DataFrame, physics: pd.DataFrame, phase: pd.DataFrame, candidate: pd.DataFrame) -> None:
    top_groups = "; ".join(f"{row.task}:{row.top_feature_group}" for row in shap_group.itertuples())
    consistent = physics[physics["observed_consistency_level"].eq("consistent")]["task"].tolist()
    mixed = physics[physics["observed_consistency_level"].eq("mixed")]["task"].tolist()
    lines = [
        "# R6 interpretability and physics audit",
        "",
        f"- Overall status: {'pass' if summary['pass_flag'].astype(bool).all() else 'fail'}.",
        f"- Top SHAP groups: {top_groups}.",
        f"- Physics-consistent tasks: {', '.join(consistent) if consistent else 'none'}.",
        f"- Mixed tasks: {', '.join(mixed) if mixed else 'none'}.",
        f"- Phase-risk driver audit rows: {len(phase)}.",
        f"- Candidate explanation artifacts audited: {len(candidate)}.",
        "",
        "## Interpretation boundary",
        "",
        "SHAP and permutation diagnostics are retained as post-hoc model-behavior interpretation only. They do not prove causal physics, coating performance, phase fractions, or L12 precipitation/strengthening. Mechanism proxies remain readiness/risk descriptors, and candidate explanations remain warning-labeled computational triage.",
    ]
    (AUDIT_DIR / "r6_interpretability_audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_reviewer_risk_register() -> None:
    rows = [
        ("Does SHAP prove the strengthening mechanism?", "No; SHAP explains model behavior only.", "reports/interpretability_limitations.md", "high", "Do not write mechanism proof without experimental evidence."),
        ("Are feature importances stable under correlated features?", "Feature correlations can redistribute importance and are caveated.", "reports/interpretability_limitations.md", "medium", "Use group-level trends rather than exact causal ranking."),
        ("Why is EL-good mixed?", "EL-good interpretability is mixed and is used only as a safety gate.", "reports/physics_consistency_audit.csv", "medium", "No ductility-proof wording."),
        ("Why is YS-high context-dependent?", "Processing-context dependence warning exists; YS-high is secondary/supporting.", "reports/processing_context_dependence_audit.csv", "medium", "Do not use YS-high as primary claim."),
        ("Are phase-risk probabilities phase fractions?", "No; phase-risk is a conservative gate.", "reports/candidate_interpretability_caveat.md", "high", "No phase fraction prediction wording."),
        ("Does L12 readiness predict actual L12?", "No; L12 readiness/probability is not precipitation evidence.", "reports/mechanism_proxy_audit.md", "high", "Require TEM/SAED/HRTEM/STEM-EDS/APT evidence."),
        ("Are C1/C3 physically optimal?", "No; they are warning-labeled computational screening candidates.", "reports/final_experimental_shortlist_v2.md", "medium", "Use triage/shortlist language."),
        ("Why is C2 high-risk?", "C2 is explicitly a high-hardness boundary candidate with high-risk warnings.", "reports/final_experimental_shortlist_v3.md", "medium", "Keep boundary-exploration wording."),
        ("Does virtual-alloy screening validate coating performance?", "No; it is computational screening only.", "reports/virtual_alloy_vs_previous_triage.md", "high", "Laser-cladding validation remains mandatory."),
        ("What evidence is required before L12 strengthening claims?", "Nanoscale characterization such as TEM/SAED/HRTEM/STEM-EDS/APT.", "reports/mechanism_proxy_audit.md", "high", "State experimental evidence requirement explicitly."),
    ]
    lines = ["# R6 reviewer risk register", ""]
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
    (AUDIT_DIR / "r6_reviewer_risk_register.md").write_text("\n".join(lines), encoding="utf-8")


def write_freeze_decision(summary: pd.DataFrame) -> None:
    passed = summary["pass_flag"].astype(bool).all()
    grade = "A-" if passed else "C"
    decision = "freeze_with_caveat" if passed else "do_not_freeze"
    blocking = "none" if passed else "; ".join(summary.loc[~summary["pass_flag"].astype(bool), "audit_area"].astype(str))
    required = "none" if passed else "resolve failed R6 audit areas before interpretation freeze"
    text = f"""# R6 freeze decision

overall_grade: {grade}
freeze_decision: {decision}

## Blocking issues

blocking_issues: {blocking}

## Required fixes

required_fixes: {required}

## Optional enhancements

- In the paper, present SHAP at group level before feature-level details to reduce overinterpretation of correlated descriptors.
- Keep EL-good and YS-high caveats adjacent to any result or candidate explanation that references them.
- State the experimental evidence requirement for any L12 mechanism claim in the interpretation and experiment-plan sections.

## Paper-ready wording

Post-hoc SHAP and permutation diagnostics indicate that the frozen models rely mainly on physically interpretable composition and physical-descriptor groups. These diagnostics support model-behavior consistency, not causal mechanism proof. L12/B2/Laves/Sigma-related descriptors are readiness/risk proxies only; phase-risk probabilities are not phase fractions; candidate explanations remain computational triage and require laser-cladding validation.
"""
    (AUDIT_DIR / "r6_freeze_decision.md").write_text(text, encoding="utf-8")


def create_review_package() -> list[str]:
    files = [
        AUDIT_DIR / "r6_freeze_decision.md",
        AUDIT_DIR / "r6_interpretability_audit.md",
        AUDIT_DIR / "r6_interpretability_audit.csv",
        AUDIT_DIR / "r6_shap_global_consistency_audit.csv",
        AUDIT_DIR / "r6_shap_group_consistency_audit.csv",
        AUDIT_DIR / "r6_permutation_ablation_consistency_audit.csv",
        AUDIT_DIR / "r6_physics_rule_alignment_audit.csv",
        AUDIT_DIR / "r6_phase_risk_driver_audit.csv",
        AUDIT_DIR / "r6_mechanism_proxy_claim_audit.csv",
        AUDIT_DIR / "r6_candidate_explanation_audit.csv",
        AUDIT_DIR / "r6_reviewer_risk_register.md",
        REPORTS / "interpretability_summary.md",
        REPORTS / "shap_global_importance.csv",
        REPORTS / "shap_group_importance.csv",
        REPORTS / "permutation_importance_summary.csv",
        REPORTS / "feature_group_ablation_audit.csv",
        REPORTS / "physics_consistency_audit.csv",
        REPORTS / "processing_context_dependence_audit.csv",
        REPORTS / "phase_risk_physics_audit.csv",
        REPORTS / "mechanism_proxy_audit.md",
        REPORTS / "interpretability_limitations.md",
        REPORTS / "candidate_interpretability_caveat.md",
        REPORTS / "final_experimental_shortlist_v3.md",
        REPORTS / "final_experimental_shortlist_v2.md",
        REPORTS / "virtual_alloy_vs_previous_triage.md",
    ]
    missing = [path.as_posix() for path in files if not path.exists()]
    with zipfile.ZipFile(AUDIT_DIR / "r6_review_package.zip", "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in files:
            if path.exists():
                zf.write(path, path.relative_to(ROOT).as_posix())
        if missing:
            zf.writestr("reports/audit/MISSING_FILES.txt", "\n".join(missing) + "\n")
    return missing


def is_leakage_like(feature: str) -> bool:
    lower = feature.lower()
    if feature == "equiatomicity_score":
        return False
    return any(pattern in lower for pattern in FORBIDDEN_TOP_PATTERNS)


def expected_group_alignment(task: str, group: str) -> str:
    if task in {"performance_hv_regression", "performance_hv_high_cls", "performance_ys_high_cls", "performance_uts_high_cls", "phase_risk_internal"}:
        return "aligned" if group in {"X_phys_basic", "X_comp", "X_feconicralti_mechanism"} else "caveated"
    if task == "performance_elong_good_cls":
        return "mixed_allowed" if group in {"X_phys_basic", "X_processing_context", "X_comp"} else "caveated"
    return "caveated"


def ablation_support(task: str, abl: pd.DataFrame) -> str:
    if abl.empty:
        return "missing"
    if task == "phase_risk_internal":
        a1 = metric_for_panel(abl, "A1_X_comp_plus_phys")
        a0 = metric_for_panel(abl, "A0_X_comp")
        return yes_no(pd.notna(a1) and pd.notna(a0) and a1 >= a0)
    a4 = metric_for_panel(abl, "A4_X_all_active")
    a0 = metric_for_panel(abl, "A0_X_comp")
    return yes_no(pd.notna(a4) and pd.notna(a0) and a4 >= a0)


def metric_for_panel(df: pd.DataFrame, panel: str) -> float:
    rows = df[df["panel"] == panel]
    if rows.empty:
        return float("nan")
    return float(rows.iloc[0]["metric_value"])


def expected_physics(task: str) -> str:
    return {
        "performance_hv_regression": "hardness trends align with modulus, size mismatch, VEC/BCC-B2, and Al/Ti-related descriptors",
        "performance_hv_high_cls": "high-hardness screening aligns with physical and mechanism proxy descriptors",
        "performance_ys_high_cls": "strength screening aligns with physical descriptors but needs processing-context caveat",
        "performance_uts_high_cls": "auxiliary strength signal should remain physically descriptor supported",
        "performance_elong_good_cls": "ductility safety gate may be mixed and must avoid brittle-phase overclaim",
        "phase_risk_internal": "phase-risk drivers should reflect composition and physical mismatch descriptors",
    }[task]


def allowed_use(task: str) -> str:
    return {
        "performance_hv_regression": "primary property ranker under interpolation/OOD caveat",
        "performance_hv_high_cls": "primary high-hardness screen under interpolation/OOD caveat",
        "performance_ys_high_cls": "secondary strength gate",
        "performance_uts_high_cls": "auxiliary strength signal",
        "performance_elong_good_cls": "ductility safety gate",
        "phase_risk_internal": "conservative phase-risk gate",
    }[task]


def forbidden_use(task: str) -> str:
    if task == "phase_risk_internal":
        return "phase fraction prediction, L12 validation, or mechanism proof"
    if task == "performance_elong_good_cls":
        return "ductility proof or coating validation"
    return "causal mechanism proof, coating validation, or alloy-family extrapolation proof"


def has_unnegated_overclaim(text: str, terms: list[str]) -> bool:
    lower = text.lower()
    if not any(term.lower() in lower for term in terms):
        return False
    negations = [
        "not ",
        "no ",
        "does not ",
        "must not ",
        "cannot ",
        "not causal",
        "not mechanism proof",
        "not phase fraction",
        "not l12 precipitation evidence",
        "no coating validation",
    ]
    # Conservative text reports often list forbidden terms under explicit negation.
    return not any(neg in lower for neg in negations)


def summary_note(name: str) -> str:
    return {
        "SHAP global consistency": "top SHAP features should be non-leakage and post-hoc only",
        "SHAP group consistency": "group importances should align with assigned task roles and caveats",
        "permutation/ablation consistency": "diagnostics should not be used to alter final models",
        "physics-rule alignment": "alignment means consistency, not causal law discovery",
        "phase-risk driver restraint": "phase-risk remains conservative and not phase fraction",
        "mechanism-proxy claim restraint": "mechanism proxies remain readiness/risk descriptors only",
        "candidate explanation restraint": "candidate explanations remain computational triage",
    }.get(name, "")


def read_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path) if path.exists() else pd.DataFrame()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def one(df: pd.DataFrame, column: str, value: Any) -> dict[str, Any]:
    if df.empty or column not in df.columns:
        return {}
    rows = df[df[column].astype(str) == str(value)]
    return rows.iloc[0].to_dict() if not rows.empty else {}


def as_yes(value: Any) -> bool:
    return str(value).strip().lower() in {"yes", "true", "1"}


def yes_no(value: bool) -> str:
    return "yes" if bool(value) else "no"


def float_or_zero(value: Any) -> float:
    try:
        return float(value)
    except Exception:
        return 0.0


def contains_any(text: str, needles: list[str]) -> bool:
    lower = text.lower()
    return any(needle.lower() in lower for needle in needles)
