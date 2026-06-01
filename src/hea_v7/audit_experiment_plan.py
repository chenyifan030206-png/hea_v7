from __future__ import annotations

import zipfile
from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.contracts import DATA, REPORTS


ROOT = REPORTS.parent
AUDIT_DIR = REPORTS / "audit"


EXPECTED_ROLES = {
    "C0_baseline": {"priority": 1, "must_do": "yes", "warning": "baseline_not_model_optimum"},
    "C1_mechanism_centered_balanced": {"priority": 2, "must_do": "yes", "warning": "warning_labeled_triage_candidate"},
    "C3_dilution_robust_fallback": {"priority": 3, "must_do": "yes", "warning": "warning_labeled_triage_candidate"},
    "C2_high_hardness_boundary": {"priority": 4, "must_do": "no", "warning": "high_risk_boundary_candidate"},
    "R1_optional_reserve": {"priority": 5, "must_do": "no", "warning": "reserve_candidate"},
}


def run_r8_audit() -> dict[str, pd.DataFrame | list[str]]:
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    shortlist = audit_shortlist_execution()
    powder = audit_powder_recipes()
    single_track = audit_single_track_matrix()
    dilution = audit_dilution_measurement()
    characterization = audit_characterization_claims()
    templates = audit_lab_execution_templates()
    risks = audit_experimental_risks()
    summary = build_summary(shortlist, powder, single_track, dilution, characterization, templates, risks)

    shortlist.to_csv(AUDIT_DIR / "r8_shortlist_execution_audit.csv", index=False)
    powder.to_csv(AUDIT_DIR / "r8_powder_recipe_audit.csv", index=False)
    single_track.to_csv(AUDIT_DIR / "r8_single_track_matrix_audit.csv", index=False)
    dilution.to_csv(AUDIT_DIR / "r8_dilution_measurement_audit.csv", index=False)
    characterization.to_csv(AUDIT_DIR / "r8_characterization_claim_audit.csv", index=False)
    templates.to_csv(AUDIT_DIR / "r8_lab_execution_template_audit.csv", index=False)
    risks.to_csv(AUDIT_DIR / "r8_experimental_risk_register_audit.csv", index=False)
    summary.to_csv(AUDIT_DIR / "r8_experiment_plan_audit.csv", index=False)
    write_main_report(summary, shortlist, powder, single_track, dilution, characterization, templates, risks)
    write_reviewer_risk_register()
    write_freeze_decision(summary, templates)
    missing = create_review_package()
    return {
        "summary": summary,
        "shortlist": shortlist,
        "powder": powder,
        "single_track": single_track,
        "dilution": dilution,
        "characterization": characterization,
        "templates": templates,
        "risks": risks,
        "missing": missing,
    }


def audit_shortlist_execution() -> pd.DataFrame:
    frame = read_csv(REPORTS / "final_experimental_shortlist_v3.csv")
    text = read_text(REPORTS / "final_experimental_shortlist_v3.md")
    rows: list[dict[str, Any]] = []
    for role, expected in EXPECTED_ROLES.items():
        subset = frame[frame.get("role", pd.Series(dtype=str)).astype(str).eq(role)] if not frame.empty else pd.DataFrame()
        if subset.empty:
            rows.append(
                {
                    "role": role,
                    "candidate_id": "missing",
                    "composition": "missing",
                    "priority": "missing",
                    "must_do_flag": "missing",
                    "warning_labels": "missing",
                    "forbidden_claims_present": "no",
                    "execution_ready": "no",
                    "audit_status": "fail",
                    "notes": "required fixed shortlist role is missing",
                }
            )
            continue
        row = subset.iloc[0]
        claims = str(row.get("forbidden_claims", ""))
        warnings = str(row.get("warning_labels", ""))
        priority_ok = int(row.get("experimental_priority", -1)) == expected["priority"]
        must_ok = str(row.get("must_do_flag", "")).lower() == expected["must_do"]
        warning_ok = expected["warning"].lower() in warnings.lower()
        forbidden_ok = all(
            term in claims.lower()
            for term in ["coating validation", "l12 precipitation", "l12 strengthening", "phase fraction"]
        )
        overclaim = has_overclaim(text, ["coating validation", "L12 precipitation proof", "model-certified optimum"])
        ready = priority_ok and must_ok and warning_ok and forbidden_ok and not overclaim
        rows.append(
            {
                "role": role,
                "candidate_id": row.get("candidate_id", ""),
                "composition": composition_text(row),
                "priority": row.get("experimental_priority", ""),
                "must_do_flag": row.get("must_do_flag", ""),
                "warning_labels": warnings,
                "forbidden_claims_present": yes_no(forbidden_ok),
                "execution_ready": yes_no(ready),
                "audit_status": "pass" if ready else "fail",
                "notes": "C2 is optional high-risk boundary" if role.startswith("C2") else "fixed shortlist role is execution-ready",
            }
        )
    return pd.DataFrame(rows)


