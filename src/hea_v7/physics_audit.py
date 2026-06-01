from __future__ import annotations

import pandas as pd

from hea_v7.contracts import REPORTS


RULES = {
    "performance_hv_regression": [
        "Al/Ti, atomic-size mismatch, VEC/BCC_B2 stabilizer, melting/modulus descriptors may support hardness trends.",
        "Excessive B2/Laves risk should be treated cautiously.",
    ],
    "performance_hv_high_cls": [
        "Al/Ti, atomic-size mismatch, VEC/BCC_B2 stabilizer, melting/modulus descriptors may support high-hardness trends.",
        "Excessive B2/Laves risk should be treated cautiously.",
    ],
    "performance_ys_high_cls": [
        "Strength-related signals should be composition/physical descriptor consistent.",
        "Track B drops prevent overclaiming.",
    ],
    "performance_uts_high_cls": [
        "Strength-related signals should be composition/physical descriptor consistent.",
        "Track B drops prevent overclaiming.",
    ],
    "performance_elong_good_cls": [
        "Intermetallic/B2/Laves/Sigma risk should not appear as strong positive ductility driver without caveat.",
        "FCC stabilizer features may be positive/protective if observed.",
    ],
    "phase_risk_internal": [
        "B2/Laves/Sigma risk should reflect Al/Ti/refractory/BCC_B2 stabilizer/atomic-size mismatch descriptors where present.",
        "L12_present is phase-risk signal only, not mechanism proof.",
    ],
}

POSITIVE_HARDNESS_TERMS = [
    "Al",
    "Ti",
    "atomic_size_mismatch",
    "VEC",
    "BCC_B2",
    "melting",
    "modulus",
    "Laves_risk",
    "B2_risk",
]
DUCTILITY_RISK_TERMS = ["B2_risk", "Laves_risk", "Sigma", "IM_", "BCC_B2"]
PHASE_RISK_TERMS = ["Al", "Ti", "refractory", "BCC_B2", "atomic_size_mismatch", "Laves", "B2", "Sigma"]
PROCESSING_GROUP = "X_processing_context"


def run_physics_audit() -> dict[str, pd.DataFrame]:
    shap_global = pd.read_csv(REPORTS / "shap_global_importance.csv")
    shap_group = pd.read_csv(REPORTS / "shap_group_importance.csv")
    physics = physics_consistency(shap_global)
    processing = processing_context_dependence(shap_group)
    phase = phase_risk_audit(shap_global)
    physics.to_csv(REPORTS / "physics_consistency_audit.csv", index=False)
    processing.to_csv(REPORTS / "processing_context_dependence_audit.csv", index=False)
    phase.to_csv(REPORTS / "phase_risk_physics_audit.csv", index=False)
    write_mechanism_proxy_audit(shap_global)
    return {"physics": physics, "processing": processing, "phase": phase}


