"""Export only traceable data for the local condensed review."""
import csv
import hashlib
import io
import re
import subprocess
import sys
from decimal import Decimal
from pathlib import Path

DRAFT = Path(__file__).resolve().parent
ROOT = Path(sys.argv[1]).resolve()
DEST = DRAFT / "supplementary_data"
AUDIT = "manuscript/workflow_audits/"
TENSILE = "manuscript/latex/exp/tensile_authoritative_20261124/"
COMMIT = "15b6bae04ac95c8ba6a272c75f63bd3080f2b9b0"
TRACE = []


def repo_blob(path):
    if ":" in path:
        return subprocess.check_output(["git", "-C", str(ROOT), "show", path])
    return (ROOT / path).read_bytes()


def rows(path):
    return list(csv.DictReader(io.StringIO(repo_blob(path).decode("utf-8-sig"))))


def write(path, records):
    assert records, path
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def export(number, name, records, sources, scope, pending=""):
    filename = f"Data_S{number}_{name}.csv"
    write(DEST / filename, records)
    for path, blob in sources.items():
        TRACE.append(dict(file=filename, status="PARTIAL" if pending else "EXPORTED",
                          source=path, sha256=hashlib.sha256(blob).hexdigest(),
                          rows=len(records), scope_units=scope, pending=pending))


def fields(record, names):
    return {name: record[name] for name in names.split()}


def table(number, name, path, scope, pending="", keep=None, select=lambda _: True):
    export(number, name, [fields(r, keep) if keep else r for r in rows(path) if select(r)],
           {path: repo_blob(path)}, scope, pending)


fig4 = AUDIT + "s4_1_dataset_coverage_fig4_20260605/Fig4_source_property_distributions.csv"
table(6, "dataset_distributions", fig4, "Figure 4(b): hardness in HV, YS and UTS in MPa, EL in percent.",
      "Record-level plot distribution not included in this summary.")
counts = AUDIT + "s4_1_dataset_coverage_fig4_20260605/Fig4_source_task_counts.csv"
coverage, coverage_sources = [], {counts: repo_blob(counts)}
for r in rows(counts):
    source = r["source_path"]
    coverage_sources[source] = repo_blob(source)
    active = rows(source)
    assert len(active) == int(r["sample_count"])
    coverage.append(r | dict(distinct_canonical_formula=len({v["canonical_formula"] for v in active}),
                             distinct_fingerprint_1e_3=len({v["composition_fingerprint_1e-3"] for v in active})))
export(6, "task_coverage", coverage, coverage_sources,
       "Archived Figure 4 coverage counts and independent present-release key counts; counts have no units.",
       "Phase-risk: archived 2563 vs present-release distinct canonical formulas 1670 and 1e-3 fingerprints 1588. Deduplication lineage not reconciled.")
table(7, "phase_label_cooccurrence", AUDIT + "s4_1_dataset_coverage_fig4_v2/Fig4_source_phase_cooccurrence_matrix.csv",
      "Nine labels; counts; diagonal gives label prevalence, off-diagonal joint-positive counts.")
table(8, "feature_optimization", AUDIT + "s4_2_fig5_plotting_layer_alignment_20260609/FIG5A_FEATURE_GAIN_ONLY_V7_SOURCE.csv",
      "Figure 5(a) display layer: dimensionless metrics and feature counts; not a matched-protocol ablation.",
      keep="task metric_name fs0_value optimized_value feature_gain feature_from feature_to plotting_metric_layer")
table(9, "oof_performance", AUDIT + "s42_author_final_integration_20261102/FIG5_FIG6_CLAIM_NUMERIC_CHECK.csv",
      "Figure 6 audit: hardness errors in HV; other performance metrics dimensionless; classification counts.",
      "Task-level published diagnostics, not per-record OOF predictions. Excludes unresolved phase macro aggregation.",
      keep="figure task metric approved_value existing_csv_check aggregation records status",
      select=lambda r: r["figure"].startswith("6") and
      (r["task"] != "phase-risk" or r["metric"] == "micro_PR_AUC"))
table(10, "phase_labelwise_metrics",
      "manuscript/latex/drafts/s4_1_surrogate_performance_diagnostics_20260603/S4_1_PHASE_RISK_LABELWISE_METRICS.csv",
      "Figure 6(d) label-level mean and per-seed PR-AUC from archived diagnostics; dimensionless; not the locked macro metric.",
      "ROC-AUC not reported in this layer; do not use legacy prevalence for the active release.",
      keep="phase_label pr_auc_seed1 pr_auc_seed2 pr_auc_mean")