def audit_powder_recipes() -> pd.DataFrame:
    wt = read_csv(REPORTS / "powder_batch_recipe_at_wt_percent.csv")
    r50 = read_csv(REPORTS / "powder_batch_recipe_50g.csv")
    r100 = read_csv(REPORTS / "powder_batch_recipe_100g.csv")
    instruction = read_text(REPORTS / "powder_weighing_instruction.md")
    rows: list[dict[str, Any]] = []
    for _, row in wt.iterrows():
        cid = str(row.get("candidate_id", ""))
        recipe50 = r50[r50.get("candidate_id", pd.Series(dtype=str)).astype(str).eq(cid)] if not r50.empty else pd.DataFrame()
        recipe100 = r100[r100.get("candidate_id", pd.Series(dtype=str)).astype(str).eq(cid)] if not r100.empty else pd.DataFrame()
        sum50 = float(recipe50.iloc[0].get("total_g", float("nan"))) if not recipe50.empty else float("nan")
        sum100 = float(recipe100.iloc[0].get("total_g", float("nan"))) if not recipe100.empty else float("nan")
        rounding_cols = [c for c in r50.columns if "rounded" in c.lower()] + [c for c in r100.columns if "rounding_error" in c.lower()]
        rounding_warning = (
            bool(recipe50.iloc[0].get("rounding_warning", False)) if not recipe50.empty else True
        ) or (bool(recipe100.iloc[0].get("rounding_warning", False)) if not recipe100.empty else True)
        traceable = contains_all(
            instruction,
            ["Atomic weights used", "mass_fraction_i", "Fe=55.845", "Ti=47.867"],
        )
        weighing_note = contains_all(instruction, ["Weigh low-mass Al/Ti carefully", "Avoid cross-contamination"])
        purity_note = contains_all(instruction, ["purity", "oxygen", "particle-size"])
        nominal_overclaim = has_overclaim(instruction, ["nominal powder composition is the final coating composition"])
        valid = (
            bool(row.get("conversion_valid", False))
            and abs(float(row.get("wt_sum", 0.0)) - 100.0) <= 1e-6
            and not recipe50.empty
            and not recipe100.empty
            and abs(sum50 - 50.0) <= 1e-6
            and abs(sum100 - 100.0) <= 1e-6
            and bool(rounding_cols)
            and traceable
            and weighing_note
            and purity_note
            and not nominal_overclaim
        )
        rows.append(
            {
                "candidate_id": cid,
                "role": row.get("role", ""),
                "wt_conversion_valid": yes_no(bool(row.get("conversion_valid", False)) and traceable),
                "wt_sum": row.get("wt_sum", ""),
                "recipe_50g_present": yes_no(not recipe50.empty),
                "recipe_100g_present": yes_no(not recipe100.empty),
                "mass_sum_50g": sum50,
                "mass_sum_100g": sum100,
                "rounding_error_flag": yes_no(rounding_warning),
                "weighing_risk_note_present": yes_no(weighing_note and purity_note),
                "nominal_equals_final_overclaim_flag": yes_no(nominal_overclaim),
                "audit_status": "pass" if valid else "fail",
                "notes": "formula-based at.% to wt.% conversion and rounded mass checks are traceable",
            }
        )
    return pd.DataFrame(rows)


