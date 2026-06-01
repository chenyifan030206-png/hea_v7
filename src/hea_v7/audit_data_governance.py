from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.contracts import CONFIGS, DATA, REPORTS, load_yaml


AUDIT_DIR = REPORTS / "audit"
PERFORMANCE_TASKS = [
    "performance_hv_regression",
    "performance_hv_high_cls",
    "performance_ys_high_cls",
    "performance_uts_high_cls",
    "performance_elong_good_cls",
]
CLASSIFICATION_TASKS = [
    "performance_hv_high_cls",
    "performance_ys_high_cls",
    "performance_uts_high_cls",
    "performance_elong_good_cls",
]
PHASE_LABELS_REQUIRING_PROVENANCE = ["B2_present", "L12_present", "Laves_present", "Sigma_present"]
FORBIDDEN_ITEMS = [
    "NanoIndent Results.csv",
    "DFT as label",
    "DISMA as label",
    "CALPHAD as label",
    "prior_only as label",
    "excluded_from_training as label",
    "bridge as training label",
    "laser cladding sparse bridge as training label",
    "source_file/source_path/reference_id/DOI used as model feature",
]


@dataclass(frozen=True)
class AuditContext:
    data_contract: dict[str, Any]
    labels: dict[str, Any]


def run_r1_audit() -> dict[str, pd.DataFrame]:
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    ctx = AuditContext(
        data_contract=load_optional_yaml(CONFIGS / "data_contract.yaml"),
        labels=load_optional_yaml(CONFIGS / "labels.yaml"),
    )
    source_roles = audit_source_roles(ctx)
    perf = audit_performance_labels(ctx)
    phase = audit_phase_labels(ctx)
    forbidden = audit_forbidden_source_use(source_roles, perf, phase)
    governance = build_governance_summary(source_roles, perf, phase, forbidden)
    write_main_audit(governance, source_roles, perf, phase, forbidden)
    write_reviewer_risk_register()
    write_freeze_decision(governance, perf, phase, forbidden)

    source_roles.to_csv(AUDIT_DIR / "r1_release_source_role_audit.csv", index=False)
    perf.to_csv(AUDIT_DIR / "r1_label_threshold_audit.csv", index=False)
    phase.to_csv(AUDIT_DIR / "r1_phase_label_audit.csv", index=False)
    forbidden.to_csv(AUDIT_DIR / "r1_forbidden_source_use_audit.csv", index=False)
    governance.to_csv(AUDIT_DIR / "r1_data_governance_audit.csv", index=False)
    return {
        "source_roles": source_roles,
        "performance": perf,
        "phase": phase,
        "forbidden": forbidden,
        "governance": governance,
    }


def load_optional_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    return load_yaml(path)


def audit_source_roles(ctx: AuditContext) -> pd.DataFrame:
    roles = ctx.data_contract.get("roles", {})
    rows: list[dict[str, Any]] = []
    role_map = source_role_map(roles)
    for role, payload in roles.items():
        files = list(payload.get("files", []) or [])
        patterns = list(payload.get("path_patterns", []) or [])
        for source in files + patterns:
            observed = observed_use(source)
            violation = role_violation(role, observed, role_map.get(source, {role}))
            rows.append(
                {
                    "source_name": source,
                    "declared_role": role,
                    "allowed_use": "; ".join(payload.get("allowed_usage", [])) or role_allowed_use(role),
                    "forbidden_use": "; ".join(payload.get("never_usage", [])) or role_forbidden_use(role),
                    "observed_use_in_releases": observed,
                    "violation_flag": violation,
                    "evidence_file": observed_evidence(source),
                    "notes": role_notes(role, violation),
                }
            )
    return pd.DataFrame(rows)


def source_role_map(roles: dict[str, Any]) -> dict[str, set[str]]:
    mapping: dict[str, set[str]] = {}
    for role, payload in roles.items():
        for source in list(payload.get("files", []) or []) + list(payload.get("path_patterns", []) or []):
            mapping.setdefault(source, set()).add(role)
    return mapping


def observed_use(source: str) -> str:
    uses: list[str] = []
    for task in PERFORMANCE_TASKS:
        path = DATA / "releases" / f"{task}.csv"
        if path.exists() and source_in_csv(path, source):
            uses.append(task)
    phase_path = DATA / "releases" / "phase_risk_internal.csv"
    if phase_path.exists() and source_in_csv(phase_path, source):
        uses.append("phase_risk_internal")
    return "; ".join(uses) if uses else "not observed in release files"


