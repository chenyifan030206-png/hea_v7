from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
import yaml

from hea_v7.contracts import CONFIGS, REPORTS, ROOT
from hea_v7.final_evidence_inventory import DATA_POOL, FINAL_REVIEW, markdown_table, write_md


MISSING: list[str] = []


def build_all_data_pools() -> dict[str, pd.DataFrame]:
    MISSING.clear()
    pools = {
        "data_release": build_data_release_pool(),
        "feature_engineering": build_feature_engineering_pool(),
        "benchmark_performance": build_benchmark_pool(),
        "deployment_risk": build_deployment_pool(),
        "interpretability": build_interpretability_pool(),
        "candidate_virtual_alloy": build_candidate_pool(),
        "experiment_execution": build_experiment_pool(),
        "dft_prior": build_dft_prior_pool(),
    }
    write_missing_evidence_files()
    return pools


def build_data_release_pool() -> pd.DataFrame:
    rows = []
    contract = load_yaml(CONFIGS / "data_contract.yaml")
    labels = load_yaml(CONFIGS / "labels.yaml")
    rows.append(pool_row("dataset_roles", "source role declarations", summarize_roles(contract), CONFIGS / "data_contract.yaml", "allowed", "bulk/performance and phase labels only where role-approved"))
    rows.append(pool_row("task_definitions", "label/task definitions", ";".join(labels.keys()), CONFIGS / "labels.yaml", "allowed", "thresholds predeclared where configured"))
    append_csv_summary(rows, REPORTS / "performance_release_qa.csv", "performance_release_qa")
    append_csv_summary(rows, REPORTS / "classification_threshold_qa.csv", "classification_thresholds")
    append_csv_summary(rows, REPORTS / "phase_label_provenance.csv", "phase_label_provenance")
    for path in [
        REPORTS / "audit" / "r1_release_source_role_audit.csv",
        REPORTS / "audit" / "r1_label_threshold_audit.csv",
        REPORTS / "audit" / "r1_phase_label_audit.csv",
        REPORTS / "audit" / "r1_forbidden_source_use_audit.csv",
        REPORTS / "audit" / "r1_freeze_decision.md",
    ]:
        append_file_presence(rows, path, "R1 audit evidence")
    frame = write_pool("data_release_pool", rows)
    write_summary("data_release_summary_for_report.md", "Data governance and release summary", frame, "Data role separation is frozen; DFT/prior-only, NanoIndent, and bridge/excluded sources are not training labels.")
    return frame


def build_feature_engineering_pool() -> pd.DataFrame:
    rows = []
    for path in [
        REPORTS / "feature_activation_summary.csv",
        REPORTS / "audit" / "r2_feature_engineering_audit.csv",
        REPORTS / "audit" / "r2_active_feature_safety_audit.csv",
        REPORTS / "audit" / "r2_descriptor_physics_audit.csv",
        REPORTS / "audit" / "r2_thermo_deferred_audit.csv",
        REPORTS / "audit" / "r2_mechanism_proxy_audit.csv",
        REPORTS / "audit" / "r2_processing_context_audit.csv",
    ]:
        append_csv_summary(rows, path, path.stem)
    for path in [
        REPORTS / "feature_card.md",
        REPORTS / "feature_freeze_card.md",
        REPORTS / "thermo_descriptor_deferred_gate.md",
        REPORTS / "audit" / "r2_freeze_decision.md",
    ]:
        append_file_presence(rows, path, "feature evidence")
    frame = write_pool("feature_engineering_pool", rows)
    write_summary("feature_engineering_summary_for_report.md", "Feature engineering summary", frame, "Descriptors are pre-model and leakage-audited; Delta H mix/Omega remain deferred; mechanism proxies are readiness/risk only.")
    return frame


