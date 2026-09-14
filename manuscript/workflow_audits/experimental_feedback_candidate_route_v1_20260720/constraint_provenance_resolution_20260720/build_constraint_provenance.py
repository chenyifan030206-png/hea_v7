from __future__ import annotations

import csv
import hashlib
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
ELEMENTS = ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]

GRID_PATH = ROOT / "reports/candidate_grid.csv"
V2_PATH = ROOT / "reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_scores.csv"
REP_PATH = ROOT / "reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv"
VIRTUAL_PATH = ROOT / "reports/virtual_alloy_pool.csv"

SCRIPT_RANGES = {
    "Fe": (18, 30),
    "Co": (15, 28),
    "Ni": (20, 38),
    "Cr": (10, 24),
    "Al": (3, 10),
    "Ti": (1, 8),
}
TEX_RANGES = {
    "Fe": (18, 28),
    "Co": (15, 25),
    "Ni": (24, 36),
    "Cr": (14, 24),
    "Al": (4, 10),
    "Ti": (2, 8),
}

VCS = {
    "VC-1": (25, 19, 23, 23, 4, 6),
    "VC-2": (18, 15, 29, 24, 7, 7),
    "VC-3": (22, 15, 35, 18, 5, 5),
    "VC-4": (22, 21, 32, 16, 4, 5),
    "VC-5": (24, 20, 23, 23, 4, 6),
    "VC-6": (20, 16, 34, 24, 4, 2),
    "VC-S1": (19, 16, 28, 23, 6, 8),
}


def fmt_range(bounds: tuple[float, float]) -> str:
    return f"{bounds[0]:g}--{bounds[1]:g}"


def finite_ratio(num: pd.Series, den: pd.Series) -> pd.Series:
    return num / den.replace(0, float("nan"))


def active_masks(df: pd.DataFrame) -> dict[str, pd.Series]:
    masks: dict[str, pd.Series] = {}
    for el, (lo, hi) in TEX_RANGES.items():
        masks[f"{el}_range"] = df[el].between(lo, hi)
    alti = df["Al"] + df["Ti"]
    masks["sum_100"] = df[ELEMENTS].sum(axis=1).eq(100)
    masks["integer_grid"] = df[ELEMENTS].apply(lambda s: (s % 1).eq(0)).all(axis=1)
    masks["Al_plus_Ti"] = alti.between(6, 14)
    masks["Al_over_Ti"] = finite_ratio(df["Al"], df["Ti"]).between(0.5, 4.0)
    masks["Ni_over_AlTi"] = finite_ratio(df["Ni"], alti).between(2.0, 5.0)
    masks["FeCoNiCr_sum"] = df[["Fe", "Co", "Ni", "Cr"]].sum(axis=1).between(86, 94)
    combined = pd.Series(True, index=df.index)
    for mask in masks.values():
        combined &= mask
    masks["combined_active_tex_window"] = combined
    return masks


def observed(df: pd.DataFrame, expression: str) -> str:
    if expression in ELEMENTS:
        values = df[expression]
    elif expression == "sum_100":
        values = df[ELEMENTS].sum(axis=1)
    elif expression == "integer_grid":
        return "all six element coordinates are integer-valued"
    elif expression == "Al_plus_Ti":
        values = df["Al"] + df["Ti"]
    elif expression == "Al_over_Ti":
        values = finite_ratio(df["Al"], df["Ti"])
    elif expression == "Ni_over_AlTi":
        values = finite_ratio(df["Ni"], df["Al"] + df["Ti"])
    elif expression == "FeCoNiCr_sum":
        values = df[["Fe", "Co", "Ni", "Cr"]].sum(axis=1)
    else:
        return "not applicable"
    values = values.replace([float("inf"), float("-inf")], float("nan")).dropna()
    return f"{values.min():g}--{values.max():g}"


