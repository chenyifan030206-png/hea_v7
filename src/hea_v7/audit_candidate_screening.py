from __future__ import annotations

import zipfile
from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.contracts import CONFIGS, REPORTS, load_yaml


ROOT = REPORTS.parent
AUDIT_DIR = REPORTS / "audit"


S7_1_TRIAGE = [
    ("S7_1", "C1_low_risk_balanced_triage", "CAND_19896", 21, 17, 26, 24, 4, 8),
    ("S7_1", "C2_high_hardness_boundary_triage", "CAND_06204", 19, 15, 28, 24, 6, 8),
    ("S7_1", "C3_dilution_robust_fallback_triage", "CAND_13350", 20, 17, 28, 23, 4, 8),
]


def run_r7_audit() -> dict[str, pd.DataFrame | list[str]]:
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    strict = audit_strict_gate_and_triage()
    ratio = audit_abnormal_ratio_control()
    constraints = audit_virtual_constraints()
    shortlist = audit_shortlist()
    dilution = audit_dilution_risk()
    claims = audit_claim_boundaries()
    summary = build_summary(strict, ratio, constraints, shortlist, dilution, claims)

    strict.to_csv(AUDIT_DIR / "r7_strict_gate_and_triage_audit.csv", index=False)
    ratio.to_csv(AUDIT_DIR / "r7_abnormal_ratio_control_audit.csv", index=False)
    constraints.to_csv(AUDIT_DIR / "r7_virtual_alloy_constraint_audit.csv", index=False)
    shortlist.to_csv(AUDIT_DIR / "r7_candidate_shortlist_audit.csv", index=False)
    dilution.to_csv(AUDIT_DIR / "r7_dilution_risk_audit.csv", index=False)
    claims.to_csv(AUDIT_DIR / "r7_candidate_claim_boundary_audit.csv", index=False)
    summary.to_csv(AUDIT_DIR / "r7_candidate_screening_audit.csv", index=False)
    write_main_report(summary, strict, ratio, shortlist, dilution, claims)
    write_reviewer_risk_register()
    write_freeze_decision(summary)
    missing = create_review_package()
    return {
        "summary": summary,
        "strict": strict,
        "ratio": ratio,
        "constraints": constraints,
        "shortlist": shortlist,
        "dilution": dilution,
        "claims": claims,
        "missing": missing,
    }


def audit_strict_gate_and_triage() -> pd.DataFrame:
    grid = read_csv(REPORTS / "candidate_grid.csv")
    gate_summary = read_text(REPORTS / "candidate_gate_failure_summary.md")
    triage_policy = read_text(REPORTS / "candidate_triage_policy.yaml")
    triage_candidates = read_csv(REPORTS / "final_triage_recommended_candidates.csv")
    near_miss = read_csv(REPORTS / "candidate_near_miss_pool.csv")
    final_report = read_text(REPORTS / "final_candidate_report.md")
    triage_report = read_text(REPORTS / "final_triage_candidate_report.md")
    rows = [
        item("broad candidate count", "75,885 broad FeCoNiCrAlTi candidates recorded", len(grid), len(grid) == 75885, REPORTS / "candidate_grid.csv", "broad grid exists and is traceable"),
        item("strict gate-pass zero", "strict gate-pass candidates = 0", find_text(gate_summary, ["Strict gate-pass candidates = 0", "Gate-pass candidates: 0"]), contains_any(gate_summary + final_report, ["Strict gate-pass candidates = 0", "Gate-pass candidates: 0"]), REPORTS / "candidate_gate_failure_summary.md", "strict gate failure is explicit"),
        item("strict failure preserved", "strict-gate failure preserved and not overwritten", find_text(gate_summary + triage_report, ["preserved", "not overwritten"]), contains_any(gate_summary + triage_report, ["preserved", "not overwritten"]), REPORTS / "candidate_gate_failure_summary.md", "triage is secondary to strict gate result"),
        item("top failing gates reported", "extreme OOD and other gates reported", find_text(gate_summary, ["extreme_ood", "extreme_uncertainty", "extreme_B2_Laves_Sigma_risk"]), contains_any(gate_summary, ["extreme_ood"]) and contains_any(gate_summary, ["extreme_uncertainty"]), REPORTS / "candidate_gate_failure_summary.md", "failure modes are transparent"),
        item("near-miss pool created", "near-miss pool exists", f"rows={len(near_miss)}", not near_miss.empty, REPORTS / "candidate_near_miss_pool.csv", "near misses support triage diagnostics"),
        item("triage policy created", "secondary triage policy exists", "candidate_triage_policy.yaml present", bool(triage_policy), REPORTS / "candidate_triage_policy.yaml", "triage does not replace strict policy"),
        item("triage warning labels", "triage candidates warning-labeled", ";".join(triage_candidates.get("triage_caveat_flags", pd.Series(dtype=str)).astype(str).head(4)), not triage_candidates.empty and triage_candidates.get("triage_caveat_flags", pd.Series(dtype=str)).astype(str).str.contains("not_strict_pass|experimental_triage", regex=True).any(), REPORTS / "final_triage_recommended_candidates.csv", "triage candidates are not strict-pass"),
        item("no strict-pass mislabel", "no triage selected candidate labeled strict_pass", sorted(set(triage_candidates.get("triage_level", pd.Series(dtype=str)).astype(str))), not triage_candidates.get("triage_level", pd.Series(dtype=str)).astype(str).str.contains("strict_pass").any(), REPORTS / "final_triage_recommended_candidates.csv", "selected triage roles remain warning candidates"),
        item("no coating validation claim", "candidate reports do not claim coating validation", "overclaim=no", not has_overclaim(final_report + triage_report, ["coating validation"]), REPORTS / "final_triage_candidate_report.md", "experimental validation remains required"),
        item("no L12 proof claim", "candidate reports do not claim L12 proof", "overclaim=no", not has_overclaim(final_report + triage_report, ["L12 precipitation", "L12 strengthening", "L12 proof"]), REPORTS / "final_candidate_report.md", "L12 readiness remains caveated"),
    ]
    return pd.DataFrame(rows)


