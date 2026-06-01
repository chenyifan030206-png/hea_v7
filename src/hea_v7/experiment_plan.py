from __future__ import annotations

from itertools import product
from typing import Any

import pandas as pd

from hea_v7.contracts import CONFIGS, REPORTS, load_yaml
from hea_v7.powder_recipe import ELEMENTS, shortlist_frame


EFFECTIVE_ELEMENTS = ["Fe", "Co", "Ni", "Cr", "Al", "Ti", "Si", "Mg"]


def load_plan_config() -> dict[str, Any]:
    return load_yaml(CONFIGS / "single_track_plan.yaml")


def build_single_track_matrix() -> pd.DataFrame:
    cfg = load_plan_config()
    shortlist = shortlist_frame()
    rows = []
    c0 = shortlist[shortlist["role"].eq("C0_baseline")].iloc[0]
    exp_id = 1
    stage1 = cfg["stage_1_process_window_on_C0"]
    for power, speed in product(stage1["laser_power_W"], stage1["scan_speed_mm_min"]):
        rows.append(experiment_row(exp_id, "stage_1_C0_process_window", c0, power, speed, stage1, 1, "screen C0 process window", "mandatory"))
        exp_id += 1
    stage2 = cfg["stage_2_candidate_confirmation"]
    for role in stage2["candidate_roles"]:
        cand = shortlist[shortlist["role"].eq(role)].iloc[0]
        for setting_idx in [1, 2]:
            for repeat in range(1, int(stage2["repeats"]) + 1):
                row = experiment_row(exp_id, "stage_2_candidate_confirmation", cand, f"best_C0_setting_{setting_idx}", f"best_C0_setting_{setting_idx}", stage2, repeat, "confirm candidate using narrowed C0 window", "recommended")
                rows.append(row)
                exp_id += 1
    matrix = pd.DataFrame(rows)
    matrix.to_csv(REPORTS / "single_track_experiment_matrix.csv", index=False)
    return matrix


def experiment_row(exp_id: int, stage: str, cand: pd.Series, power: Any, speed: Any, cfg: dict[str, Any], repeat_id: int, purpose: str, priority: str) -> dict[str, Any]:
    return {
        "experiment_id": f"ST_{exp_id:03d}",
        "stage": stage,
        "candidate_role": cand["role"],
        "candidate_id": cand["candidate_id"],
        **{f"{el}_at": cand[f"{el}_at"] for el in ELEMENTS},
        "laser_power_W": power,
        "scan_speed_mm_min": speed,
        "powder_feed_rate_g_min": cfg["powder_feed_rate_g_min"],
        "shielding_gas": cfg["shielding_gas"],
        "spot_size_mm": cfg["spot_size_mm"],
        "preheat": cfg["preheat"],
        "repeat_id": repeat_id,
        "purpose": purpose,
        "priority": priority,
        "notes": "lab_default_required for machine-specific parameters; single-track only",
    }


def expected_diluted_compositions() -> pd.DataFrame:
    cfg = load_plan_config()
    shortlist = shortlist_frame()
    substrate = cfg["substrate"]["composition_at_percent"]
    levels = [float(v) for v in cfg["dilution_levels_for_measurement_plan"]]
    rows = []
    for cand in shortlist.to_dict(orient="records"):
        powder = {el: float(cand[f"{el}_at"]) for el in ELEMENTS}
        for level in levels:
            raw = {el: (1.0 - level) * powder.get(el, 0.0) + level * substrate.get(el, 0.0) for el in EFFECTIVE_ELEMENTS}
            total = sum(raw.values())
            eff = {el: 100.0 * raw[el] / total for el in EFFECTIVE_ELEMENTS}
            rows.append(
                {
                    "role": cand["role"],
                    "candidate_id": cand["candidate_id"],
                    "dilution_level": level,
                    **{f"{el}_eff_at": eff[el] for el in EFFECTIVE_ELEMENTS},
                    "composition_sum": sum(eff.values()),
                }
            )
    frame = pd.DataFrame(rows)
    frame.to_csv(REPORTS / "expected_diluted_composition_ranges.csv", index=False)
    return frame