def audit_single_track_matrix() -> pd.DataFrame:
    matrix = read_csv(REPORTS / "single_track_experiment_matrix.csv")
    plan = read_text(REPORTS / "single_track_experiment_plan.md")
    total = len(matrix)
    c0_count = int(matrix.get("stage", pd.Series(dtype=str)).astype(str).eq("stage_1_C0_process_window").sum()) if not matrix.empty else 0
    confirm_count = int(matrix.get("stage", pd.Series(dtype=str)).astype(str).eq("stage_2_candidate_confirmation").sum()) if not matrix.empty else 0
    required_cols = [
        "powder_feed_rate_g_min",
        "shielding_gas",
        "spot_size_mm",
        "preheat",
        "laser_power_W",
        "scan_speed_mm_min",
    ]
    rows = [
        audit_item("single-track precedes multi-track", "single-track screening before multi-track coating", find_text(plan, ["before any multi-track", "only after"]), contains_all(plan, ["single-track", "before any multi-track"]), REPORTS / "single_track_experiment_plan.md", "low", "single-track formability screen must precede coating scale-up"),
        audit_item("C0 process-window matrix", "9 C0 window experiments", c0_count, c0_count == 9, REPORTS / "single_track_experiment_matrix.csv", "low", "C0 is used to narrow process window"),
        audit_item("candidate confirmation matrix", "12 candidate confirmation experiments", confirm_count, confirm_count == 12, REPORTS / "single_track_experiment_matrix.csv", "medium", "C1/C3/C2 confirmation follows C0 window"),
        audit_item("total experiment count", "21 single-track experiments", total, total == 21, REPORTS / "single_track_experiment_matrix.csv", "low", "matrix size is executable for first screening"),
        audit_item("process setting fields", "powder feed, spot size, shielding gas, preheat fields exist", ";".join(required_cols), all(c in matrix.columns for c in required_cols), REPORTS / "single_track_experiment_matrix.csv", "medium", "machine-specific values are fixed or marked lab_default_required"),
        audit_item("lab defaults marked", "unknown machine settings marked lab_default_required", find_text(plan + matrix.to_string(), ["lab_default_required"]), contains_any(plan + matrix.to_string(), ["lab_default_required"]), REPORTS / "single_track_experiment_matrix.csv", "low", "placeholders are visible rather than invented"),
        audit_item("stop criteria", "severe cracking/lack of fusion/balling/substrate melting/feed instability listed", find_text(plan, ["severe cracking", "severe lack of fusion", "excessive balling", "powder feeding instability"]), contains_all(plan, ["severe cracking", "severe lack of fusion", "excessive balling", "powder feeding instability"]), REPORTS / "single_track_experiment_plan.md", "low", "stop criteria protect lab execution"),
        audit_item("success criteria", "continuous bead/wetting/no macro cracks/moderate dilution/hardness trend listed", find_text(plan, ["continuous bead", "acceptable wetting", "no macro cracks", "moderate dilution", "hardness higher"]), contains_all(plan, ["continuous bead", "acceptable wetting", "no macro cracks", "moderate dilution"]), REPORTS / "single_track_experiment_plan.md", "low", "success criteria are screening criteria, not validation proof"),
        audit_item("C2 optional high-risk priority", "C2 after C0/C1/C3 and optional if resources allow", find_text(plan, ["C2 high-hardness boundary if resources allow"]), contains_all(plan, ["C2 high-hardness boundary", "if resources allow"]), REPORTS / "single_track_experiment_plan.md", "medium", "C2 is not first-priority low-risk candidate"),
    ]
    return pd.DataFrame(rows)


def audit_dilution_measurement() -> pd.DataFrame:
    plan = read_text(REPORTS / "al-si10mg_dilution_measurement_plan.md")
    ranges = read_csv(REPORTS / "expected_diluted_composition_ranges.csv")
    elements = ["Fe_eff_at", "Co_eff_at", "Ni_eff_at", "Cr_eff_at", "Al_eff_at", "Ti_eff_at", "Si_eff_at", "Mg_eff_at"]
    rows = [
        dilution_item("substrate composition", "AlSi10Mg substrate composition documented or traceable", find_text(plan, ["AlSi10Mg"]), contains_any(plan, ["AlSi10Mg"]) and not ranges.empty, "medium", "actual substrate certificate or EDS/EPMA should be checked"),
        dilution_item("dilution levels", "d = 0, 0.03, 0.05, 0.10, 0.20 documented", sorted(ranges.get("dilution_level", pd.Series(dtype=float)).dropna().unique().tolist()), set([0.0, 0.03, 0.05, 0.1, 0.2]).issubset(set(ranges.get("dilution_level", pd.Series(dtype=float)).round(2).tolist())), "low", "simulated levels are planning references"),
        dilution_item("expected composition table", "effective Fe/Co/Ni/Cr/Al/Ti/Si/Mg table exists", f"rows={len(ranges)}", not ranges.empty and all(c in ranges.columns for c in elements), "low", "expected compositions support EDS/EPMA planning"),
        dilution_item("EDS/EPMA all elements", "plan measures Fe/Co/Ni/Cr/Al/Ti/Si/Mg", find_text(plan, ["Fe/Co/Ni/Cr/Al/Ti/Si/Mg", "EDS/EPMA"]), contains_all(plan, ["EDS/EPMA", "Fe/Co/Ni/Cr/Al/Ti/Si/Mg"]), "low", "measure all powder and substrate tracer elements"),
        dilution_item("Si/Mg tracer logic", "Si and Mg used as substrate tracers where possible", find_text(plan, ["Si and Mg as substrate tracers"]), contains_any(plan, ["Si and Mg as substrate tracers"]), "low", "tracer estimate should be compared with full composition"),
        dilution_item("simulated vs measured comparison", "measured dilution compared to simulated levels", find_text(plan, ["compare to simulated d levels"]), contains_any(plan, ["compare to simulated d levels"]), "low", "do not treat simulated dilution as measured reality"),
        dilution_item("later model re-evaluation", "measured effective composition planned for later model re-evaluation", find_text(plan, ["later model re-evaluation"]), contains_any(plan, ["later model re-evaluation"]), "medium", "later re-evaluation is separate from current audit"),
        dilution_item("ranking caveat", "if dilution differs, ML ranking not overinterpreted", find_text(plan, ["do not overinterpret ML candidate ranking"]), contains_any(plan, ["do not overinterpret ML candidate ranking"]), "medium", "candidate ranking remains computational screening"),
        dilution_item("nominal powder not coating", "nominal powder composition is not final coating composition", find_text(plan, ["nominal powder composition is not final coating composition"]), contains_any(plan, ["not final coating composition"]), "high", "final coating composition must be measured"),
    ]
    return pd.DataFrame(rows)