def write_matrix(grid: pd.DataFrame, masks: dict[str, pd.Series]) -> None:
    columns = [
        "constraint_name", "script_value", "active_tex_value", "planning_value",
        "audit_value", "observed_min_max_in_75885", "rows_passing",
        "first_introduced_source", "status", "interpretation",
    ]
    rows: list[dict[str, str]] = []
    audit_broad = (
        "_candidate_scoring_formula_lineage_closure_v1/02_CANDIDATE_SPACE_CONFIG_AUDIT.md; "
        "_ml_gap_closure_execution_v1/09_CANDIDATE_SPACE_CONSTRAINT_SCORE_FORMULA_AUDIT.md"
    )
    narrow_source = "docs/final_material_pool_gap_closure/S3_4_METHOD_NUMERIC_AND_FORMULA_PATCH.md"
    for el in ELEMENTS:
        rows.append({
            "constraint_name": f"{el}_lower_upper",
            "script_value": fmt_range(SCRIPT_RANGES[el]),
            "active_tex_value": fmt_range(TEX_RANGES[el]),
            "planning_value": "not numerically specified",
            "audit_value": audit_broad,
            "observed_min_max_in_75885": observed(grid, el),
            "rows_passing": f"{int(masks[f'{el}_range'].sum())}/75885",
            "first_introduced_source": narrow_source,
            "status": "MATCH" if SCRIPT_RANGES[el] == TEX_RANGES[el] else "CONFLICT_ACTIVE_TEX",
            "interpretation": (
                "Active Methods matches the frozen generation range."
                if SCRIPT_RANGES[el] == TEX_RANGES[el]
                else "Active Methods uses a narrower range taken from the later virtual-alloy design envelope."
            ),
        })
    extra = [
        ("sum_at_percent", "100", "100", "nominal composition library", "sum_100", "configs/candidate_space.yaml", "MATCH", "Hard generation constraint."),
        ("grid_step_at_percent", "1", "1", "virtual composition library", "integer_grid", "configs/candidate_space.yaml", "MATCH", "Inclusive integer grid; three configured baselines are added separately."),
        ("Al_plus_Ti", "4--14", "6--14", "chemistry plausibility tag; no numeric range", "Al_plus_Ti", narrow_source, "CONFLICT_ACTIVE_TEX", "Narrow lower bound belongs to the later design envelope, not the frozen generator."),
        ("Al_over_Ti", "0.5--4.0", "0.5--4.0", "chemistry plausibility tag; no numeric range", "Al_over_Ti", "configs/candidate_space.yaml", "MATCH_WITH_BASELINE_EXCEPTION", "Hard sweep constraint; configured baselines can bypass it."),
        ("Ni_over_AlTi", "2.0--7.0", "2.0--5.0", "chemistry plausibility tag; no numeric range", "Ni_over_AlTi", narrow_source, "CONFLICT_ACTIVE_TEX", "The upper bound 5.0 comes from the later design envelope."),
        ("FeCoNiCr_sum", ">=82", "86--94", "chemistry plausibility tag; no numeric range", "FeCoNiCr_sum", narrow_source, "CONFLICT_ACTIVE_TEX", "The active text adds both a higher lower bound and an upper bound absent from frozen generation."),
    ]
    for name, script, tex, planning, key, source, status, interpretation in extra:
        rows.append({
            "constraint_name": name,
            "script_value": script,
            "active_tex_value": tex,
            "planning_value": planning,
            "audit_value": audit_broad,
            "observed_min_max_in_75885": observed(grid, key),
            "rows_passing": f"{int(masks[key].sum())}/75885",
            "first_introduced_source": source,
            "status": status,
            "interpretation": interpretation,
        })
    rows.extend([
        {
            "constraint_name": "allowed_elements",
            "script_value": "Fe;Co;Ni;Cr;Al;Ti only",
            "active_tex_value": "Fe--Co--Ni--Cr--Al--Ti",
            "planning_value": "Fe--Co--Ni--Cr--Al--Ti",
            "audit_value": audit_broad,
            "observed_min_max_in_75885": "six columns only",
            "rows_passing": "75885/75885",
            "first_introduced_source": "configs/candidate_space.yaml",
            "status": "MATCH",
            "interpretation": "Hard system-definition constraint.",
        },
        {
            "constraint_name": "required_baseline_bypass",
            "script_value": "3 configured baselines inserted before deduplication; may violate sweep constraints",
            "active_tex_value": "not disclosed",
            "planning_value": "not disclosed",
            "audit_value": "candidate-grid source records baseline_flag and notes",
            "observed_min_max_in_75885": "3 baseline rows",
            "rows_passing": "3/75885 baseline_flag",
            "first_introduced_source": "configs/candidate_space.yaml; src/hea_v7/candidate_space.py",
            "status": "OMITTED_FROM_ACTIVE_TEX",
            "interpretation": "Explains observed Al/Ti=0 and Cr=25 extrema without indicating a generator defect.",
        },
        {
            "constraint_name": "composition_deduplication",
            "script_value": "deduplicate by Fe;Co;Ni;Cr;Al;Ti and keep first",
            "active_tex_value": "not disclosed",
            "planning_value": "not disclosed",
            "audit_value": "candidate generation implementation",
            "observed_min_max_in_75885": "75885 unique compositions",
            "rows_passing": "75885/75885",
            "first_introduced_source": "src/hea_v7/candidate_space.py",
            "status": "IMPLEMENTATION_DETAIL",
            "interpretation": "No hidden chemistry exclusion; duplicate baselines are collapsed if needed.",
        },
        {
            "constraint_name": "virtual_pool_A_descriptor_filter",
            "script_value": "not used by 23_generate_candidates.py",
            "active_tex_value": "not disclosed",
            "planning_value": "not part of frozen evidence construction",
            "audit_value": "atomic_size_mismatch_delta <= 6.6 in separate virtual-alloy generator",
            "observed_min_max_in_75885": "not evaluated as a frozen generation filter",
            "rows_passing": "not applicable",
            "first_introduced_source": "configs/virtual_alloy_constraints.yaml; src/hea_v7/virtual_alloy_constraints.py",
            "status": "SEPARATE_SECONDARY_SCREEN",
            "interpretation": "A later virtual-alloy design filter; it cannot be used to explain the 75,885 count.",
        },
        {
            "constraint_name": "REP_chemistry_windows",
            "script_value": "not used by candidate generation",
            "active_tex_value": "presented as hard generation constraints",
            "planning_value": "chemistry penalties and warnings during profile review",
            "audit_value": "soft penalties only; no candidate removal",
            "observed_min_max_in_75885": "all 75885 retained in REP ranking",
            "rows_passing": "75885/75885 retained",
            "first_introduced_source": "manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/scripts/run_rep_cand_v1.py",
            "status": "NOT_GENERATION_FILTER",
            "interpretation": "Chemistry windows influence review scores but do not define the frozen grid.",
        },
        {
            "constraint_name": "OOD_and_extreme_OOD_handling",
            "script_value": "not used by candidate generation",
            "active_tex_value": "T5 used in candidate review",
            "planning_value": "boundary evidence and role assignment",
            "audit_value": "OOD entries retained; extreme OOD restricted only for some role assignments",
            "observed_min_max_in_75885": "all 75885 retained",
            "rows_passing": "75885/75885 retained",
            "first_introduced_source": "_rep_cand_v1_collaborative_screening/06_FEASIBLE_POOL_AND_FILTERING_SUMMARY.md",
            "status": "NOT_GENERATION_FILTER",
            "interpretation": "Applicability-domain status is review evidence, not a hard candidate-space constraint.",
        },
        {
            "constraint_name": "dilution_expansion",
            "script_value": "7 deployment-time levels after generation",
            "active_tex_value": "not a candidate-generation constraint",
            "planning_value": "not part of nominal candidate count",
            "audit_value": "531195 rows = 75885 x 7; nominal level 0 has 75885 rows",
            "observed_min_max_in_75885": "not applicable",
            "rows_passing": "75885 nominal rows",
            "first_introduced_source": "configs/candidate_space.yaml; frozen v2 score table",
            "status": "POST_GENERATION_EXPANSION",
            "interpretation": "Does not alter the nominal candidate-space membership.",
        },
        {
            "constraint_name": "combined_active_tex_window",
            "script_value": "not used as one combined generator mask",
            "active_tex_value": "all stated element and ratio bounds",
            "planning_value": "not numerically specified",
            "audit_value": "retrospective sensitivity intersection only",
            "observed_min_max_in_75885": "subset of frozen grid",
            "rows_passing": f"{int(masks['combined_active_tex_window'].sum())}/75885",
            "first_introduced_source": narrow_source,
            "status": "WORDING_DEFECT_NOT_ELIGIBILITY_MASK",
            "interpretation": "The 29,111 rows are a derived intersection, not the source of the frozen 75,885 grid and not an approved experimental gate.",
        },
    ])
    pd.DataFrame(rows, columns=columns).to_csv(OUT / "CONSTRAINT_PROVENANCE_MATRIX.csv", index=False)