def write_all_experiment_reports() -> dict[str, pd.DataFrame]:
    matrix = build_single_track_matrix()
    dilution = expected_diluted_compositions()
    write_single_track_plan(matrix)
    write_dilution_plan(dilution)
    write_characterization_matrix()
    write_risk_register()
    write_paper_figure_plan()
    write_s8_summary(matrix)
    return {"matrix": matrix, "dilution": dilution}


def write_single_track_plan(matrix: pd.DataFrame) -> None:
    lines = [
        "# Single-track laser-cladding experiment plan",
        "",
        "## Objective",
        "",
        "First validate cladding formability, cracking, dilution, and basic hardness before any multi-track coating.",
        "",
        "## Candidate order",
        "",
        "1. C0 baseline",
        "2. C1 balanced",
        "3. C3 dilution fallback",
        "4. C2 high-hardness boundary if resources allow",
        "5. R1 reserve only if replacing C1/C3 or if resources allow",
        "",
        "## Process window logic",
        "",
        "- Stage 1 screens C0 over 1400/1600/1800 W and 400/600/800 mm/min.",
        "- Stage 2 applies the best two C0 settings to C1, C3, and C2 with two repeats.",
        "- Powder feed is a placeholder 8 g/min or lab default; spot size requires lab_default_required.",
        "",
        "## Stop criteria",
        "",
        "- severe cracking",
        "- severe lack of fusion",
        "- excessive balling",
        "- severe substrate melting/collapse",
        "- dilution visually excessive",
        "- powder feeding instability",
        "",
        "## Success criteria",
        "",
        "- continuous bead",
        "- acceptable wetting",
        "- no macro cracks",
        "- moderate dilution",
        "- measurable coating thickness",
        "- stable powder feeding",
        "- hardness higher than baseline/substrate trend if measurable",
        "",
        "## Measured outputs",
        "",
        "- bead geometry, cracks/pores, dilution, effective composition, phase screening, hardness mapping",
        "",
        f"- Planned single-track experiments: {len(matrix)}.",
        "- Best process for multi-track follow-up should be chosen only after morphology, cracking, dilution, and preliminary hardness are reviewed.",
    ]
    (REPORTS / "single_track_experiment_plan.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_dilution_plan(dilution: pd.DataFrame) -> None:
    lines = [
        "# AlSi10Mg dilution measurement plan",
        "",
        "- Dilution matters because nominal powder composition is not final coating composition.",
        "- Expected diluted effective compositions are saved in `reports/expected_diluted_composition_ranges.csv` for d = 0, 0.03, 0.05, 0.10, 0.20.",
        "- Use EDS/EPMA line scans or area scans across coating, interface, and substrate.",
        "- Measure Fe/Co/Ni/Cr/Al/Ti/Si/Mg.",
        "- Estimate dilution ratio using Si and Mg as substrate tracers where possible.",
        "- Record measured dilution and compare to simulated d levels.",
        "- Use measured effective composition in later model re-evaluation.",
        "- If dilution differs strongly from simulation, do not overinterpret ML candidate ranking.",
    ]
    (REPORTS / "al-si10mg_dilution_measurement_plan.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_characterization_matrix() -> None:
    rows = [
        ("Visual / stereomicroscope", "bead continuity, cracking, balling", "yes", "no", "all single tracks", "continuity/crack/balling flags", "stop/go"),
        ("OM/SEM", "morphology, porosity, cracks, dilution zone", "yes", "support", "C0/C1/C3/C2", "defect and interface observations", "process narrowing"),
        ("EDS/EPMA", "composition, dilution, segregation", "yes", "support", "C0/C1/C3/C2", "effective composition and dilution", "model re-evaluation"),
        ("XRD", "FCC/BCC/B2/intermetallic screening", "yes", "support", "successful beads", "phase peaks", "phase-risk check; no L12 overclaim"),
        ("HV microhardness", "cross-section profile", "yes", "no", "successful beads", "5-10 points per region if possible", "property screen"),
        ("EBSD", "grain structure, texture, phase support", "no", "support", "best tracks", "grain/texture/indexing", "microstructure support"),
        ("TEM/SAED/HRTEM/STEM-EDS/APT", "nanoscale coherent precipitate evidence", "no", "yes", "only selected mechanism sample", "precipitate evidence", "required for L12 claim"),
        ("Wear", "tribology", "optional", "no", "best coatings", "wear rate", "future performance"),
        ("Corrosion 3.5 wt.% NaCl", "corrosion support", "optional", "no", "best coatings", "corrosion current/potential", "future performance"),
        ("Impact/drop-weight/energy absorption", "damage tolerance", "optional", "no", "best coatings", "absorbed energy/damage", "future performance"),
        ("Nanoindentation", "local mechanical support", "optional", "no", "local regions", "local modulus/hardness", "not bulk HV replacement"),
    ]
    lines = ["# Characterization test matrix", "", "| test | purpose | required first screening | required mechanism claim | sample priority | output metric | decision use |", "|---|---|---|---|---|---|---|"]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    (REPORTS / "characterization_test_matrix.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_risk_register() -> None:
    risks = [
        ("Al substrate melting / excessive dilution", "all", "high", "start with single-track window; inspect bead and cross-section", "dilution and morphology data"),
        ("cracking from thermal stress or brittle phase", "C2 especially", "high", "stop severe cracking; compare C0/C1/C3 first", "visual/SEM crack evidence"),
        ("B2/Laves/Sigma/intermetallic formation", "C2, high Al/Ti cases", "medium-high", "XRD/SEM/EDS; TEM only for nanoscale claims", "phase evidence"),
        ("powder oxidation", "all", "medium", "dry storage, inert handling where possible", "oxygen/powder certificate"),
        ("poor powder feeding from mixed elemental powders", "all", "medium", "record PSD, mixing, feeding stability", "feed logs"),
        ("density/melting point mismatch among powders", "all", "medium", "consistent mixing; check unmelted particles", "SEM/EDS"),
        ("OOD model risk under dilution", "all", "high", "treat ML as screening only", "measured dilution and re-evaluation"),
        ("nominal powder composition not equal coating composition", "all", "high", "EDS/EPMA dilution measurement", "effective composition"),
        ("L12 not detectable without TEM/APT", "C1/C3/R1", "medium", "do not claim L12 without nanoscale evidence", "TEM/APT evidence"),
        ("C2 high-risk boundary may fail formability", "C2", "high", "test after C0/C1/C3", "single-track quality"),
    ]
    lines = ["# Experimental risk register", "", "| risk description | affected candidates | severity | mitigation | evidence needed |", "|---|---|---|---|---|"]
    lines.extend("| " + " | ".join(row) + " |" for row in risks)
    (REPORTS / "experimental_risk_register.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_paper_figure_plan() -> None:
    lines = [
        "# Paper figure plan",
        "",
        "1. Workflow figure: evidence-weighted data governance -> Track A/B benchmark -> deployment risk policy -> virtual alloy screening -> experiment.",
        "2. Data governance figure: performance/phase/prior/excluded roles.",
        "3. Track A/B benchmark figure: interpolation versus robustness stress test.",
        "4. Feature/interpretability figure: SHAP group importance and physics consistency.",
        "5. Candidate screening figure: candidate scores, OOD, uncertainty, phase-risk, dilution stability.",
        "6. Experimental design figure: C0/C1/C3/C2 compositions and single-track matrix.",
        "7. Future result figures: bead morphology, EDS dilution, XRD, HV map, TEM if L12 claim.",
    ]
    (REPORTS / "paper_figure_plan.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_s8_summary(matrix: pd.DataFrame) -> None:
    lines = [
        "# S8 experiment planning summary",
        "",
        "- S8 froze the experimental shortlist and powder recipes.",
        "- No new model training occurred.",
        "- No new candidate generation occurred.",
        "- Candidate selection remains computational screening.",
        "- C0/C1/C3 are recommended first.",
        "- C2 is high-risk boundary and optional.",
        "- R1 is reserve.",
        "- Single-track validation must precede multi-track coating.",
        "- Final coating composition must be measured because dilution is significant.",
        "- L12 mechanism requires nanoscale evidence.",
        f"- Single-track experiment count: {len(matrix)}.",
        "- dataset/ was not modified.",
    ]
    (REPORTS / "s8_experiment_planning_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

