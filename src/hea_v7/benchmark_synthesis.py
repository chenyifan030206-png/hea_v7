from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
import yaml

from hea_v7.contracts import REPORTS


DATA_RELEASE = "release_v7_data_2026_pre_model"
FEATURE_RELEASE = "feature_release_v7_active_2026_pre_model"
BENCHMARK_PROTOCOL = "benchmark_protocol_v7_rcv_lb_2026"

ROLES = {
    "performance_hv_regression": "main regression task",
    "performance_hv_high_cls": "main screening classifier",
    "performance_ys_high_cls": "strength gate",
    "performance_uts_high_cls": "auxiliary strength gate",
    "performance_elong_good_cls": "ductility safety gate",
    "phase_risk_internal": "multilabel phase-risk gate",
}

DEPLOYMENT_ROLES = {
    "performance_hv_regression": "primary_property_ranker",
    "performance_hv_high_cls": "primary_high_hardness_screen",
    "performance_ys_high_cls": "secondary_strength_gate",
    "performance_uts_high_cls": "weak_auxiliary_strength_gate",
    "performance_elong_good_cls": "ductility_safety_gate",
    "phase_risk_internal": "conservative_phase_risk_gate",
}

DEPLOYMENT_POLICY = {
    "performance_hv_regression": {
        "allowed_use": "main property ranking signal",
        "forbidden_use": "coating validation claim",
        "deployment_weight_recommendation": "high",
        "risk_level": "medium",
        "note": "Strong Track A signal, with Track B drop requiring OOD/uncertainty gates.",
    },
    "performance_hv_high_cls": {
        "allowed_use": "main high-hardness screening signal",
        "forbidden_use": "standalone final selection",
        "deployment_weight_recommendation": "high",
        "risk_level": "medium-high",
        "note": "Primary screen, but Track B DOI-held-out drop requires conservative deployment checks.",
    },
    "performance_ys_high_cls": {
        "allowed_use": "secondary strength gate",
        "forbidden_use": "sole ranking criterion",
        "deployment_weight_recommendation": "medium",
        "risk_level": "medium",
        "note": "Use as supporting strength evidence only.",
    },
    "performance_uts_high_cls": {
        "allowed_use": "auxiliary trend signal",
        "forbidden_use": "strong claim",
        "deployment_weight_recommendation": "low-to-medium",
        "risk_level": "high",
        "note": "Largest Track B family-held-out drop; treat as weak auxiliary evidence.",
    },
    "performance_elong_good_cls": {
        "allowed_use": "ductility safety gate",
        "forbidden_use": "ductility proof",
        "deployment_weight_recommendation": "medium as penalty/gate",
        "risk_level": "medium-high",
        "note": "Use to avoid obviously poor ductility candidates, not to prove ductility.",
    },
    "phase_risk_internal": {
        "allowed_use": "conservative phase-risk gate",
        "forbidden_use": "phase fraction or L12 validation",
        "deployment_weight_recommendation": "high as risk penalty",
        "risk_level": "medium-high",
        "note": "Source-held-out drop supports conservative use as a penalty/gate.",
    },
}


def run_benchmark_synthesis() -> dict[str, pd.DataFrame]:
    track_a = pd.read_csv(REPORTS / "final_benchmark_task_summary.csv")
    track_b = pd.read_csv(REPORTS / "track_b_task_summary.csv")
    comparison = pd.read_csv(REPORTS / "track_b_vs_track_a_comparison.csv")
    registry = pd.read_csv(REPORTS / "final_candidate_config_registry_v3.csv")

    integrated = build_integrated_table(track_a, track_b)
    role_policy = build_role_policy(integrated, registry)
    risk_policy = deployment_risk_policy()

    integrated.to_csv(REPORTS / "track_a_track_b_integrated_table.csv", index=False)
    role_policy.to_csv(REPORTS / "task_deployment_role_policy.csv", index=False)
    write_yaml(REPORTS / "deployment_risk_policy.yaml", risk_policy)
    write_deployment_score_policy(integrated)
    write_reviewer_response()
    write_benchmark_synthesis_card(integrated, comparison)
    write_benchmark_freeze_card(integrated, registry)

    return {
        "integrated": integrated,
        "role_policy": role_policy,
        "comparison": comparison,
    }