def build_benchmark_pool() -> pd.DataFrame:
    rows = []
    for path in [
        REPORTS / "final_candidate_config_registry_v3.csv",
        REPORTS / "final_benchmark_task_summary.csv",
        REPORTS / "final_benchmark_paper_table.csv",
        REPORTS / "track_b_task_summary.csv",
        REPORTS / "track_b_vs_track_a_comparison.csv",
        REPORTS / "track_a_track_b_integrated_table.csv",
        REPORTS / "audit" / "r4_track_a_result_readiness.csv",
        REPORTS / "audit" / "r4_track_b_robustness_interpretation.csv",
        REPORTS / "audit" / "r4_track_a_b_drop_audit.csv",
        REPORTS / "audit" / "r4_main_vs_supplementary_results.csv",
    ]:
        append_csv_summary(rows, path, path.stem)
    for path in [
        REPORTS / "final_benchmark_model_cards.md",
        REPORTS / "final_benchmark_interpolation_caveat.md",
        REPORTS / "audit" / "r3_freeze_decision.md",
        REPORTS / "audit" / "r4_freeze_decision.md",
    ]:
        append_file_presence(rows, path, "benchmark evidence")
    frame = write_pool("benchmark_performance_pool", rows)
    write_summary("benchmark_performance_summary_for_report.md", "Benchmark and performance summary", frame, "Track A is the locked literature interpolation benchmark; Track B robustness drops justify deployment gates and do not prove extrapolation.")
    return frame


def build_deployment_pool() -> pd.DataFrame:
    rows = []
    for path in [
        REPORTS / "deployment_model_registry.csv",
        REPORTS / "deployment_uncertainty_calibration.csv",
        REPORTS / "deployment_probability_calibration.csv",
        REPORTS / "deployment_ood_reference_summary.csv",
        REPORTS / "deployment_ood_thresholds.csv",
        REPORTS / "task_deployment_role_policy.csv",
        REPORTS / "audit" / "r5_deployment_model_registry_audit.csv",
        REPORTS / "audit" / "r5_uncertainty_audit.csv",
        REPORTS / "audit" / "r5_probability_calibration_audit.csv",
        REPORTS / "audit" / "r5_ood_reference_audit.csv",
        REPORTS / "audit" / "r5_risk_policy_audit.csv",
    ]:
        append_csv_summary(rows, path, path.stem)
    for path in [
        REPORTS / "deployment_risk_policy.yaml",
        REPORTS / "deployment_score_policy.md",
        REPORTS / "audit" / "r5_freeze_decision.md",
    ]:
        append_file_presence(rows, path, "deployment risk evidence")
    frame = write_pool("deployment_risk_pool", rows)
    write_summary("deployment_risk_summary_for_report.md", "Deployment risk summary", frame, "Deployment models are screening tools only; OOD/uncertainty/phase/dilution penalties are risk controls, not reliability proof.")
    return frame


def build_interpretability_pool() -> pd.DataFrame:
    rows = []
    for path in [
        REPORTS / "shap_global_importance.csv",
        REPORTS / "shap_group_importance.csv",
        REPORTS / "permutation_importance_summary.csv",
        REPORTS / "feature_group_ablation_audit.csv",
        REPORTS / "physics_consistency_audit.csv",
        REPORTS / "processing_context_dependence_audit.csv",
        REPORTS / "phase_risk_physics_audit.csv",
        REPORTS / "audit" / "r6_shap_global_consistency_audit.csv",
        REPORTS / "audit" / "r6_shap_group_consistency_audit.csv",
        REPORTS / "audit" / "r6_physics_rule_alignment_audit.csv",
        REPORTS / "audit" / "r6_phase_risk_driver_audit.csv",
        REPORTS / "audit" / "r6_mechanism_proxy_claim_audit.csv",
        REPORTS / "audit" / "r6_candidate_explanation_audit.csv",
    ]:
        append_csv_summary(rows, path, path.stem)
    for path in [
        REPORTS / "mechanism_proxy_audit.md",
        REPORTS / "interpretability_limitations.md",
        REPORTS / "audit" / "r6_freeze_decision.md",
    ]:
        append_file_presence(rows, path, "interpretability evidence")
    frame = write_pool("interpretability_pool", rows)
    write_summary("interpretability_summary_for_report.md", "Interpretability summary", frame, "Interpretability supports model-behavior consistency only; SHAP is not causal physics and L12 readiness is not proof.")
    return frame