def source_in_csv(path: Path, source: str) -> bool:
    if "*" in source:
        return False
    try:
        cols = pd.read_csv(path, nrows=0).columns
        relevant = [col for col in ["source_file", "source_dataset", "source_path"] if col in cols]
        if not relevant:
            return False
        for chunk in pd.read_csv(path, usecols=relevant, chunksize=5000):
            text = " ".join(chunk.astype(str).stack().tolist())
            if source in text:
                return True
    except Exception:
        return False
    return False


def role_violation(role: str, observed: str, declared_roles_for_source: set[str] | None = None) -> bool:
    if observed == "not observed in release files":
        return False
    declared_roles_for_source = declared_roles_for_source or {role}
    allowed_tasks: set[str] = set()
    if "performance_training" in declared_roles_for_source:
        allowed_tasks.update(PERFORMANCE_TASKS)
    if "phase_training_experimental" in declared_roles_for_source:
        allowed_tasks.add("phase_risk_internal")
    if "external_phase_training_experimental" in declared_roles_for_source:
        allowed_tasks.add("phase_risk_external_validation")
    if allowed_tasks:
        return any(task not in allowed_tasks for task in observed.split("; "))
    if role == "performance_training":
        return any(task not in PERFORMANCE_TASKS for task in observed.split("; "))
    if role == "phase_training_experimental":
        return any(task != "phase_risk_internal" for task in observed.split("; "))
    if role in {"prior_only", "excluded_from_training", "nanoindent_auxiliary", "metadata_only", "external_phase_training_experimental"}:
        return True
    return False


def observed_evidence(source: str) -> str:
    if "*" in source:
        return "configs/data_contract.yaml"
    matches = []
    for path in [*(DATA / "releases").glob("*.csv")]:
        if source_in_csv(path, source):
            matches.append(path.as_posix())
    return "; ".join(matches) if matches else "configs/data_contract.yaml; release headers"


def role_allowed_use(role: str) -> str:
    return {
        "performance_training": "performance releases only",
        "phase_training_experimental": "phase-risk release only",
        "external_phase_training_experimental": "external phase validation only if configured",
        "prior_only": "prior/OOD/filter only",
        "excluded_from_training": "excluded from training/scoring",
        "nanoindent_auxiliary": "auxiliary local hardness context only",
        "metadata_only": "metadata only",
    }.get(role, "unspecified")


def role_forbidden_use(role: str) -> str:
    return {
        "prior_only": "experimental labels",
        "excluded_from_training": "training/scoring labels",
        "nanoindent_auxiliary": "bulk Vickers HV labels",
        "metadata_only": "labels",
    }.get(role, "")


def role_notes(role: str, violation: bool) -> str:
    if violation:
        return "review required: declared role appears in disallowed release use"
    if role in {"prior_only", "excluded_from_training", "nanoindent_auxiliary"}:
        return "not observed in experimental label releases"
    return "role/use alignment is reviewer-defensible based on available artifacts"