def vc_status(grid: pd.DataFrame, virtual: pd.DataFrame, masks: dict[str, pd.Series]) -> None:
    grid_keys = {tuple(int(x) for x in row) for row in grid[ELEMENTS].itertuples(index=False, name=None)}
    virtual_keys = {tuple(int(x) for x in row) for row in virtual[ELEMENTS].itertuples(index=False, name=None)}
    out = []
    for vc, values in VCS.items():
        row = pd.DataFrame([dict(zip(ELEMENTS, values))])
        vm = active_masks(row)
        checks = {key: bool(mask.iloc[0]) for key, mask in vm.items() if key != "combined_active_tex_window"}
        violations = [key for key, passed in checks.items() if not passed]
        satisfactions = [key for key, passed in checks.items() if passed]
        match = grid.loc[(grid[ELEMENTS] == pd.Series(values, index=ELEMENTS)).all(axis=1), "candidate_id"]
        out.append({
            "validation_composition": vc,
            **dict(zip(ELEMENTS, values)),
            "candidate_id_in_75885": match.iloc[0] if len(match) else "",
            "in_frozen_75885": tuple(values) in grid_keys,
            "in_derived_29111_window": bool(vm["combined_active_tex_window"].iloc[0]),
            "in_separate_virtual_alloy_pool_14726": tuple(values) in virtual_keys,
            **{f"passes_{key}": passed for key, passed in checks.items()},
            "violated_active_tex_constraints": ";".join(violations) if violations else "none",
            "satisfied_active_tex_constraints": ";".join(satisfactions),
            "interpretation": "Composition and role remain unchanged; narrow-window status is diagnostic only.",
        })
    pd.DataFrame(out).to_csv(OUT / "SEVEN_VC_CONSTRAINT_STATUS.csv", index=False)