def build_candidate_pool() -> pd.DataFrame:
    rows = []
    for path in [
        REPORTS / "candidate_gate_failure_breakdown.csv",
        REPORTS / "candidate_near_miss_pool.csv",
        REPORTS / "virtual_alloy_pool.csv",
        REPORTS / "virtual_alloy_ranking_full.csv",
        REPORTS / "virtual_alloy_shortlist.csv",
        REPORTS / "final_experimental_shortlist_v2.csv",
        REPORTS / "final_experimental_shortlist_v3.csv",
        REPORTS / "audit" / "r7_abnormal_ratio_control_audit.csv",
        REPORTS / "audit" / "r7_candidate_shortlist_audit.csv",
        REPORTS / "audit" / "r7_dilution_risk_audit.csv",
        REPORTS / "audit" / "r7_candidate_claim_boundary_audit.csv",
    ]:
        append_csv_summary(rows, path, path.stem)
    for path in [
        REPORTS / "candidate_gate_failure_summary.md",
        REPORTS / "virtual_alloy_constraint_card.md",
        REPORTS / "virtual_alloy_vs_previous_triage.md",
        REPORTS / "audit" / "r7_freeze_decision.md",
    ]:
        append_file_presence(rows, path, "candidate evidence")
    frame = write_pool("candidate_virtual_alloy_pool", rows)
    write_summary("candidate_experiment_summary_for_report.md", "Candidate and experiment summary", frame, "Strict gate-pass remains zero; final shortlist is warning-labeled computational triage, with C2 as high-risk boundary and R1 reserve.")
    return frame


def build_experiment_pool() -> pd.DataFrame:
    rows = []
    for path in [
        REPORTS / "final_experimental_shortlist_v3.csv",
        REPORTS / "powder_batch_recipe_at_wt_percent.csv",
        REPORTS / "powder_batch_recipe_50g.csv",
        REPORTS / "powder_batch_recipe_100g.csv",
        REPORTS / "single_track_experiment_matrix.csv",
        REPORTS / "expected_diluted_composition_ranges.csv",
        REPORTS / "lab_execution" / "single_track_run_sheet.csv",
        ROOT / "data" / "experimental_return_templates" / "powder_weighing_log_template.csv",
        ROOT / "data" / "experimental_return_templates" / "powder_mixing_log_template.csv",
        ROOT / "data" / "experimental_return_templates" / "sample_registry_template.csv",
        ROOT / "data" / "experimental_return_templates" / "eds_dilution_return_template.csv",
        ROOT / "data" / "experimental_return_templates" / "hv_mapping_return_template.csv",
        ROOT / "data" / "experimental_return_templates" / "xrd_phase_return_template.csv",
        ROOT / "data" / "experimental_return_templates" / "sem_defect_return_template.csv",
    ]:
        append_csv_summary(rows, path, path.stem)
    for path in [
        REPORTS / "powder_weighing_instruction.md",
        REPORTS / "single_track_experiment_plan.md",
        REPORTS / "al-si10mg_dilution_measurement_plan.md",
        REPORTS / "characterization_test_matrix.md",
        REPORTS / "experimental_risk_register.md",
        REPORTS / "paper_figure_plan.md",
        REPORTS / "lab_execution" / "candidate_one_page_summary.md",
        REPORTS / "lab_execution" / "sample_id_scheme.md",
        REPORTS / "lab_execution" / "minimum_resource_plan.md",
        REPORTS / "lab_execution" / "single_track_run_sheet.md",
        REPORTS / "audit" / "r8_freeze_decision.md",
        REPORTS / "audit" / "r8_1_freeze_decision.md",
    ]:
        append_file_presence(rows, path, "experiment evidence")
    frame = write_pool("experiment_execution_pool", rows)
    write_summary("experiment_execution_summary_for_report.md", "Experiment execution summary", frame, "S8/S8.1 provide traceable recipes, single-track plan, dilution measurement, characterization plan, and importable return templates.")
    return frame