fig7 = AUDIT + "s4_3_fig7_source_package_20260610/"
display = AUDIT + "s4_3_shap_formal_final_v4_20260609/final_display_feature_table.csv"
hv_display = AUDIT + "fig6_hv_reg_v2_20260609/hv_reg_intrinsic_shap_ranking_used_for_figure.csv"
export(11, "shap_display_importance",
       [dict(task="HV regression", rank=r["rank"], feature=r["raw_feature"], display=r["display"],
             mean_abs_shap=r["mean_abs_shap"]) for r in rows(hv_display)] + rows(display),
       {p: repo_blob(p) for p in (hv_display, display)},
       "Mean absolute SHAP in model-output units; six task-specific display subsets; hardness regression in HV.",
       "Final complete six-task importance matrix and feature-permutation match not verified.")
table(12, "shap_dependence_panel_index", fig7 + "S4_3_FIG7_DEPENDENCE_SOURCE.csv",
      "24 panels; axes, colour, count and trend metadata only; no source points.",
      "Final pointwise dependence arrays and marker/fit selections are not verified.",
      keep="task panel_id x_feature_raw x_feature_display y_shap_feature_raw y_shap_feature_display color_feature_raw color_feature_display n_points trend_method threshold_or_reference_line")
table(13, "phase_labelwise_shap_top10", fig7 + "S4_3_PHASE_RISK_LABELWISE_SHAP_TOP10.csv",
      "Nine labels x ten descriptors; mean absolute SHAP in model-output units.")

coords = "manuscript/latex/figures/fig8/source/fig8_compmap_coordinates_v7.csv"
rank_path = "reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv"
ranking = {r["candidate_id_or_row"]: r for r in rows(rank_path)}
composition = "Fe Co Ni Cr Al Ti"
scores = "O1_hardness_benefit O2_strength_threshold O3_ductility_safety O4_phase_safety OOD_warning"
space = []
for r in rows(coords):
    raw = ranking[r["candidate_id_or_row"]]
    assert r["pareto_front_rank"] == raw["pareto_front_rank"]
    assert abs(float(r["O5_applicability_boundary"]) - float(raw["O5_applicability_boundary"])) < 1e-12
    space.append(r | fields(raw, composition + " " + scores))
assert len(space) == len({r["candidate_id_or_row"] for r in space}) == len(ranking) == 75885
assert sum(r["pareto_front_rank"] == "0" for r in space) == 978
export(14, "candidate_space", space, {p: repo_blob(p) for p in (coords, rank_path)},
       "Atomic percent; layout-only coordinates; T1-T4 frozen scores; T5 separate; original rank.")

path = f"{COMMIT}:{TENSILE}TENSILE_RESULTS.csv"
sources = {path: repo_blob(path)}
author = DRAFT / "chat_handoff_20261210/SI_S4_G_D_ADDENDUM.md"
sources[author.relative_to(DRAFT).as_posix()] = author.read_bytes()
hardness = {"A": ("376.77", "8.98"), "B": ("472.60", "3.19"),
            "C": ("402.54", "24.15"), "D": ("311.58", "16.82")}
mechanical, samples = [], []
for r in rows(path):
    alloy = r["alloy"]
    source = f"{COMMIT}:{TENSILE}raw/{alloy}_1.csv"
    sources[source] = repo_blob(source)
    raw = csv.reader(io.StringIO(sources[source].decode("gb18030")))
    xy = []
    for index, row in enumerate(raw, 1):
        if index > 2 and row and row[0].strip():
            xy.append((float(row[3]), float(row[4]), index))
    peak_pos = max(range(len(xy)), key=lambda i: xy[i][1])
    peak = xy[peak_pos]
    el = float(r["EL_pct"])
    j = next(i for i, (a, b) in enumerate(zip(xy, xy[1:])) if a[0] <= el <= b[0] and b[0] > a[0])
    lo, hi = xy[j:j+2]
    curve = xy[:j+1] + [(el, lo[1] + (hi[1]-lo[1])*(el-lo[0])/(hi[0]-lo[0]), None)]
    work = sum((b[0]-a[0])*(a[1]+b[1])/200 for a, b in zip(curve, curve[1:]))
    nearest = {}
    for target in (1, 2, 4, 6, 8, 10, 20, 30):
        if target <= peak[0]:
            point = min(xy[:peak_pos+1], key=lambda t: abs(t[0]-target))
            nearest[target] = point
            samples.append(dict(alloy=alloy, target_strain_pct=target, strain_pct=point[0],
                                engineering_stress_MPa=point[1], raw_csv_row=point[2]))
    step = f"{nearest[2][1]-nearest[1][1]:.2f}" if 2 in nearest else ""
    assert Decimal(r["UTS_MPa"]) - Decimal(r["Rp02_MPa"]) == Decimal(r["UTS_minus_Rp02_MPa"])
    mechanical.append(fields(r, "alloy specimen_count Rp02_MPa UTS_MPa EL_pct UTS_minus_Rp02_MPa relative_engineering_stress_increase_pct") |
                      dict(HV0_2_mean=hardness[alloy][0], HV0_2_sample_SD=hardness[alloy][1],
                           peak_strain_pct=f"{peak[0]:.4f}", raw_csv_peak_MPa=f"{peak[1]:.4f}",
                           work_MJ_m3=f"{work:.2f}",
                           stress_increment_near_1_to_2_pct_MPa=step))