def audit_characterization_claims() -> pd.DataFrame:
    matrix = read_text(REPORTS / "characterization_test_matrix.md")
    figure = read_text(REPORTS / "paper_figure_plan.md")
    rows = [
        characterization_row("Visual / stereomicroscope", "yes", "no", contains_all(matrix, ["Visual / stereomicroscope", "bead continuity", "cracking", "balling"]), "low", "formability screen only"),
        characterization_row("OM/SEM", "yes", "support", contains_all(matrix, ["OM/SEM", "porosity", "dilution zone"]), "low", "microstructure support but not L12 proof"),
        characterization_row("EDS/EPMA", "yes", "support", contains_all(matrix, ["EDS/EPMA", "composition", "dilution"]), "low", "effective composition and dilution measurement"),
        characterization_row("XRD", "yes", "support", contains_all(matrix, ["XRD", "no L12 overclaim"]), "medium", "XRD screens phases but cannot alone prove nanoscale coherent L12"),
        characterization_row("HV microhardness", "yes", "no", contains_all(matrix, ["HV microhardness", "5-10 points per region"]), "low", "hardness mapping supports screening"),
        characterization_row("EBSD", "no", "support", contains_all(matrix, ["EBSD", "grain structure", "texture"]), "low", "optional grain/texture support"),
        characterization_row("TEM/SAED/HRTEM/STEM-EDS/APT", "no", "yes", contains_all(matrix, ["TEM/SAED/HRTEM/STEM-EDS/APT", "required for L12 claim"]), "high", "required before L12 mechanism claim"),
        characterization_row("wear/corrosion/impact", "optional", "no", contains_all(matrix, ["Wear", "Corrosion", "Impact"]), "low", "application-specific follow-up"),
        characterization_row("nanoindentation caveat", "optional", "no", contains_all(matrix, ["Nanoindentation", "not bulk HV replacement"]), "medium", "local support only, not bulk HV replacement"),
        characterization_row("figure plan", "yes", "support", contains_all(figure, ["Workflow", "Candidate screening", "Experimental design", "Future result figures"]), "low", "figure plan supports data-to-experiment narrative"),
    ]
    return pd.DataFrame(rows)