def build_dft_prior_pool() -> pd.DataFrame:
    rows = []
    for path in [
        REPORTS / "dft_prior" / "dft_prior_query_manifest.csv",
        REPORTS / "dft_prior" / "dft_prior_competing_phase_table.csv",
        REPORTS / "dft_prior" / "dft_prior_candidate_risk_matrix.csv",
        REPORTS / "dft_prior" / "dft_database_agreement_audit.csv",
    ]:
        append_csv_summary(rows, path, path.stem)
    for path in [
        REPORTS / "dft_prior" / "dft_prior_limitations.md",
        REPORTS / "dft_prior" / "dft_prior_integration_recommendation.md",
        REPORTS / "dft_prior" / "dft_prior_reviewer_risk_register.md",
        REPORTS / "dft_prior" / "oqmd_status.md",
        REPORTS / "dft_prior" / "oqmd_unavailable.md",
        REPORTS / "audit" / "r8_2_freeze_decision.md",
        REPORTS / "audit" / "r8_2_1_freeze_decision.md",
    ]:
        append_file_presence(rows, path, "DFT prior evidence")
    oqmd_unavailable = REPORTS / "dft_prior" / "oqmd_unavailable.md"
    if oqmd_unavailable.exists() and "Superseded" not in oqmd_unavailable.read_text(encoding="utf-8"):
        rows.append(pool_row("stale_conflict", "OQMD unavailable note conflict", "not superseded", oqmd_unavailable, "requires_future_experiment", "stale contradiction must be resolved"))
    frame = write_pool("dft_prior_pool", rows)
    write_summary("dft_prior_summary_for_report.md", "DFT prior summary", frame, "OQMD-derived priors are supplementary competing-phase evidence only; MP has no key and AFLOW was manual/deferred.")
    return frame


def append_csv_summary(rows: list[dict[str, Any]], path: Path, topic: str) -> None:
    if not path.exists():
        MISSING.append(path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else path.as_posix())
        rows.append(pool_row(topic, "missing CSV evidence", "missing", path, "requires_future_experiment", "missing evidence file"))
        return
    try:
        frame = pd.read_csv(path)
        cols = ";".join(frame.columns[:12])
        rows.append(pool_row(topic, f"csv rows={len(frame)} columns={len(frame.columns)}", cols, path, "allowed", "values traceable to source_file"))
    except Exception as exc:
        rows.append(pool_row(topic, "CSV read failed", f"{type(exc).__name__}: {exc}", path, "requires_future_experiment", "inspect manually"))


def append_file_presence(rows: list[dict[str, Any]], path: Path, topic: str) -> None:
    if not path.exists():
        MISSING.append(path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else path.as_posix())
        rows.append(pool_row(topic, "missing evidence file", "missing", path, "requires_future_experiment", "missing evidence file"))
    else:
        rows.append(pool_row(topic, "file present", f"size={path.stat().st_size}", path, "allowed", "source file available"))


def write_pool(name: str, rows: list[dict[str, Any]]) -> pd.DataFrame:
    frame = pd.DataFrame(rows)
    frame.to_csv(DATA_POOL / f"{name}.csv", index=False)
    return frame


def write_summary(filename: str, title: str, frame: pd.DataFrame, conclusion: str) -> None:
    text = f"# {title}\n\n{conclusion}\n\n## Evidence pool preview\n\n{markdown_table(frame.head(40))}\n"
    write_md(FINAL_REVIEW / filename, text)


def write_missing_evidence_files() -> None:
    text = "# Missing evidence files\n\n"
    if MISSING:
        text += "\n".join(f"- `{item}`" for item in sorted(set(MISSING))) + "\n"
    else:
        text += "No missing evidence files were detected in the R8.3 pool builders.\n"
    write_md(FINAL_REVIEW / "missing_evidence_files.md", text)


def pool_row(topic: str, metric_name: str, value: Any, source_file: Path, claim_classification: str, caveat: str) -> dict[str, Any]:
    return {
        "pool_topic": topic,
        "metric_or_evidence": metric_name,
        "value": value,
        "source_file": source_file.relative_to(ROOT).as_posix() if source_file.is_relative_to(ROOT) else source_file.as_posix(),
        "evidence_file": source_file.relative_to(ROOT).as_posix() if source_file.is_relative_to(ROOT) else source_file.as_posix(),
        "claim_classification": claim_classification,
        "caveat": caveat,
    }


def load_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        MISSING.append(path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else path.as_posix())
        return {}
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def summarize_roles(contract: dict[str, Any]) -> str:
    roles = contract.get("roles", {})
    return ";".join(f"{role}:{len(info.get('files', []))}" for role, info in roles.items())