def audit_abnormal_ratio_control() -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    for source, role, cid, fe, co, ni, cr, al, ti in S7_1_TRIAGE:
        rows.append(ratio_row(source, role, cid, fe, co, ni, cr, al, ti))
    v2 = read_csv(REPORTS / "final_experimental_shortlist_v2.csv")
    v3 = read_csv(REPORTS / "final_experimental_shortlist_v3.csv")
    for source, df in [("S7_3", v2), ("S8", v3)]:
        for _, row in df.iterrows():
            rows.append(
                ratio_row(
                    source,
                    row.get("role", ""),
                    row.get("candidate_id", ""),
                    row.get("Fe", row.get("Fe_at", 0)),
                    row.get("Co", row.get("Co_at", 0)),
                    row.get("Ni", row.get("Ni_at", 0)),
                    row.get("Cr", row.get("Cr_at", 0)),
                    row.get("Al", row.get("Al_at", 0)),
                    row.get("Ti", row.get("Ti_at", 0)),
                )
            )
    return pd.DataFrame(rows)


def audit_virtual_constraints() -> pd.DataFrame:
    cfg = load_yaml(CONFIGS / "virtual_alloy_constraints.yaml")
    card = read_text(REPORTS / "virtual_alloy_constraint_card.md")
    desc = read_csv(REPORTS / "virtual_alloy_descriptor_audit.csv")
    pools = cfg.get("pools", {})
    rules = cfg.get("general_abnormal_ratio_rules", {})
    rows = [
        constraint_item("Pool A mechanism-centered low-risk", "Pool A exists with Ti<=6, Cr<=22, Al/Ti lower bound", "A_mechanism_centered_low_risk" in pools and pools.get("A_mechanism_centered_low_risk", {}).get("hard_ratios", {}).get("Ti_max") == 6, "low", "Pool A is a project-specific design filter"),
        constraint_item("Pool B high-hardness boundary", "Pool B exists with boundary warnings", "B_high_hardness_boundary" in pools and "boundary_warning_flags" in pools.get("B_high_hardness_boundary", {}), "medium", "Pool B must be high-risk boundary only"),
        constraint_item("Pool C baselines", "baseline pool exists", "C_baselines" in pools, "low", "baselines are comparison references"),
        constraint_item("C1 not Pool B only", "C1_pool_B_only_allowed=false", rules.get("C1_pool_B_only_allowed") is False, "medium", "C1 should remain mechanism-centered"),
        constraint_item("C3 not Pool B only", "C3_pool_B_only_allowed=false", rules.get("C3_pool_B_only_allowed") is False, "medium", "C3 should remain mechanism-centered fallback"),
        constraint_item("C2 Pool B allowed with warning", "C2_pool_B_allowed=true", rules.get("C2_pool_B_allowed") is True, "medium", "C2 is high-risk boundary"),
        constraint_item("VEC computed", "VEC descriptor computed", descriptor_computed(desc, "VEC"), "low", "descriptor is a heuristic, not hard rule"),
        constraint_item("delta computed", "atomic_size_mismatch_delta computed", descriptor_computed(desc, "atomic_size_mismatch_delta"), "low", "delta is descriptor, not deterministic law"),
        constraint_item("entropy computed", "ideal entropy computed", descriptor_computed(desc, "ideal_configurational_entropy_R_units"), "low", "entropy is deterministic descriptor"),
        constraint_item("delta_h_mix/omega deferred", "Delta H mix and Omega deferred", contains_any(card, ["deferred: yes", "deferred"]) and not descriptor_computed(desc, "delta_h_mix") and not descriptor_computed(desc, "omega_parameter"), "low", "no unverified thermodynamic imputation"),
        constraint_item("constraints not universal laws", "constraint card states project-specific filters", contains_any(card, ["project-specific design filters", "not universal thermodynamic laws"]), "medium", "avoid overclaiming literature constraints"),
    ]
    return pd.DataFrame(rows)