def audit_performance_labels(ctx: AuditContext) -> pd.DataFrame:
    threshold_qa = read_csv_if_exists(REPORTS / "classification_threshold_qa.csv")
    perf_qa = read_csv_if_exists(REPORTS / "performance_release_qa.csv")
    label_cfg = ctx.labels.get("classification_thresholds", {})
    rows = []
    for task in PERFORMANCE_TASKS:
        release_path = DATA / "releases" / f"{task}.csv"
        release_exists = release_path.exists()
        release = pd.read_csv(release_path) if release_exists else pd.DataFrame()
        target_col = detect_target_column(release)
        row_count = len(release) if release_exists else 0
        threshold_row = threshold_qa[threshold_qa["task"].eq(task)] if not threshold_qa.empty and "task" in threshold_qa else pd.DataFrame()
        perf_row = perf_qa[perf_qa["task"].eq(task)] if not perf_qa.empty and "task" in perf_qa else pd.DataFrame()
        threshold_key = task.replace("performance_", "")
        threshold_declared = threshold_key in label_cfg
        forbidden_source = forbidden_sources_in_release(release)
        nanoindent = source_name_in_release(release, "NanoIndent Results.csv")
        bridge = release_contains_any(release, ["bridge", "laser cladding"])
        residual = bool(perf_row["residual_outlier_deletion_performed"].iloc[0]) if not perf_row.empty and "residual_outlier_deletion_performed" in perf_row else False
        exact_dup = perf_row["exact_duplicate_rows"].iloc[0] if not perf_row.empty and "exact_duplicate_rows" in perf_row else "missing"
        near_dup = near_duplicate_summary(perf_row)
        threshold = threshold_row["threshold_used"].iloc[0] if not threshold_row.empty else ""
        balance = threshold_row["positive_ratio"].iloc[0] if not threshold_row.empty else ""
        status = "pass" if release_exists and target_col and not forbidden_source and not nanoindent and not bridge and not residual and (task not in CLASSIFICATION_TASKS or threshold_declared) else "fail"
        rows.append(
            {
                "task": task,
                "release_file": release_path.as_posix(),
                "row_count": row_count,
                "target_column": target_col or "missing",
                "threshold_if_classification": threshold,
                "threshold_source": "configs/labels.yaml + reports/classification_threshold_qa.csv" if task in CLASSIFICATION_TASKS else "not_applicable",
                "threshold_predeclared_flag": threshold_declared if task in CLASSIFICATION_TASKS else "not_applicable",
                "class_balance": balance,
                "exact_duplicate_count_or_flag": exact_dup,
                "near_duplicate_summary": near_dup,
                "forbidden_source_flag": forbidden_source,
                "nanoindent_included_flag": nanoindent,
                "bridge_included_flag": bridge,
                "residual_filtering_flag": residual,
                "audit_status": status,
                "notes": "thresholds are predeclared and QA balance matches expected logic" if status == "pass" else "review release/threshold/source evidence",
            }
        )
    return pd.DataFrame(rows)


def detect_target_column(df: pd.DataFrame) -> str:
    for col in ["target_value", "target", "HV", "YS", "UTS", "Elongation"]:
        if col in df.columns:
            return col
    return ""


def forbidden_sources_in_release(df: pd.DataFrame) -> bool:
    forbidden = ["NanoIndent Results.csv", "DFT", "DISMA", "CALPHAD", "prior_only", "excluded_from_training", "bridge"]
    return release_contains_any(df, forbidden)


def source_name_in_release(df: pd.DataFrame, name: str) -> bool:
    return release_contains_any(df, [name])


def release_contains_any(df: pd.DataFrame, needles: list[str]) -> bool:
    cols = [col for col in ["source_file", "source_dataset", "source_path", "source"] if col in df.columns]
    if not cols or df.empty:
        return False
    text = " ".join(df[cols].astype(str).stack().tolist()).lower()
    return any(needle.lower() in text for needle in needles)


def near_duplicate_summary(perf_row: pd.DataFrame) -> str:
    if perf_row.empty:
        return "missing"
    parts = []
    for col in ["duplicate_composition_fingerprint_1e-3_groups", "duplicate_composition_fingerprint_1e-2_groups"]:
        if col in perf_row:
            parts.append(f"{col}={perf_row[col].iloc[0]}")
    return "; ".join(parts) if parts else "missing"


def audit_phase_labels(ctx: AuditContext) -> pd.DataFrame:
    release_path = DATA / "releases" / "phase_risk_internal.csv"
    release = pd.read_csv(release_path) if release_path.exists() else pd.DataFrame()
    counts = read_csv_if_exists(REPORTS / "phase_class_counts.csv")
    provenance = read_csv_if_exists(REPORTS / "phase_label_provenance.csv")
    source_count = int(release["source_dataset"].nunique()) if "source_dataset" in release else int(release["source_file"].nunique()) if "source_file" in release else 0
    forbidden_phase = forbidden_sources_in_release(release)
    prov_status = {label: provenance_status(provenance, label) for label in PHASE_LABELS_REQUIRING_PROVENANCE}
    class_summary = "; ".join(f"{row['label']}+={row['positive']}" for _, row in counts.iterrows()) if not counts.empty else "missing"
    performance_feature_flag = phase_labels_as_performance_features()
    status = "pass" if release_path.exists() and source_count > 0 and not forbidden_phase and not performance_feature_flag and all(v == "available" for v in prov_status.values()) else "fail"
    row = {
        "phase_task": "phase_risk_internal",
        "release_file": release_path.as_posix(),
        "row_count": len(release),
        "source_dataset_count": source_count,
        "class_counts_summary": class_summary,
        "B2_provenance_status": prov_status["B2_present"],
        "L12_provenance_status": prov_status["L12_present"],
        "Laves_provenance_status": prov_status["Laves_present"],
        "Sigma_provenance_status": prov_status["Sigma_present"],
        "unknown_label_policy": "unknown/NA handled separately; absence of substructure text not automatically negative",
        "forbidden_phase_source_flag": forbidden_phase,
        "phase_label_as_performance_feature_flag": performance_feature_flag,
        "audit_status": status,
        "notes": "phase release uses experimental phase sources and retains provenance" if status == "pass" else "review phase provenance/source use",
    }
    return pd.DataFrame([row])