def write_relationship(grid: pd.DataFrame, v2: pd.DataFrame, rep: pd.DataFrame, virtual: pd.DataFrame, masks: dict[str, pd.Series]) -> None:
    narrow = grid.loc[masks["combined_active_tex_window"], ELEMENTS]
    grid_keys = {tuple(row) for row in grid[ELEMENTS].itertuples(index=False, name=None)}
    narrow_keys = {tuple(row) for row in narrow.itertuples(index=False, name=None)}
    virtual_keys = {tuple(row) for row in virtual[ELEMENTS].itertuples(index=False, name=None)}
    rows = [
        ("frozen_nominal_candidate_grid", len(grid), "broad generator output including configured baselines"),
        ("frozen_v2_nominal_rows", len(v2), "dilution_level=0 rows"),
        ("REP_full_ranking_rows", len(rep), "one row per frozen nominal candidate"),
        ("derived_active_tex_intersection", len(narrow), "retrospective 29,111-row sensitivity subset; not a source pool"),
        ("separate_virtual_alloy_pool", len(virtual), "independent Pool A/B/C output; not the 29,111 subset"),
        ("virtual_pool_overlap_with_frozen_75885", len(virtual_keys & grid_keys), "composition-key overlap"),
        ("virtual_pool_overlap_with_derived_29111", len(virtual_keys & narrow_keys), "composition-key overlap"),
    ]
    pd.DataFrame(rows, columns=["set_name", "row_or_overlap_count", "formal_interpretation"]).to_csv(
        OUT / "SPACE_RELATIONSHIP_SUMMARY.csv", index=False
    )


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_hashes() -> None:
    paths = [
        GRID_PATH, V2_PATH, REP_PATH, VIRTUAL_PATH,
        ROOT / "scripts/23_generate_candidates.py",
        ROOT / "src/hea_v7/candidate_space.py",
        ROOT / "configs/candidate_space.yaml",
        ROOT / "src/hea_v7/virtual_alloy_constraints.py",
        ROOT / "configs/virtual_alloy_constraints.yaml",
        ROOT / "manuscript/latex/sections/03_materials_methods.tex",
        ROOT / "manuscript/latex/planning/final_manuscript_framework_vc_mainline.md",
    ]
    with (OUT / "PROTECTED_SOURCE_HASHES.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["file_path", "sha256", "modified_by_this_task"])
        for path in paths:
            writer.writerow([path.relative_to(ROOT).as_posix(), sha256(path), "false"])


def write_source_inventory() -> None:
    patterns = [
        "docs/final_material_pool_gap_closure/S3_4*",
        "manuscript/chapter_audits/ch03_3_candidate_space_prioritization/*",
        "manuscript/workflow_audits/**/*CANDIDATE_SPACE*",
        "manuscript/workflow_audits/**/*candidate_space*",
    ]
    paths: set[Path] = set()
    for pattern in patterns:
        paths.update(path for path in ROOT.glob(pattern) if path.is_file())
    paths.update([
        ROOT / "manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/06_FEASIBLE_POOL_AND_FILTERING_SUMMARY.md",
        ROOT / "manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/CANDIDATE_SOURCE_AUDIT.md",
        ROOT / "manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/DRY_RUN_DECISION_REPORT.md",
        ROOT / "manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/DRY_RUN_CANDIDATE_SHORTLIST.csv",
        ROOT / "manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/ACQUISITION_SENSITIVITY_PLAN.md",
    ])
    rows = []
    for path in sorted(paths):
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        lower = text.lower()
        rows.append({
            "file_path": path.relative_to(ROOT).as_posix(),
            "file_type": path.suffix.lstrip("."),
            "bytes": path.stat().st_size,
            "mentions_candidate_space": "candidate" in lower,
            "mentions_constraints": "constraint" in lower or "约束" in text,
            "mentions_75885": "75885" in lower or "75,885" in lower,
            "mentions_29111": "29111" in lower or "29,111" in lower,
            "read_status": "scanned_full_text",
        })
    pd.DataFrame(rows).to_csv(OUT / "S3_4_SOURCE_AUDIT_INVENTORY.csv", index=False)


def main() -> None:
    grid = pd.read_csv(GRID_PATH)
    v2_all = pd.read_csv(V2_PATH, usecols=["candidate_id", "dilution_level", *ELEMENTS])
    v2 = v2_all.loc[v2_all["dilution_level"].eq(0)].copy()
    rep = pd.read_csv(REP_PATH, usecols=["candidate_id_or_row", *ELEMENTS])
    virtual = pd.read_csv(VIRTUAL_PATH)
    if len(grid) != 75885 or len(v2) != 75885 or len(rep) != 75885:
        raise RuntimeError(f"Frozen row-count mismatch: grid={len(grid)}, v2={len(v2)}, rep={len(rep)}")
    if grid["candidate_id"].nunique() != 75885 or rep["candidate_id_or_row"].nunique() != 75885:
        raise RuntimeError("Candidate IDs are not unique")
    if set(grid["candidate_id"]) != set(v2["candidate_id"]) or set(grid["candidate_id"]) != set(rep["candidate_id_or_row"]):
        raise RuntimeError("Frozen candidate ID sets disagree")
    masks = active_masks(grid)
    if int(masks["combined_active_tex_window"].sum()) != 29111:
        raise RuntimeError("Derived narrow-window count is not 29,111")
    if len(virtual) != 14726:
        raise RuntimeError(f"Unexpected virtual-alloy pool count: {len(virtual)}")
    write_matrix(grid, masks)
    vc_status(grid, virtual, masks)
    write_relationship(grid, v2, rep, virtual, masks)
    write_hashes()
    write_source_inventory()


if __name__ == "__main__":
    main()