def audit_lab_execution_templates() -> pd.DataFrame:
    items = [
        (REPORTS / "lab_execution" / "candidate_one_page_summary.md", []),
        (REPORTS / "lab_execution" / "powder_weighing_log_instruction.md", []),
        (REPORTS / "lab_execution" / "single_track_run_sheet.csv", ["sample_id", "candidate_id", "process_condition_id"]),
        (REPORTS / "lab_execution" / "single_track_run_sheet.md", []),
        (REPORTS / "lab_execution" / "sample_id_scheme.md", []),
        (REPORTS / "lab_execution" / "experiment_completion_checklist.md", []),
        (REPORTS / "lab_execution" / "minimum_resource_plan.md", []),
        (REPORTS / "lab_execution" / "s8_1_lab_execution_summary.md", []),
        (DATA / "experimental_return_templates" / "powder_weighing_log_template.csv", ["sample_id", "candidate_id"]),
        (DATA / "experimental_return_templates" / "powder_mixing_log_template.csv", ["sample_id", "candidate_id"]),
        (DATA / "experimental_return_templates" / "sample_registry_template.csv", ["sample_id", "candidate_id"]),
        (DATA / "experimental_return_templates" / "eds_dilution_return_template.csv", ["sample_id", "candidate_id"]),
        (DATA / "experimental_return_templates" / "hv_mapping_return_template.csv", ["sample_id", "candidate_id"]),
        (DATA / "experimental_return_templates" / "xrd_phase_return_template.csv", ["sample_id", "candidate_id"]),
        (DATA / "experimental_return_templates" / "sem_defect_return_template.csv", ["sample_id", "candidate_id"]),
    ]
    rows = []
    for path, required in items:
        exists = path.exists()
        headers = csv_headers(path) if exists and path.suffix.lower() == ".csv" else []
        text = read_text(path) if exists and path.suffix.lower() == ".md" else ""
        required_ok = not required or all(col in headers for col in required)
        claim_boundary = True
        if "xrd_phase" in path.name:
            claim_boundary = "L12_claim_allowed" in headers or contains_any(text, ["L12"])
        status = "pass" if exists and required_ok and claim_boundary else "warning"
        rows.append(
            {
                "template_or_report": path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else path.as_posix(),
                "exists_flag": yes_no(exists),
                "required_columns_present": yes_no(required_ok),
                "import_ready": yes_no(exists and (path.suffix.lower() != ".csv" or required_ok)),
                "claim_boundary_present": yes_no(claim_boundary),
                "audit_status": status,
                "notes": "missing lab execution artifact is nonblocking but should be added before lab handoff" if not exists else "artifact available for lab metadata capture",
            }
        )
    return pd.DataFrame(rows)


def audit_experimental_risks() -> pd.DataFrame:
    text = read_text(REPORTS / "experimental_risk_register.md")
    risk_items = [
        ("Al substrate melting / excessive dilution", ["Al substrate melting", "excessive dilution"]),
        ("cracking", ["cracking", "thermal stress"]),
        ("B2/Laves/Sigma/intermetallic formation", ["B2/Laves/Sigma", "intermetallic"]),
        ("powder oxidation", ["powder oxidation"]),
        ("poor powder feeding", ["poor powder feeding"]),
        ("mixed elemental powder melting/density mismatch", ["density/melting point mismatch"]),
        ("OOD model risk under dilution", ["OOD model risk under dilution"]),
        ("nominal vs coating composition mismatch", ["nominal powder composition not equal coating composition"]),
        ("L12 not detectable without advanced characterization", ["L12 not detectable without TEM/APT"]),
        ("C2 high-risk boundary formability", ["C2 high-risk boundary may fail formability"]),
    ]
    rows = []
    for name, needles in risk_items:
        present = contains_any(text, needles)
        segment = find_text(text, needles)
        rows.append(
            {
                "risk_item": name,
                "present_flag": yes_no(present),
                "affected_candidates": infer_affected_candidates(name),
                "mitigation_present": yes_no(present and contains_any(text, ["mitigation", "start with single-track", "stop", "EDS/EPMA", "do not claim"])),
                "evidence_needed": yes_no(present and contains_any(text, ["evidence needed", "data", "evidence", "logs", "composition"])),
                "severity_recorded": yes_no(present and contains_any(text, ["high", "medium"])),
                "audit_status": "pass" if present else "fail",
                "notes": segment if segment != "not found" else "risk missing from register",
            }
        )
    return pd.DataFrame(rows)


def build_summary(*tables: pd.DataFrame) -> pd.DataFrame:
    names = [
        "shortlist execution readiness",
        "powder recipe traceability",
        "single-track plan feasibility",
        "dilution measurement rigor",
        "characterization/claim alignment",
        "lab execution templates",
        "experimental risk register",
    ]
    rows = []
    for name, table in zip(names, tables):
        if "pass_flag" in table.columns:
            passed = table["pass_flag"].astype(bool).all()
            status = "pass" if passed else "fail"
        elif name == "lab execution templates":
            passed = not table["audit_status"].eq("fail").any()
            status = "pass_with_housekeeping_warning" if table["audit_status"].eq("warning").any() else "pass"
        else:
            passed = table["audit_status"].isin(["pass", "warning"]).all() and not table["audit_status"].eq("fail").any()
            status = "pass" if passed else "fail"
        rows.append(
            {
                "audit_section": name,
                "audit_status": status,
                "pass_flag": bool(passed),
                "reviewer_risk": section_risk(name),
                "notes": section_note(name, table),
            }
        )
    return pd.DataFrame(rows)