def build_integrated_table(track_a: pd.DataFrame, track_b: pd.DataFrame) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    for a in track_a.to_dict(orient="records"):
        task = a["task"]
        b_task = track_b[track_b["task"].eq(task)]
        b1 = metric_for_track(b_task, "B1_DOI_REFERENCE_HELDOUT")
        b2 = metric_for_track(b_task, "B2_ALLOY_FAMILY_HELDOUT")
        b3 = metric_for_track(b_task, "B3_PHASE_SOURCE_HELDOUT")
        b_values = [v for v in [b1, b2, b3] if pd.notna(v)]
        worst_b = min(b_values) if b_values else float("nan")
        drop = float(a["primary_metric_mean"]) - worst_b if pd.notna(worst_b) else float("nan")
        rows.append(
            {
                "task": task,
                "role": ROLES.get(task, ""),
                "Track_A_metric_name": a["primary_metric_name"],
                "Track_A_metric_mean": a["primary_metric_mean"],
                "Track_A_metric_std": a["primary_metric_std"],
                "B1_DOI_metric": b1,
                "B2_family_metric": b2,
                "B3_phase_source_metric_if_applicable": b3,
                "worst_Track_B_metric": worst_b,
                "absolute_drop_from_Track_A_to_worst_B": drop,
                "robustness_level": robustness_level(drop),
                "deployment_role": DEPLOYMENT_ROLES.get(task, ""),
                "caveat": caveat_for_task(task),
            }
        )
    return pd.DataFrame(rows)


def metric_for_track(task_rows: pd.DataFrame, track: str) -> float:
    rows = task_rows[task_rows["track"].eq(track)]
    if rows.empty:
        return float("nan")
    return float(rows.iloc[0]["primary_metric_mean"])


def robustness_level(drop: float) -> str:
    if pd.isna(drop):
        return "not_applicable"
    if drop <= 0.05:
        return "stable"
    if drop <= 0.15:
        return "moderate_drop"
    return "severe_drop"


def caveat_for_task(task: str) -> str:
    if task == "phase_risk_internal":
        return "Conservative phase-risk gate only; not phase fraction or L12 validation."
    return "Bulk literature benchmark; not coating validation or alloy-family extrapolation proof."