export(15, "mechanical_properties", mechanical, sources,
       "Approved hardness HV0.2; one tensile report per alloy; strength MPa, strain %, absorption MJ/m3. UTS is report-native; raw peaks are a separate column.",
       "C and D raw maxima differ from reported UTS by +0.2386 and +0.2587 MPa; instrument reconciliation pending.")

a_src = AUDIT + "a_strength_ductility_mechanism_20261124/A_FACT_LOCK.csv"
d_src = AUDIT + "d_composition_ductility_mechanism_20261124/D_COMPOSITION_FACT_LOCK.csv"
b_src = AUDIT + "b_hardness_early_failure_mechanism_20261207/B_FACT_LOCK.csv"
eds = []
for r in rows(a_src):
    if r["specimen"] in ("A1-M1", "A1-X", "Area387 Live Map1") and r["metric"] in composition.split() and r["unit"] in ("at.%", "wt.%"):
        eds.append(dict(alloy="A", region=r["specimen"], element=r["metric"], value=r["value"],
                        unit=r["unit"], basis=r["locator"], instrument_report=r["source"]))
for r in rows(d_src):
    if r["sample"] in ("D2-M1", "D2-X1", "D2-X2"):
        element = r["field"].removesuffix("_at_pct")
        if element in composition.split() and ("wt.%" in r["tier"] or "renormalization" in r["tier"]):
            eds.append(dict(alloy="D", region=r["sample"], element=element, value=r["value"],
                            unit="wt.%" if "wt.%" in r["tier"] else "at.%",
                            basis=r["tier"], instrument_report=r["source"]))
b = next(r for r in rows(b_src) if r["item"] == "Actual sampled area")
for element, value in zip(composition.split(), b["value"].split("/"), strict=True):
    eds.append(dict(alloy="B", region="representative measured area", element=element,
                    value=value, unit=b["unit"], basis="reported atomic percent", instrument_report=b["source"]))
export(16, "eds_compositions", eds, {p: repo_blob(p) for p in (a_src, b_src, d_src)},
       "Read-only fact-lock extracts; atomic and mass percent explicitly separated; no line-scan signals.",
       "C region-resolved quantification and correspondence not confirmed; unavailable report fields not imputed.")

bca = DRAFT / "chat_handoff_20261210/SI_S4_BCA_ADDENDUM.md"
desc = []
for line in bca.read_text(encoding="utf-8").split("## S4.4", 1)[0].splitlines():
    if not line.startswith("|"):
        continue
    parts = [p.strip() for p in line.strip("|").split("|")]
    if not re.search(r"\d", parts[1]) or "---" in line:
        continue
    for alloy, value in zip("DBA" if len(parts)==4 else "BC", parts[1:], strict=True):
        if value != "—":
            desc.append(dict(alloy=alloy, basis="measured area(s)" if len(parts)==4 else "nominal composition",
                             descriptor=parts[0], reported_value=value))
export(17, "composition_descriptors", desc,
       {bca.relative_to(DRAFT).as_posix(): bca.read_bytes(), **{p: repo_blob(p) for p in (a_src, b_src, d_src)}},
       "Approved SI descriptor summary; units in descriptors; VEC in e/atom; intervals preserved.",
       "C measured descriptors and B VEC not included in approved comparison table.")
export(18, "tensile_response_analysis", samples,
       {p: v for p, v in sources.items() if "/raw/" in p},
       "Nearest pre-peak original point: strain %, engineering stress MPa; increments and work in S15.",
       "Targets beyond measured pre-peak range omitted; B has none at or above 1% strain.")
write(DEST / "DBCA_DATA_TRACE.csv", TRACE)