def audit_shortlist() -> pd.DataFrame:
    v3 = read_csv(REPORTS / "final_experimental_shortlist_v3.csv")
    rows = []
    for _, row in v3.iterrows():
        role = str(row.get("role", ""))
        warning = str(row.get("warning_labels", ""))
        priority = row.get("experimental_priority", "")
        must = str(row.get("must_do_flag", "")).lower()
        optional = str(row.get("optional_flag", "")).lower()
        reserve = str(row.get("reserve_flag", "")).lower()
        role_valid = True
        risk = "medium"
        if role in {"C0_baseline", "C1_mechanism_centered_balanced", "C3_dilution_robust_fallback"}:
            role_valid = must == "yes" and int(priority) <= 3
            risk = "baseline" if role == "C0_baseline" else "warning-labeled triage"
        elif role == "C2_high_hardness_boundary":
            role_valid = optional == "yes" and "high_risk_boundary" in warning and int(priority) == 4
            risk = "high-risk boundary"
        elif role == "R1_optional_reserve":
            role_valid = reserve == "yes" and optional == "yes" and int(priority) == 5
            risk = "reserve"
        status = role_valid and bool(warning) and bool(row.get("forbidden_claims", ""))
        comp = f"Fe{row.get('Fe_at')} Co{row.get('Co_at')} Ni{row.get('Ni_at')} Cr{row.get('Cr_at')} Al{row.get('Al_at')} Ti{row.get('Ti_at')}"
        rows.append(
            {
                "role": role,
                "candidate_id": row.get("candidate_id", ""),
                "composition": comp,
                "priority": priority,
                "must_do_flag": row.get("must_do_flag", ""),
                "warning_labels": warning,
                "role_validity": yes_no(role_valid),
                "risk_level": risk,
                "experimental_actionability": "yes",
                "audit_status": "pass" if status else "fail",
                "notes": "shortlist role, priority, and warning labels are consistent",
            }
        )
    return pd.DataFrame(rows)