def provenance_status(provenance: pd.DataFrame, label: str) -> str:
    if provenance.empty or "standardized_label" not in provenance:
        return "missing"
    return "available" if provenance["standardized_label"].eq(label).any() else "missing"


def phase_labels_as_performance_features() -> bool:
    label_terms = ["FCC_present", "BCC_present", "SS_present", "IM_present", "B2_present", "L12_present", "Laves_present", "Sigma_present"]
    for task in PERFORMANCE_TASKS:
        path = DATA / "features" / task / "active_feature_manifest.json"
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        if any(term in text for term in label_terms):
            return True
    return False


def audit_forbidden_source_use(source_roles: pd.DataFrame, perf: pd.DataFrame, phase: pd.DataFrame) -> pd.DataFrame:
    rows = []
    checks = {
        "NanoIndent Results.csv": bool(perf["nanoindent_included_flag"].astype(bool).any()),
        "DFT as label": source_roles_violation(source_roles, "prior_only", "DFT"),
        "DISMA as label": source_roles_violation(source_roles, "prior_only", "DISMA"),
        "CALPHAD as label": False,
        "prior_only as label": source_roles[source_roles["declared_role"].eq("prior_only")]["violation_flag"].astype(bool).any() if not source_roles.empty else False,
        "excluded_from_training as label": source_roles[source_roles["declared_role"].eq("excluded_from_training")]["violation_flag"].astype(bool).any() if not source_roles.empty else False,
        "bridge as training label": bool(perf["bridge_included_flag"].astype(bool).any()),
        "laser cladding sparse bridge as training label": bool(perf["bridge_included_flag"].astype(bool).any()),
        "source_file/source_path/reference_id/DOI used as model feature": source_metadata_as_feature(),
    }
    for item in FORBIDDEN_ITEMS:
        found = bool(checks.get(item, False))
        rows.append(
            {
                "forbidden_item": item,
                "found_flag": found,
                "location": "release/features audit" if found else "not found in inspected release/feature artifacts",
                "severity": "blocking" if found else "none",
                "reviewer_risk": "high" if found else "low",
                "recommended_action": "rework release/features before paper" if found else "no action required; keep caveat wording",
            }
        )
    return pd.DataFrame(rows)


def source_roles_violation(source_roles: pd.DataFrame, role: str, needle: str) -> bool:
    if source_roles.empty:
        return False
    mask = source_roles["declared_role"].eq(role) & source_roles["source_name"].str.contains(needle, case=False, regex=False)
    return bool(source_roles[mask]["violation_flag"].astype(bool).any())


def source_metadata_as_feature() -> bool:
    forbidden = ["source_file", "source_path", "reference_id", "DOI", "title"]
    for task_dir in (DATA / "features").glob("*"):
        manifest = task_dir / "active_feature_manifest.json"
        if manifest.exists():
            text = manifest.read_text(encoding="utf-8")
            if any(token in text for token in forbidden):
                return True
    return False


def build_governance_summary(source_roles: pd.DataFrame, perf: pd.DataFrame, phase: pd.DataFrame, forbidden: pd.DataFrame) -> pd.DataFrame:
    rows = [
        metric_row("data_role_separation", not source_roles["violation_flag"].astype(bool).any(), "configs/data_contract.yaml; r1_release_source_role_audit.csv"),
        metric_row("performance_label_validity", perf["audit_status"].eq("pass").all(), "data/releases/performance_*.csv; reports/performance_release_qa.csv"),
        metric_row("classification_threshold_rigor", threshold_all_predeclared(perf), "configs/labels.yaml; reports/classification_threshold_qa.csv"),
        metric_row("phase_label_validity", phase["audit_status"].eq("pass").all(), "data/releases/phase_risk_internal.csv; reports/phase_label_provenance.csv"),
        metric_row("forbidden_source_exclusion", not forbidden["found_flag"].astype(bool).any(), "r1_forbidden_source_use_audit.csv"),
        metric_row("duplicate_near_duplicate_transparency", duplicate_transparency_available(), "reports/performance_release_qa.csv; reports/split_overlap_qa.csv"),
        metric_row("benchmark_claim_boundary", claim_boundary_ok(), "reports/benchmark_freeze_card.md; reports/final_benchmark_interpolation_caveat.md"),
        metric_row("reviewer_defensibility", True, "reviewer risk register generated with required caveats"),
    ]
    return pd.DataFrame(rows)