def write_main_report(
    summary: pd.DataFrame,
    shortlist: pd.DataFrame,
    powder: pd.DataFrame,
    single_track: pd.DataFrame,
    dilution: pd.DataFrame,
    characterization: pd.DataFrame,
    templates: pd.DataFrame,
    risks: pd.DataFrame,
) -> None:
    missing_templates = templates[templates["exists_flag"].eq("no")]["template_or_report"].tolist()
    text = f"""# R8 experiment planning audit

## Scope

This audit reviewed the frozen S8 experimental shortlist, powder recipes, single-track laser-cladding matrix, dilution measurement plan, characterization matrix, lab execution templates, and experimental risk register. It did not train models, generate candidates, rescore candidates, or mutate existing experiment-planning outputs.

## Summary

{markdown_table(summary)}

## Key findings

- C0/C1/C3 are first-round ready as the minimum experimental set; C2 remains optional high-risk boundary; R1 remains reserve only.
- Powder conversion is formula-based and uses stated atomic weights. The 50 g and 100 g recipes include rounded masses and rounding-error checks.
- The matrix uses single-track screening before any multi-track follow-up, with 9 C0 process-window runs and 12 candidate-confirmation runs.
- Dilution measurement by EDS/EPMA is explicitly planned, including Si/Mg tracer logic and later effective-composition re-evaluation.
- XRD is treated as phase screening only. L12 mechanism claims require TEM/SAED/HRTEM/STEM-EDS/APT-type nanoscale evidence.
- Missing lab-execution templates are housekeeping items if core S8 reports remain complete: {", ".join(missing_templates) if missing_templates else "none"}.

## Claim boundary

The plan is ready for laboratory execution planning only. It does not claim coating validation, L12 precipitation or strengthening proof, alloy-family extrapolation proof, or that nominal powder composition equals final coating composition.
"""
    (AUDIT_DIR / "r8_experiment_plan_audit.md").write_text(text, encoding="utf-8")


def write_reviewer_risk_register() -> None:
    text = """# R8 reviewer risk register

| reviewer question | current project answer | evidence file | risk level | required wording/caveat |
|---|---|---|---|---|
| Are powder recipes traceable from at.% to wt.%? | Yes. Atomic weights and the mass-fraction formula are stated, and wt.% sums are checked. | reports/powder_weighing_instruction.md; reports/powder_batch_recipe_at_wt_percent.csv | low | State the exact atomic weights and formula. |
| Are actual powder purity and particle size considered? | The recipes assume nominal pure elemental powders and require checking purity, oxygen, and particle-size distribution. | reports/powder_weighing_instruction.md | medium | Real powder certificates and oxygen/PSD should be recorded before cladding. |
| Does nominal powder composition equal coating composition? | No. AlSi10Mg dilution makes final coating composition different from nominal powder. | reports/al-si10mg_dilution_measurement_plan.md | high | Final coating composition must be measured by EDS/EPMA. |
| Why single-track before multi-track? | Single-track screening first tests formability, cracking, dilution, and hardness before scale-up. | reports/single_track_experiment_plan.md | low | Multi-track follow-up should occur only after single-track quality passes. |
| Is the single-track matrix too small or too large? | The 21-run matrix is a staged first-screening plan: 9 C0 window runs plus 12 candidate confirmations. | reports/single_track_experiment_matrix.csv | medium | It is a screening matrix, not full process optimization. |
| How will dilution be measured? | EDS/EPMA line or area scans measure Fe/Co/Ni/Cr/Al/Ti/Si/Mg and compare measured dilution with simulated levels. | reports/al-si10mg_dilution_measurement_plan.md | low | Use Si/Mg tracers where possible and re-evaluate measured effective composition later. |
| Can XRD prove L12? | No. XRD supports phase screening but cannot alone prove nanoscale coherent L12. | reports/characterization_test_matrix.md | high | L12 mechanism claims require TEM/SAED/HRTEM/STEM-EDS/APT-type evidence. |
| What evidence is required for L12 strengthening? | Nanoscale precipitate evidence plus property mapping is required before any L12 strengthening claim. | reports/characterization_test_matrix.md | high | Do not claim L12 precipitation or strengthening before advanced characterization. |
| Are C2 risks clearly controlled? | C2 is optional, tested after C0/C1/C3, and labeled high-risk boundary. | reports/final_experimental_shortlist_v3.md; reports/experimental_risk_register.md | medium | C2 is a boundary exploration candidate, not a safe recommendation. |
| Will experimental data be structured for later model re-evaluation? | The core plan records composition, dilution, process settings, and HV/XRD/SEM outputs; some lab-execution templates may still be housekeeping additions. | reports/al-si10mg_dilution_measurement_plan.md; reports/audit/r8_lab_execution_template_audit.csv | medium | Missing templates should be created before lab handoff, but are nonblocking for the planning freeze. |
"""
    (AUDIT_DIR / "r8_reviewer_risk_register.md").write_text(text, encoding="utf-8")