def build_role_policy(integrated: pd.DataFrame, registry: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for row in integrated.to_dict(orient="records"):
        task = row["task"]
        reg = registry[registry["task"].eq(task)].iloc[0]
        policy = DEPLOYMENT_POLICY[task]
        rows.append(
            {
                "task": task,
                "final_model": reg["selected_model"],
                "final_panel": reg["selected_panel"],
                "Track_A_primary_metric": row["Track_A_metric_mean"],
                "Track_B_worst_metric": row["worst_Track_B_metric"],
                "deployment_role": row["deployment_role"],
                **policy,
            }
        )
    return pd.DataFrame(rows)


def deployment_risk_policy() -> dict[str, Any]:
    return {
        "property_score_components": {
            "hv_regression_score": {"weight": 0.30, "role": "primary"},
            "hv_high_probability": {"weight": 0.20, "role": "primary"},
            "ys_high_probability": {"weight": 0.12, "role": "secondary"},
            "uts_high_probability": {"weight": 0.08, "role": "auxiliary"},
            "elong_good_probability": {"weight": 0.10, "role": "ductility_safety"},
        },
        "risk_penalty_components": {
            "phase_risk_penalty": {"weight": 0.15, "role": "conservative_gate"},
            "ood_penalty": {"weight": 0.20, "role": "strong_penalty"},
            "uncertainty_penalty": {"weight": 0.15, "role": "strong_penalty"},
            "dilution_instability_penalty": {"weight": 0.20, "role": "strong_penalty"},
        },
        "required_gates": [
            "no_extreme_ood",
            "no_extreme_uncertainty",
            "no_extreme_B2_Laves_Sigma_risk",
            "dilution_robust_under_AlSi10Mg",
            "candidate_has_experimental_feasibility_note",
        ],
        "recommended_candidate_roles": {
            "C0_baseline": {
                "description": "FeCoNiCr or FeCoNiCrAl/Ti baseline for comparison"
            },
            "C1_low_risk_balanced": {"description": "robust balanced candidate"},
            "C2_high_hardness_boundary": {
                "description": "high hardness but monitored phase-risk candidate"
            },
            "C3_dilution_robust_fallback": {
                "description": "candidate stable under dilution perturbation"
            },
        },
        "forbidden_claims": [
            "direct coating validation",
            "alloy-family extrapolation proof",
            "validated L12 nanoprecipitation strengthening",
            "phase fraction prediction",
            "replacement for target laser-cladding experiments",
        ],
    }


def write_deployment_score_policy(integrated: pd.DataFrame) -> None:
    lines = [
        "# Deployment score policy",
        "",
        "Track A remains the main interpolation benchmark because it uses the locked repeated RCV-LB-2026 protocol on the frozen releases.",
        "Track B drops show that DOI/reference-held-out, family-held-out, and source-held-out robustness is weaker than interpolation performance; deployment therefore needs OOD, uncertainty, dilution, and phase-risk gates.",
        "",
        "HV regression and HV-high are primary signals because they are the main hardness/property ranking outputs and retain the clearest deployment role.",
        "YS-high, UTS-high, and EL-good are gates or auxiliary signals rather than sole objectives because Track B drops are material and these labels cannot establish coating performance.",
        "Phase-risk is used conservatively as a penalty/gate, not as phase fraction prediction or L12 validation.",
        "Candidate ranking must be dilution-aware because deployment targets laser-clad FeCoNiCrAlTi on AlSi10Mg rather than isolated bulk alloys.",
        "Experimental validation remains mandatory for coating performance, phase constitution, and any mechanism claim.",
        "",
        "## Integrated robustness levels",
        "",
    ]
    for row in integrated.to_dict(orient="records"):
        lines.append(
            f"- `{row['task']}`: role `{row['deployment_role']}`, robustness `{row['robustness_level']}`."
        )
    write_text(REPORTS / "deployment_score_policy.md", "\n".join(lines) + "\n")


def write_reviewer_response() -> None:
    lines = [
        "# Reviewer benchmark response draft",
        "",
        "## 1. Why use repeated random CV as Track A?",
        "Track A is the declared interpolation benchmark for the frozen literature composition-property release. It estimates performance within the observed literature domain and is not framed as extrapolation proof.",
        "",
        "## 2. Does high Track A performance indicate leakage?",
        "Leakage audits found no exact row leakage, forbidden active features, target-leakage feature names, or raw dataset use. Track A overlap warnings are reported transparently and motivate Track B stress tests.",
        "",
        "## 3. Why did Track B drop?",
        "Track B deliberately holds out DOI/reference groups, alloy families, or phase data sources. Drops are expected diagnostics of reduced source/family robustness and motivate OOD and uncertainty gates.",
        "",
        "## 4. Are you claiming alloy-family extrapolation?",
        "No. Family-held-out Track B is a stress test only. It does not replace Track A and is not claimed as proof of alloy-family extrapolation.",
        "",
        "## 5. Are you claiming coating validation?",
        "No. The releases are bulk literature-informed benchmarks. Laser-cladded coating performance requires target experiments.",
        "",
        "## 6. Why exclude bridge data?",
        "Bridge laser-cladding/DED data are excluded from training and scoring in this stage to avoid mixing process-domain records with bulk performance labels.",
        "",
        "## 7. Why exclude NanoIndent from bulk HV?",
        "Nanoindentation is not mixed with bulk Vickers HV because the measurement scales and physical interpretation differ.",
        "",
        "## 8. Why treat DFT/DISMA/CALPHAD as prior/OOD only?",
        "They are not experimental labels in this release and are reserved for priors, sanity checks, OOD references, or filtering.",
        "",
        "## 9. How will candidate screening control extrapolation risk?",
        "Candidate screening must apply OOD, uncertainty, phase-risk, and dilution-instability penalties before any nomination is treated as experimentally actionable.",
        "",
        "## 10. Why is L12 only mechanism-readiness, not proof?",
        "L12 readiness is a heuristic signal. Validation requires direct experimental evidence such as TEM/SAED/HRTEM/STEM-EDS/APT-type characterization.",
    ]
    write_text(REPORTS / "reviewer_benchmark_response.md", "\n".join(lines) + "\n")


def write_benchmark_synthesis_card(integrated: pd.DataFrame, comparison: pd.DataFrame) -> None:
    severe = int((integrated["robustness_level"] == "severe_drop").sum())
    moderate = int((integrated["robustness_level"] == "moderate_drop").sum())
    lines = [
        "# Benchmark synthesis card",
        "",
        f"- Data release: `{DATA_RELEASE}`.",
        f"- Feature release: `{FEATURE_RELEASE}`.",
        f"- Benchmark protocol: `{BENCHMARK_PROTOCOL}`.",
        "- Track A is the main interpolation benchmark.",
        "- Track B is robustness stress testing only.",
        f"- Severe worst-Track-B drops: {severe}.",
        f"- Moderate worst-Track-B drops: {moderate}.",
        "- No model training, tuning, prediction generation, candidate generation, SHAP, LASSO feature selection, GA, RFECV, or SFS was performed in S5.1.",
        "- `dataset/` was not modified.",
        "",
        "## Integrated task decisions",
        "",
    ]
    for row in integrated.to_dict(orient="records"):
        lines.append(
            f"- `{row['task']}`: `{row['deployment_role']}`, worst Track B={row['worst_Track_B_metric']:.6g}, robustness `{row['robustness_level']}`."
        )
    write_text(REPORTS / "benchmark_synthesis_card.md", "\n".join(lines) + "\n")


def write_benchmark_freeze_card(integrated: pd.DataFrame, registry: pd.DataFrame) -> None:
    lines = [
        "# Benchmark freeze card",
        "",
        f"- Data release name: `{DATA_RELEASE}`.",
        f"- Feature release name: `{FEATURE_RELEASE}`.",
        f"- Benchmark protocol name: `{BENCHMARK_PROTOCOL}`.",
        "- No more model selection should occur before deployment model training.",
        "- Track C deployment model must use frozen configs and the deployment-risk policy.",
        "- Track A is an interpolation benchmark.",
        "- Track B is a robustness diagnostic.",
        "- No coating validation, alloy-family extrapolation proof, or L12 mechanism validation is claimed.",
        "",
        "## Track A and Track B summary",
        "",
    ]
    for row in integrated.to_dict(orient="records"):
        lines.append(
            f"- `{row['task']}`: Track A {row['Track_A_metric_name']}={row['Track_A_metric_mean']:.6g} +/- {row['Track_A_metric_std']:.6g}; worst Track B={row['worst_Track_B_metric']:.6g}; role `{row['deployment_role']}`."
        )
    lines.extend(["", "## Final models", ""])
    for row in registry.to_dict(orient="records"):
        lines.append(
            f"- `{row['task']}`: model `{row['selected_model']}`, panel `{row['selected_panel']}`."
        )
    write_text(REPORTS / "benchmark_freeze_card.md", "\n".join(lines) + "\n")


def write_yaml(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(yaml.safe_dump(payload, sort_keys=False), encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")
