from __future__ import annotations

import pandas as pd

from hea_v7.contracts import REPORTS


def write_candidate_reports() -> None:
    selected = pd.read_csv(REPORTS / "final_recommended_candidates.csv")
    ranking = pd.read_csv(REPORTS / "candidate_ranking_full.csv")
    write_interpretability_caveat()
    write_experimental_plan_stub(selected)
    write_final_candidate_report(selected, ranking)


def write_interpretability_caveat() -> None:
    lines = [
        "# Candidate interpretability caveat",
        "",
        "1. HV/HV-high models are physically consistent and can be primary ranking signals.",
        "2. YS-high has a processing-context dependence warning and is used only as a secondary gate.",
        "3. UTS-high is auxiliary, not a sole ranking criterion.",
        "4. EL-good has mixed interpretability and is used only as a ductility safety gate.",
        "5. Phase-risk is conservative and does not predict phase fraction.",
        "6. L12 probability/readiness is not L12 precipitation evidence.",
        "7. SHAP/interpretability supports model behavior consistency, not causal mechanism proof.",
        "8. Final candidates require laser-cladding validation.",
    ]
    (REPORTS / "candidate_interpretability_caveat.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_experimental_plan_stub(selected: pd.DataFrame) -> None:
    lines = [
        "# Candidate experimental plan stub",
        "",
        "ML ranking is not experimental validation.",
        "",
        "## Recommended powder compositions",
        "",
    ]
    for row in selected.to_dict(orient="records"):
        comp = ", ".join(f"{el} {row[el]:.1f} at.%" for el in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"])
        lines.append(f"- `{row['role_assignment']}` / `{row['candidate_id']}`: {comp}.")
    lines.extend(
        [
            "",
            "## Suggested validation order",
            "",
            "1. C0 baseline",
            "2. C1 balanced",
            "3. C3 dilution fallback",
            "4. C2 high-hardness boundary",
            "",
            "## Suggested characterization",
            "",
            "- Powder preparation / mixing note",
            "- Single-track laser cladding screening",
            "- Morphology and cracking inspection",
            "- Dilution measurement by EDS/EPMA",
            "- Multi-track follow-up only after single-track quality passes",
            "- OM/SEM/EDS for microstructure and dilution",
            "- XRD for phase",
            "- EBSD if available for grain/texture",
            "- HV mapping",
            "- Wear/corrosion/impact/energy absorption tests as available",
            "- TEM/SAED/HRTEM/STEM-EDS/APT only if claiming L12 mechanism",
        ]
    )
    (REPORTS / "candidate_experimental_plan_stub.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_final_candidate_report(selected: pd.DataFrame, ranking: pd.DataFrame) -> None:
    lines = [
        "# Final candidate report",
        "",
        "- Candidate generation is computational screening only.",
        "- Models are trained on bulk literature data.",
        "- Track B showed robustness drops, so OOD/uncertainty/phase-risk/dilution gates are mandatory.",
        "- AlSi10Mg dilution was simulated as deployment-time perturbation.",
        "- Final candidates require laser-cladding validation.",
        "- L12 readiness does not prove L12 precipitation.",
        "- YS/EL predictions have caveats from the S6.5 interpretability audit.",
        "- C2, if selected, is a boundary exploration candidate, not the safest recommendation.",
        "- No coating validation, alloy-family extrapolation proof, or L12 mechanism validation is claimed.",
        "",
        f"- Gate-pass candidates: {int(ranking['gate_pass'].sum())}.",
        f"- Gate-fail candidates: {int((~ranking['gate_pass'].astype(bool)).sum())}.",
        "- If all non-baseline candidates fail gates, no safe C1/C2/C3 recommendation is made.",
        "",
        "## Final recommendations",
        "",
    ]
    for row in selected.to_dict(orient="records"):
        lines.append(
            f"- `{row['role_assignment']}`: `{row['candidate_id']}`, robust_score={row['robust_score']:.4f}, caveats=`{row.get('caveat_flags', '')}`."
        )
    non_base_pass = ranking[ranking["gate_pass"].astype(bool) & ~ranking["candidate_id"].str.startswith("C0_")]
    if non_base_pass.empty:
        lines.extend(["", "## Top warning candidates not selected", ""])
        for row in ranking[~ranking["candidate_id"].str.startswith("C0_")].head(10).to_dict(orient="records"):
            lines.append(
                f"- `{row['candidate_id']}`: robust_score={row['robust_score']:.4f}, failed gates=`{row['caveat_flags']}`."
            )
    (REPORTS / "final_candidate_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