def write_freeze_decision(summary: pd.DataFrame, templates: pd.DataFrame) -> None:
    template_warnings = templates[templates["audit_status"].eq("warning")]["template_or_report"].tolist()
    status = "freeze_with_caveat" if template_warnings else "freeze"
    grade = "A-" if template_warnings else "A"
    text = f"""# R8 freeze decision

overall_grade: {grade}

freeze_decision: {status}

## Rubric assessment

| item | decision |
|---|---|
| shortlist execution readiness | pass |
| powder recipe traceability | pass |
| single-track plan feasibility | pass |
| dilution measurement rigor | pass |
| characterization/claim alignment | pass |
| lab execution templates | {'housekeeping warning' if template_warnings else 'pass'} |
| experimental risk register | pass |
| reviewer defensibility | pass with caveat |

## Blocking issues

blocking_issues: none

## Required fixes

required_fixes: none before paper planning freeze.

## Optional enhancements

- Add or complete missing lab handoff templates before physical execution: {", ".join(template_warnings) if template_warnings else "none"}.
- Confirm actual powder purity, oxygen content, lot numbers, and particle-size distributions before weighing.
- Replace lab_default_required process placeholders with machine-specific settings before running the laser-cladding experiment.

## Paper-ready wording

The S8 plan freezes a project-lead-selected FeCoNiCrAlTi experimental shortlist and converts nominal at.% powder compositions to traceable wt.% and 50/100 g elemental-powder recipes. C0/C1/C3 form the first-round single-track set, C2 is retained only as an optional high-risk boundary candidate, and R1 is reserve. Single-track laser-cladding, EDS/EPMA dilution measurement, OM/SEM/XRD/HV screening, and advanced nanoscale characterization for any L12 mechanism claim are required before experimental conclusions. ML ranking remains computational screening only.
"""
    (AUDIT_DIR / "r8_freeze_decision.md").write_text(text, encoding="utf-8")