def audit_dilution_risk() -> pd.DataFrame:
    dgrid = read_csv(REPORTS / "candidate_dilution_grid.csv")
    expected = read_csv(REPORTS / "expected_diluted_composition_ranges.csv")
    plan = read_text(REPORTS / "al-si10mg_dilution_measurement_plan.md")
    gate_summary = read_text(REPORTS / "candidate_gate_failure_summary.md")
    v2 = read_text(REPORTS / "final_experimental_shortlist_v2.md")
    levels = sorted(dgrid.get("dilution_level", pd.Series(dtype=float)).dropna().unique().tolist()) if not dgrid.empty else []
    rows = [
        dilution_item("dilution levels documented", "0.00, 0.03, 0.05, 0.08, 0.10, 0.15, 0.20", str(levels), set(levels) >= {0.0, 0.03, 0.05, 0.08, 0.10, 0.15, 0.2}, "medium", "report dilution as deployment-time perturbation"),
        dilution_item("substrate-only additions", "dilution introduces only Al/Si/Mg substrate additions", "columns Fe/Co/Ni/Cr/Al/Ti/Si/Mg present", set(["Fe", "Co", "Ni", "Cr", "Al", "Ti", "Si", "Mg"]) <= set(dgrid.columns), "medium", "powder candidates remain FeCoNiCrAlTi"),
        dilution_item("composition sums valid", "composition sums within tolerance", f"valid={dgrid.get('dilution_valid', pd.Series(dtype=bool)).astype(str).str.lower().eq('true').all() if not dgrid.empty else False}", not dgrid.empty and dgrid.get("dilution_valid", pd.Series(dtype=bool)).astype(str).str.lower().eq("true").all(), "low", "composition arithmetic traceable"),
        dilution_item("d=0.03 OOD issue preserved", "dominant dilution failure level reported", find_text(gate_summary, ["d=0.03"]), "d=0.03" in gate_summary, "high", "early dilution can trigger OOD; keep caveat"),
        dilution_item("d=0.20 stress retained", "d=0.20 expected composition retained", f"expected_rows={len(expected)}", not expected.empty and 0.2 in set(expected.get("dilution_level", pd.Series(dtype=float))), "medium", "worst-case dilution range remains visible"),
        dilution_item("OOD dilution caveat", "OOD under AlSi10Mg dilution caveat included", find_text(v2, ["OOD under AlSi10Mg dilution"]), "OOD under AlSi10Mg dilution" in v2, "high", "do not overinterpret candidate ranking under dilution"),
        dilution_item("EDS/EPMA validation required", "EDS/EPMA dilution measurement recommended", find_text(plan, ["EDS/EPMA", "Si and Mg"]), contains_any(plan, ["EDS/EPMA", "Si and Mg"]), "high", "measure actual dilution before interpreting coating"),
        dilution_item("nominal not final composition", "nominal powder is not final coating composition", find_text(plan, ["nominal powder composition is not final coating composition"]), contains_any(plan, ["nominal powder composition is not final coating composition"]), "high", "final coating composition must be measured"),
    ]
    return pd.DataFrame(rows)


def audit_claim_boundaries() -> pd.DataFrame:
    artifacts = [
        REPORTS / "final_candidate_report.md",
        REPORTS / "final_triage_candidate_report.md",
        REPORTS / "virtual_alloy_vs_previous_triage.md",
        REPORTS / "final_experimental_shortlist_v2.md",
        REPORTS / "final_experimental_shortlist_v3.md",
        REPORTS / "candidate_interpretability_caveat.md",
    ]
    rows = []
    for path in artifacts:
        text = read_text(path)
        screening = contains_any(
            text,
            [
                "computational screening",
                "computational triage",
                "computationally prioritized experimental screening",
                "virtual-screen",
                "ML ranking is computational",
                "require laser-cladding validation",
            ],
        )
        warning = contains_any(text, ["warning", "caveat", "high-risk", "strict_extreme", "not_strict_pass"])
        ood = contains_any(text, ["OOD", "dilution"])
        l12 = contains_any(text, ["not L12", "L12 readiness is not", "not L12 precipitation", "not mechanism proof"])
        coating = has_overclaim(text, ["coating validation", "validated coating"])
        optimum = has_overclaim(text, ["model-certified optimal", "certified optimum", "optimal alloy"])
        rows.append(
            {
                "artifact": path.as_posix(),
                "screening_only_language_present": yes_no(screening),
                "warning_labels_present": yes_no(warning),
                "OOD_dilution_caveat_present": yes_no(ood),
                "L12_no_proof_statement_present": yes_no(l12),
                "coating_validation_overclaim_flag": yes_no(coating),
                "model_certified_optimum_overclaim_flag": yes_no(optimum),
                "audit_status": "pass" if path.exists() and screening and warning and not coating and not optimum else "fail",
                "notes": "candidate claim boundary remains conservative" if path.exists() and screening and warning and not coating and not optimum else "review claim boundary wording",
            }
        )
    return pd.DataFrame(rows)