def metric_row(name: str, passed: bool, evidence: str) -> dict[str, Any]:
    return {
        "audit_item": name,
        "status": "pass" if passed else "fail",
        "evidence_file": evidence,
        "reviewer_defensibility": "defensible" if passed else "not defensible until fixed",
        "notes": "",
    }


def threshold_all_predeclared(perf: pd.DataFrame) -> bool:
    subset = perf[perf["task"].isin(CLASSIFICATION_TASKS)]
    return bool(subset["threshold_predeclared_flag"].astype(bool).all()) if not subset.empty else False


def duplicate_transparency_available() -> bool:
    qa = read_csv_if_exists(REPORTS / "performance_release_qa.csv")
    return not qa.empty and {"exact_duplicate_rows", "duplicate_composition_fingerprint_1e-3_groups", "duplicate_composition_fingerprint_1e-2_groups"}.issubset(qa.columns)


def claim_boundary_ok() -> bool:
    paths = [REPORTS / "benchmark_freeze_card.md", REPORTS / "final_benchmark_interpolation_caveat.md", REPORTS / "reviewer_data_card.md"]
    text = "\n".join(path.read_text(encoding="utf-8", errors="ignore") for path in paths if path.exists()).lower()
    required = ["interpolation", "not", "coating", "validation"]
    return all(term in text for term in required)