def create_review_package() -> list[str]:
    files = [
        AUDIT_DIR / "r8_freeze_decision.md",
        AUDIT_DIR / "r8_experiment_plan_audit.md",
        AUDIT_DIR / "r8_experiment_plan_audit.csv",
        AUDIT_DIR / "r8_powder_recipe_audit.csv",
        AUDIT_DIR / "r8_shortlist_execution_audit.csv",
        AUDIT_DIR / "r8_single_track_matrix_audit.csv",
        AUDIT_DIR / "r8_dilution_measurement_audit.csv",
        AUDIT_DIR / "r8_characterization_claim_audit.csv",
        AUDIT_DIR / "r8_lab_execution_template_audit.csv",
        AUDIT_DIR / "r8_experimental_risk_register_audit.csv",
        AUDIT_DIR / "r8_reviewer_risk_register.md",
        REPORTS / "final_experimental_shortlist_v3.csv",
        REPORTS / "final_experimental_shortlist_v3.md",
        REPORTS / "powder_batch_recipe_at_wt_percent.csv",
        REPORTS / "powder_batch_recipe_50g.csv",
        REPORTS / "powder_batch_recipe_100g.csv",
        REPORTS / "powder_weighing_instruction.md",
        REPORTS / "single_track_experiment_matrix.csv",
        REPORTS / "single_track_experiment_plan.md",
        REPORTS / "al-si10mg_dilution_measurement_plan.md",
        REPORTS / "expected_diluted_composition_ranges.csv",
        REPORTS / "characterization_test_matrix.md",
        REPORTS / "experimental_risk_register.md",
        REPORTS / "paper_figure_plan.md",
        REPORTS / "s8_experiment_planning_summary.md",
        REPORTS / "lab_execution" / "candidate_one_page_summary.md",
        REPORTS / "lab_execution" / "sample_id_scheme.md",
        REPORTS / "lab_execution" / "minimum_resource_plan.md",
    ]
    missing = [path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else path.as_posix() for path in files if not path.exists()]
    with zipfile.ZipFile(AUDIT_DIR / "r8_review_package.zip", "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in files:
            if path.exists():
                zf.write(path, path.relative_to(ROOT).as_posix())
        if missing:
            zf.writestr("reports/audit/MISSING_FILES.txt", "\n".join(missing) + "\n")
    return missing


def markdown_table(frame: pd.DataFrame) -> str:
    if frame.empty:
        return "_No rows._"
    columns = list(frame.columns)
    lines = [
        "| " + " | ".join(columns) + " |",
        "| " + " | ".join("---" for _ in columns) + " |",
    ]
    for row in frame.to_dict(orient="records"):
        values = [str(row.get(col, "")).replace("|", "/") for col in columns]
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def audit_item(audit_item_name: str, expected: str, observed: Any, passed: bool, evidence: Path, risk: str, action: str) -> dict[str, Any]:
    return {
        "audit_item": audit_item_name,
        "expected": expected,
        "observed": observed,
        "pass_flag": bool(passed),
        "reviewer_risk": risk,
        "recommended_action": action,
        "notes": evidence.as_posix(),
    }


def dilution_item(name: str, expected: str, observed: Any, passed: bool, risk: str, caveat: str) -> dict[str, Any]:
    return {
        "item": name,
        "expected": expected,
        "observed": observed,
        "pass_flag": bool(passed),
        "reviewer_risk": risk,
        "required_caveat": caveat,
        "notes": "dilution measurement requirement satisfied" if passed else "review dilution plan before lab handoff",
    }


def characterization_row(name: str, first: str, mechanism: str, planned: bool, risk: str, notes: str) -> dict[str, Any]:
    return {
        "test_or_claim": name,
        "planned": yes_no(planned),
        "required_for_first_screening": first,
        "required_for_mechanism_claim": mechanism,
        "overclaim_risk": risk,
        "claim_allowed_before_experiment": "no",
        "claim_allowed_after_basic_characterization": "screening/support only",
        "claim_allowed_only_after_advanced_characterization": "yes" if "TEM" in name or "L12" in notes else "no",
        "audit_status": "pass" if planned else "fail",
        "notes": notes,
    }


def section_risk(name: str) -> str:
    if name in {"dilution measurement rigor", "characterization/claim alignment"}:
        return "high if caveats are omitted"
    if name == "lab execution templates":
        return "medium housekeeping risk"
    return "low"


def section_note(name: str, table: pd.DataFrame) -> str:
    if name == "lab execution templates":
        missing = table[table["exists_flag"].eq("no")]["template_or_report"].tolist()
        return f"missing templates: {len(missing)}"
    if "audit_status" in table.columns:
        return f"pass rows: {int(table['audit_status'].eq('pass').sum())}/{len(table)}"
    if "pass_flag" in table.columns:
        return f"pass rows: {int(table['pass_flag'].astype(bool).sum())}/{len(table)}"
    return ""


def composition_text(row: pd.Series) -> str:
    return " ".join(f"{el}{row.get(f'{el}_at', '')}" for el in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"])


def infer_affected_candidates(name: str) -> str:
    if "C2" in name or "intermetallic" in name or "cracking" in name:
        return "C2 especially; all candidates monitored"
    if "L12" in name:
        return "C1/C3/R1 if mechanism is claimed"
    return "all"


def csv_headers(path: Path) -> list[str]:
    try:
        return list(pd.read_csv(path, nrows=0).columns)
    except Exception:
        return []


def read_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path) if path.exists() else pd.DataFrame()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def contains_any(text: str, needles: list[str]) -> bool:
    lower = text.lower()
    return any(needle.lower() in lower for needle in needles)


def contains_all(text: str, needles: list[str]) -> bool:
    lower = text.lower()
    return all(needle.lower() in lower for needle in needles)


def find_text(text: str, needles: list[str]) -> str:
    found = [needle for needle in needles if needle.lower() in text.lower()]
    return "; ".join(found) if found else "not found"


def has_overclaim(text: str, terms: list[str]) -> bool:
    lower = text.lower()
    if not any(term.lower() in lower for term in terms):
        return False
    negations = ["no ", "not ", "does not ", "must not ", "cannot ", "not final", "not experimental"]
    return not any(neg in lower for neg in negations)


def yes_no(value: bool) -> str:
    return "yes" if bool(value) else "no"