def physics_consistency(shap_global: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for task, rules in RULES.items():
        top = top_features(shap_global, task, 30)
        if task in {"performance_hv_regression", "performance_hv_high_cls"}:
            supporting = feature_matches(top, POSITIVE_HARDNESS_TERMS)
            contradictory = []
        elif task == "performance_elong_good_cls":
            supporting = feature_matches(top, ["FCC_stabilizer", "FeCoNi", "VEC"])
            contradictory = feature_matches(top[:12], DUCTILITY_RISK_TERMS)
        elif task == "phase_risk_internal":
            supporting = feature_matches(top, PHASE_RISK_TERMS)
            contradictory = []
        else:
            supporting = feature_matches(top, ["VEC", "modulus", "atomic", "Al", "Ti", "strength"])
            contradictory = []
        level = consistency_level(supporting, contradictory, top)
        rows.append(
            {
                "task": task,
                "expected_rule": " ".join(rules),
                "supporting_top_features": ";".join(supporting[:12]),
                "contradictory_top_features": ";".join(contradictory[:12]),
                "consistency_level": level,
                "caveat": "Model interpretation only; not causal physics or mechanism proof.",
            }
        )
    return pd.DataFrame(rows)


def processing_context_dependence(shap_group: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for task, frame in shap_group.groupby("task"):
        ranked = frame.sort_values("normalized_group_importance", ascending=False).reset_index(drop=True)
        proc = ranked[ranked["feature_group"].eq(PROCESSING_GROUP)]
        if proc.empty:
            importance = 0.0
            rank = None
        else:
            importance = float(proc.iloc[0]["normalized_group_importance"])
            rank = int(proc.index[0] + 1)
        level = "high" if importance > 0.30 else "moderate" if importance > 0.15 else "low"
        rows.append(
            {
                "task": task,
                "processing_group_importance": importance,
                "rank_among_feature_groups": rank,
                "context_dependence_level": level,
                "high_context_dependence_warning": "yes" if importance > 0.30 else "no",
                "interpretation_note": "Processing context dependence warning is diagnostic only.",
            }
        )
    return pd.DataFrame(rows)


def phase_risk_audit(shap_global: pd.DataFrame) -> pd.DataFrame:
    top = top_features(shap_global, "phase_risk_internal", 40)
    drivers = {
        "B2": feature_matches(top, ["B2", "Al", "Ti", "BCC_B2"]),
        "Laves": feature_matches(top, ["Laves", "refractory", "Ti", "Nb", "Zr", "Hf", "atomic_size"]),
        "Sigma": feature_matches(top, ["Sigma", "Cr", "Mo", "refractory"]),
    }
    rows = []
    for label, feats in drivers.items():
        rows.append(
            {
                "phase_risk_signal": label,
                "supporting_top_features": ";".join(feats[:12]),
                "reasonable_driver_status": "yes" if feats else "mixed",
                "caveat": "Phase-risk model interpretation only; not phase fraction or mechanism validation.",
            }
        )
    return pd.DataFrame(rows)


def top_features(shap_global: pd.DataFrame, task: str, n: int) -> list[str]:
    rows = shap_global[shap_global["task"].eq(task)].sort_values("mean_abs_shap", ascending=False)
    return rows["feature"].head(n).astype(str).tolist()


def feature_matches(features: list[str], terms: list[str]) -> list[str]:
    return [feat for feat in features if any(term.lower() in feat.lower() for term in terms)]


def consistency_level(supporting: list[str], contradictory: list[str], top: list[str]) -> str:
    if contradictory and not supporting:
        return "contradictory"
    if contradictory and supporting:
        return "mixed"
    if supporting:
        return "consistent"
    if top:
        return "mixed"
    return "insufficient"


def write_mechanism_proxy_audit(shap_global: pd.DataFrame) -> None:
    proxy_features = [
        "Al_plus_Ti",
        "Al_over_Ti_safe",
        "Ni_over_AlTi_safe",
        "BCC_B2_stabilizer_sum",
        "L12_readiness_heuristic",
        "B2_risk_heuristic",
        "Laves_risk_heuristic",
    ]
    rows = []
    for feat in proxy_features:
        subset = shap_global[shap_global["feature"].eq(feat)]
        if subset.empty:
            rows.append(f"- `{feat}`: not among active/top reported rows.")
        else:
            tasks = "; ".join(
                f"{r.task} rank {int(r.shap_rank)}" for r in subset.sort_values("shap_rank").itertuples()
            )
            rows.append(f"- `{feat}`: {tasks}.")
    lines = [
        "# Mechanism proxy audit",
        "",
        "- These are readiness/risk proxies.",
        "- They are not direct microstructural observations.",
        "- L12 strengthening requires TEM/SAED/HRTEM/STEM-EDS/APT-type evidence.",
        "- SHAP consistency supports model interpretability, not mechanism proof.",
        "- No candidate compositions were generated in this stage.",
        "",
        "## Proxy feature observations",
        "",
        *rows,
    ]
    (REPORTS / "mechanism_proxy_audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