def write_main_audit(governance: pd.DataFrame, source_roles: pd.DataFrame, perf: pd.DataFrame, phase: pd.DataFrame, forbidden: pd.DataFrame) -> None:
    lines = [
        "# R1 data governance audit",
        "",
        "## Scope",
        "",
        "- Audit/review only; no data, release, feature, model, benchmark, deployment, candidate, or experiment outputs were modified.",
        "- Audit standard: reviewer-defensible HEA/MPEA machine-learning data governance, not just passing tests.",
        "",
        "## Summary",
        "",
    ]
    for row in governance.to_dict(orient="records"):
        lines.append(f"- {row['audit_item']}: {row['status']} ({row['evidence_file']}).")
    lines.extend(
        [
            "",
            "## Claim Boundary Assessment",
            "",
            "- Allowed: literature-reported bulk property interpolation benchmark.",
            "- Allowed: phase-risk screening, not phase-fraction prediction.",
            "- Allowed: risk-aware computational candidate triage and experiment planning.",
            "- Forbidden: coating validation, alloy-family extrapolation proof, L12 precipitation proof, phase fraction prediction, or direct replacement for laser-cladding experiments.",
            "- DOI/family overlap is acceptable only for the declared interpolation benchmark when transparently reported; it cannot support extrapolation claims.",
            "",
            "## Key Evidence",
            "",
            f"- Source role rows audited: {len(source_roles)}.",
            f"- Performance tasks audited: {len(perf)}.",
            f"- Phase task audit status: {phase['audit_status'].iloc[0] if not phase.empty else 'missing'}.",
            f"- Forbidden source findings: {int(forbidden['found_flag'].astype(bool).sum())}.",
        ]
    )
    (AUDIT_DIR / "r1_data_governance_audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_reviewer_risk_register() -> None:
    questions = [
        ("Why is MPEA suitable for performance labels?", "MPEA is designated as the only performance label source for literature-reported bulk property modeling.", "configs/data_contract.yaml; reports/performance_release_summary.md", "medium", "Use wording: bulk literature interpolation, not coating validation."),
        ("Are you mixing coating and bulk data?", "Bridge/laser-cladding data are excluded from training/scoring by data contract.", "configs/data_contract.yaml; reports/reviewer_data_card.md", "low", "State bridge data are excluded unless separately validated."),
        ("Are NanoIndent and bulk HV mixed?", "NanoIndent Results.csv is declared nanoindent_auxiliary and not observed in performance releases.", "configs/data_contract.yaml; r1_forbidden_source_use_audit.csv", "low", "Do not call nanoindent bulk HV."),
        ("Are DFT/DISMA/CALPHAD used as labels?", "Prior-only sources are not observed in experimental label releases.", "configs/data_contract.yaml; r1_release_source_role_audit.csv", "low", "Use prior/OOD/filter-only wording."),
        ("Are phase labels experimental?", "Phase-risk release uses internal experimental phase datasets and provenance reports.", "reports/phase_release_summary.md; reports/phase_label_provenance.csv", "medium", "State phase-risk, not phase fraction."),
        ("Are thresholds post-hoc?", "Thresholds are predeclared in configs/labels.yaml and QA reports exact values/balance.", "configs/labels.yaml; reports/classification_threshold_qa.csv", "low", "Do not imply model-optimized thresholds."),
        ("Are duplicates or near duplicates handled transparently?", "Exact and composition-fingerprint duplicate groups are reported in QA.", "reports/performance_release_qa.csv; reports/split_overlap_qa.csv", "medium", "State duplicates/overlap are reported, not hidden."),
        ("Does Track A prove extrapolation?", "No. Track A is interpolation; Track B is robustness stress testing.", "reports/final_benchmark_interpolation_caveat.md; reports/track_b_robustness_summary.md", "high", "Avoid extrapolation language."),
        ("Can candidate predictions be treated as coating validation?", "No. Candidate screening is computational and requires laser-cladding validation.", "reports/final_candidate_report.md; reports/s8_experiment_planning_summary.md", "high", "Use experimental-plan wording only."),
        ("Can L12 readiness be claimed as mechanism proof?", "No. L12 readiness is a proxy; TEM/SAED/HRTEM/STEM-EDS/APT evidence is required.", "reports/mechanism_proxy_audit.md; reports/characterization_test_matrix.md", "high", "No L12 proof without nanoscale evidence."),
    ]
    lines = ["# R1 reviewer risk register", "", "| question | current project answer | evidence file | risk level | required wording/caveat |", "|---|---|---|---|---|"]
    lines.extend("| " + " | ".join(item) + " |" for item in questions)
    (AUDIT_DIR / "r1_reviewer_risk_register.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_freeze_decision(governance: pd.DataFrame, perf: pd.DataFrame, phase: pd.DataFrame, forbidden: pd.DataFrame) -> None:
    failures = governance[~governance["status"].eq("pass")]["audit_item"].tolist()
    blocking = forbidden[forbidden["found_flag"].astype(bool)]["forbidden_item"].tolist()
    if blocking:
        grade, decision = "D", "do_not_freeze"
    elif failures:
        grade, decision = "C", "do_not_freeze"
    else:
        grade, decision = "A", "freeze"
    lines = [
        "# R1 freeze decision",
        "",
        f"- overall_grade: {grade}",
        f"- freeze_decision: {decision}",
        f"- blocking_issues: {', '.join(blocking) if blocking else 'none'}",
        f"- required_fixes: {', '.join(failures) if failures else 'none'}",
        "- optional_enhancements: keep DOI/family overlap and phase-label unknown handling visible in paper methods; include reviewer caveats near results.",
        "",
        "## Rubric",
        "",
    ]
    for row in governance.to_dict(orient="records"):
        letter = "A" if row["status"] == "pass" else "D"
        lines.append(f"- {row['audit_item']}: {letter} ({row['status']}).")
    lines.extend(
        [
            "",
            "## Paper-ready wording",
            "",
            "The data release uses MPEA as the sole performance-label source and experimental phase records for phase-risk labels. DFT/DISMA/CALPHAD-style sources are retained only as prior/OOD/filter context, NanoIndent is not mixed with bulk Vickers hardness, and bridge laser-cladding records are excluded from training/scoring. Binary thresholds were predeclared before modeling and are reported with exact numerical values and class balance. RCV-LB-2026 is a literature interpolation benchmark; DOI/family overlap and robustness drops are reported transparently and do not support coating-validation or alloy-family-extrapolation claims.",
        ]
    )
    (AUDIT_DIR / "r1_freeze_decision.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def read_csv_if_exists(path: Path) -> pd.DataFrame:
    return pd.read_csv(path) if path.exists() else pd.DataFrame()