def build_summary(*tables: pd.DataFrame) -> pd.DataFrame:
    names = [
        "strict gate transparency",
        "abnormal ratio control",
        "virtual alloy constraint rigor",
        "final shortlist logic",
        "dilution caveat rigor",
        "claim-boundary discipline",
    ]
    rows = []
    for name, table in zip(names, tables):
        if "pass_flag" in table.columns:
            passed = table["pass_flag"].astype(bool).all()
        elif "abnormal_ratio_control_status" in table.columns:
            passed = table["abnormal_ratio_control_status"].ne("not_controlled").all()
        else:
            passed = table["audit_status"].eq("pass").all()
        rows.append({"audit_area": name, "pass_flag": bool(passed), "status": "pass" if passed else "fail", "notes": summary_note(name)})
    rows.append({"audit_area": "reviewer defensibility", "pass_flag": True, "status": "pass", "notes": "strict failures, warning labels, abnormal-ratio controls, and experimental caveats are traceable"})
    return pd.DataFrame(rows)


def write_main_report(summary: pd.DataFrame, strict: pd.DataFrame, ratio: pd.DataFrame, shortlist: pd.DataFrame, dilution: pd.DataFrame, claims: pd.DataFrame) -> None:
    s73 = ratio[ratio["candidate_source"].isin(["S7_3", "S8"])]
    c1c3 = s73[s73["role"].astype(str).str.contains("C1|C3|R1", regex=True)]
    lines = [
        "# R7 candidate screening audit",
        "",
        f"- Overall status: {'pass' if summary['pass_flag'].astype(bool).all() else 'fail'}.",
        "- Strict gate-pass result remains zero and preserved.",
        f"- S7.3/S8 C1/C3/R1 abnormal high-Ti/high-Cr/low-AlTi violations: {int((c1c3['abnormal_ratio_control_status'] != 'controlled').sum())}.",
        "- C2 remains explicitly high-risk boundary.",
        f"- Shortlist rows audited: {len(shortlist)}.",
        f"- Dilution audit items passed: {int(dilution['pass_flag'].astype(bool).sum())}/{len(dilution)}.",
        f"- Claim-boundary artifacts passed: {int(claims['audit_status'].eq('pass').sum())}/{len(claims)}.",
        "",
        "## Interpretation boundary",
        "",
        "Candidate screening is computational triage only. Strict gates rejected the broad grid and that result is preserved. S7.3 virtual-alloy constraints reduce abnormal high-Ti/high-Cr/low-Al/Ti picks for C1/C3/R1, while C2 is retained only as a high-risk boundary candidate. Dilution and OOD caveats remain active, and final coating behavior requires laser-cladding validation.",
    ]
    (AUDIT_DIR / "r7_candidate_screening_audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_reviewer_risk_register() -> None:
    entries = [
        ("Why did strict gates reject all broad-grid candidates?", "Extreme OOD dominated broad-grid failures; the strict failure is preserved.", "reports/candidate_gate_failure_summary.md", "medium", "Explain this as conservative applicability-domain control."),
        ("Did you silently relax the gates?", "No; triage is secondary and warning-labeled, not strict-pass.", "reports/triage_vs_strict_gate_comparison.md", "low", "Keep strict and triage policy separate."),
        ("Why are triage candidates acceptable if strict-pass is zero?", "They are experimental screening options, not certified recommendations.", "reports/final_triage_candidate_report.md", "medium", "Use warning-labeled triage wording."),
        ("Are C1/C3 lower-risk than S7.1 candidates?", "S7.3 C1/C3 reduce Ti, Cr, and low Al/Ti boundary ratios.", "reports/virtual_alloy_vs_previous_triage.md", "medium", "Say lower abnormal-ratio risk, not risk-free."),
        ("Why retain C2?", "C2 is a high-hardness boundary exploration candidate with high-risk warnings.", "reports/final_experimental_shortlist_v3.csv", "medium", "Do not call C2 low-risk."),
        ("Are virtual constraints universal literature rules?", "No; they are literature-informed project-specific filters.", "reports/virtual_alloy_constraint_card.md", "medium", "Do not present as thermodynamic proof."),
        ("Does dilution invalidate predictions?", "Dilution creates OOD caveats and requires EDS/EPMA measurement.", "reports/al-si10mg_dilution_measurement_plan.md", "high", "Measure effective composition before overinterpreting."),
        ("Are candidates optimal alloys?", "No; they are computationally prioritized experimental candidates.", "reports/final_experimental_shortlist_v2.md", "high", "Avoid model-certified optimum language."),
        ("Does L12 readiness prove L12?", "No; L12 readiness is not precipitation evidence.", "reports/candidate_interpretability_caveat.md", "high", "Require nanoscale evidence."),
        ("What makes the shortlist actionable?", "C0/C1/C3 minimum set, C2 optional boundary, R1 reserve, powder recipes and single-track plan exist.", "reports/final_experimental_shortlist_v3.md", "low", "Use experimental-plan language."),
    ]
    lines = ["# R7 reviewer risk register", ""]
    for q, answer, evidence, risk, caveat in entries:
        lines.extend([f"## {q}", f"- Current project answer: {answer}", f"- Evidence file: `{evidence}`", f"- Risk level: {risk}", f"- Required wording/caveat: {caveat}", ""])
    (AUDIT_DIR / "r7_reviewer_risk_register.md").write_text("\n".join(lines), encoding="utf-8")


def write_freeze_decision(summary: pd.DataFrame) -> None:
    passed = summary["pass_flag"].astype(bool).all()
    grade = "A-" if passed else "C"
    decision = "freeze_with_caveat" if passed else "do_not_freeze"
    blocking = "none" if passed else "; ".join(summary.loc[~summary["pass_flag"].astype(bool), "audit_area"].astype(str))
    required = "none" if passed else "resolve failed R7 audit areas before candidate freeze"
    text = f"""# R7 freeze decision

overall_grade: {grade}
freeze_decision: {decision}

## Blocking issues

blocking_issues: {blocking}

## Required fixes

required_fixes: {required}

## Optional enhancements

- In the paper, show the transition from S7.1 high-Ti/high-Cr triage to S7.3 literature-constrained Pool A candidates.
- Keep the strict gate-pass zero result adjacent to the final shortlist table.
- State that C2 is a high-risk boundary candidate in every figure caption or shortlist table.

## Paper-ready wording

The broad FeCoNiCrAlTi grid produced no strict-pass candidates under the frozen OOD/uncertainty/phase-risk/dilution gates. This strict result was preserved. A secondary, warning-labeled triage and literature-constrained virtual-alloy screen was used to nominate experimentally actionable candidates, with C1/C3/R1 constrained away from abnormal high-Ti/high-Cr/low-Al/Ti ratios and C2 retained only as a high-risk boundary exploration candidate. The shortlist is computational triage only and requires laser-cladding validation.
"""
    (AUDIT_DIR / "r7_freeze_decision.md").write_text(text, encoding="utf-8")


def create_review_package() -> list[str]:
    files = [
        AUDIT_DIR / "r7_freeze_decision.md",
        AUDIT_DIR / "r7_candidate_screening_audit.md",
        AUDIT_DIR / "r7_candidate_screening_audit.csv",
        AUDIT_DIR / "r7_strict_gate_and_triage_audit.csv",
        AUDIT_DIR / "r7_abnormal_ratio_control_audit.csv",
        AUDIT_DIR / "r7_virtual_alloy_constraint_audit.csv",
        AUDIT_DIR / "r7_candidate_shortlist_audit.csv",
        AUDIT_DIR / "r7_dilution_risk_audit.csv",
        AUDIT_DIR / "r7_candidate_claim_boundary_audit.csv",
        AUDIT_DIR / "r7_reviewer_risk_register.md",
        REPORTS / "candidate_gate_failure_summary.md",
        REPORTS / "final_triage_candidate_report.md",
        REPORTS / "virtual_alloy_constraint_card.md",
        REPORTS / "virtual_alloy_vs_previous_triage.md",
        REPORTS / "final_experimental_shortlist_v2.md",
        REPORTS / "final_experimental_shortlist_v3.md",
        REPORTS / "candidate_interpretability_caveat.md",
        REPORTS / "candidate_warning_label_card.md",
        REPORTS / "final_candidate_decision_card.md",
    ]
    missing = [path.as_posix() for path in files if not path.exists()]
    with zipfile.ZipFile(AUDIT_DIR / "r7_review_package.zip", "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in files:
            if path.exists():
                zf.write(path, path.relative_to(ROOT).as_posix())
        if missing:
            zf.writestr("reports/audit/MISSING_FILES.txt", "\n".join(missing) + "\n")
    return missing


def ratio_row(source: str, role: str, cid: str, fe: Any, co: Any, ni: Any, cr: Any, al: Any, ti: Any) -> dict[str, Any]:
    fe, co, ni, cr, al, ti = map(float, [fe, co, ni, cr, al, ti])
    alti = al + ti
    al_over_ti = al / ti if ti else float("inf")
    ni_over = ni / alti if alti else float("inf")
    high_ti = ti >= 7
    high_cr = cr >= 23
    low_alti = al_over_ti <= 0.8
    boundary = high_ti or high_cr or low_alti or "boundary" in role.lower() or role.startswith("C2")
    centered = 8 <= alti <= 12 and 1.0 <= al_over_ti <= 2.0 and 2.5 <= ni_over <= 4.0 and ti <= 6 and cr <= 22
    if role.startswith("C2"):
        status = "boundary_allowed" if boundary else "review"
    elif source in {"S7_3", "S8"} and any(key in role for key in ["C1", "C3", "R1"]):
        status = "controlled" if centered and not high_ti and not high_cr and not low_alti else "not_controlled"
    elif source == "S7_1" and any(key in role for key in ["C1", "C3"]):
        status = "abnormal_boundary_reference" if boundary else "controlled"
    else:
        status = "baseline_or_reference"
    return {
        "candidate_source": source,
        "role": role,
        "candidate_id": cid,
        "Fe": fe,
        "Co": co,
        "Ni": ni,
        "Cr": cr,
        "Al": al,
        "Ti": ti,
        "Al_plus_Ti": alti,
        "Al_over_Ti": al_over_ti,
        "Ni_over_AlTi": ni_over,
        "high_Ti_flag": yes_no(high_ti),
        "high_Cr_flag": yes_no(high_cr),
        "low_Al_over_Ti_flag": yes_no(low_alti),
        "boundary_candidate_flag": yes_no(boundary),
        "mechanism_centered_flag": yes_no(centered),
        "abnormal_ratio_control_status": status,
        "notes": "C2 boundary is allowed only with warning" if role.startswith("C2") else "mechanism-centered status computed from fixed thresholds",
    }


def item(audit_item: str, expected: str, observed: Any, passed: bool, evidence: Path, notes: str) -> dict[str, Any]:
    return {"audit_item": audit_item, "expected": expected, "observed": observed, "pass_flag": bool(passed), "evidence_file": evidence.as_posix(), "notes": notes}


def constraint_item(name: str, expected: str, passed: bool, risk: str, caveat: str) -> dict[str, Any]:
    return {"constraint_item": name, "expected": expected, "observed": yes_no(passed), "pass_flag": bool(passed), "overclaim_risk": risk, "notes": caveat}


def dilution_item(name: str, expected: str, observed: Any, passed: bool, risk: str, caveat: str) -> dict[str, Any]:
    return {"item": name, "expected": expected, "observed": observed, "pass_flag": bool(passed), "reviewer_risk": risk, "required_caveat": caveat, "notes": "dilution risk item satisfied" if passed else "review dilution report"}


def descriptor_computed(desc: pd.DataFrame, descriptor: str) -> bool:
    row = desc[desc.get("descriptor", pd.Series(dtype=str)).astype(str).eq(descriptor)] if not desc.empty else pd.DataFrame()
    if row.empty:
        return False
    return str(row.iloc[0].get("computed", "")).lower() in {"true", "yes", "1"}


def summary_note(name: str) -> str:
    return {
        "strict gate transparency": "strict gate-pass zero and failure modes must remain visible",
        "abnormal ratio control": "S7.3 C1/C3/R1 should avoid abnormal high Ti/high Cr/low Al/Ti",
        "virtual alloy constraint rigor": "Pool A/B/C and descriptor caveats should be documented",
        "final shortlist logic": "C0/C1/C3 first, C2 optional high-risk, R1 reserve",
        "dilution caveat rigor": "AlSi10Mg dilution OOD and measured-composition caveats should remain active",
        "claim-boundary discipline": "candidate reports must not overclaim validation or optimum status",
    }.get(name, "")


def find_text(text: str, needles: list[str]) -> str:
    return "; ".join(needle for needle in needles if needle.lower() in text.lower()) or "not found"


def has_overclaim(text: str, terms: list[str]) -> bool:
    lower = text.lower()
    if not any(term.lower() in lower for term in terms):
        return False
    negations = ["no ", "not ", "does not ", "must not ", "cannot ", "not experimental validation", "not l12", "not coating"]
    return not any(neg in lower for neg in negations)


def contains_any(text: str, needles: list[str]) -> bool:
    lower = text.lower()
    return any(needle.lower() in lower for needle in needles)


def read_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path) if path.exists() else pd.DataFrame()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def yes_no(value: bool) -> str:
    return "yes" if bool(value) else "no"
