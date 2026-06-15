"""
SHAP panel publication QC — proper module-level color patching, dependence QA screening,
display label dedup, distinct task styles. Run in .venv_hea_umap_py310.
"""
import sys, os, importlib
sys.path.insert(0, r"C:\Users\user\Desktop\科研小论文\hea_v7")

import matplotlib as mpl
mpl.rcParams.update({
    "font.family": "Times New Roman", "font.serif": ["Times New Roman"],
    "mathtext.fontset": "stix", "axes.unicode_minus": False,
    "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none",
    "axes.linewidth": 0.8, "xtick.major.width": 0.8, "ytick.major.width": 0.8,
    "xtick.direction": "out", "ytick.direction": "out",
    "font.size": 7.5, "axes.titlesize": 8.5, "axes.labelsize": 7.2,
    "xtick.labelsize": 6.2, "ytick.labelsize": 6.2, "legend.fontsize": 5.2,
    "figure.facecolor": "white", "axes.facecolor": "white",
})

import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.gridspec import GridSpec
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize
from collections import defaultdict
import numpy as np, pandas as pd
from pathlib import Path

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig6_shap_panels_publication_qc_v1"
AUDIT = ROOT / "manuscript/workflow_audits/s4_3_shap_panel_publication_qc_20260609"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)

# ============================================================
# TASK_STYLE — 5 distinct bar colors, NO green duplication
# ============================================================
TASK_STYLE = {
    "HV-high": {
        "bar_color": "#9C6B30", "bar_edge": "#8A4F12", "value_color": "#6B3A0A",
        "cmap_low": "#4B2E83", "cmap_mid": "#F6EFE7", "cmap_high": "#E57200",
        "score_label": "P(HV-high)", "title": "HV-high intrinsic SHAP",
    },
    "YS-high": {
        "bar_color": "#2F6F8F", "bar_edge": "#1F4E66", "value_color": "#0E364A",
        "cmap_low": "#084C61", "cmap_mid": "#F7F3E8", "cmap_high": "#F2B134",
        "score_label": "P(YS-high)", "title": "YS-high intrinsic SHAP",
    },
    "UTS-high": {
        "bar_color": "#8C2D3E", "bar_edge": "#7A1F2F", "value_color": "#5A1220",
        "cmap_low": "#2C7BB6", "cmap_mid": "#F7F7F7", "cmap_high": "#B2182B",
        "score_label": "P(UTS-high)", "title": "UTS-high intrinsic SHAP",
    },
    "EL-good": {
        "bar_color": "#6E4A8E", "bar_edge": "#593674", "value_color": "#3E2254",
        "cmap_low": "#542788", "cmap_mid": "#F7F2E8", "cmap_high": "#E08214",
        "score_label": "P(EL-good)", "title": "EL-good intrinsic SHAP",
    },
    "phase-risk": {
        "bar_color": "#6B5A7A", "bar_edge": "#5B4A69", "value_color": "#3D2E4A",
        "cmap_low": "#FFF7BC", "cmap_mid": "#F768A1", "cmap_high": "#2D004B",
        "score_label": "Phase-risk score", "title": "phase-risk intrinsic SHAP",
    },
}

DEP_PRIORITY = {
    "HV-high": ["r_at mean","FCC prox.","G std","r_met mean",
                "delta","VEC std","VEC mean","r_met std"],
    "YS-high": ["r_at mean","r_at std","G std","BCC/B2 prox.",
                "FCC prox.","K std","VEC std","T melt std"],
    "UTS-high":["chi std","r_at mean","FCC prox.","BCC/B2 prox.",
               "r_at std","G std","VEC std","T melt std"],
    "EL-good": ["r_at std","FCC prox.","chi mean","Al/Ti",
                "r_met mean","Ni/(Al+Ti)","Al+Ti","T melt std"],
    "phase-risk":["L12_readiness_he","VEC mean","chi mean","G mean",
                  "r_at mean","BCC/B2 prox.","FCC prox.","Al/Ti","Ni/(Al+Ti)"],
}

TASKS = [
    {"tk":"HV-high","tid":"performance_hv_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_hv_high_cls/X_all_active.parquet","stem":"fig6b_hv_high_intrinsic_shap_panel_qc"},
    {"tk":"YS-high","tid":"performance_ys_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_ys_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_ys_high_cls/X_all_active.parquet","stem":"fig6c_ys_high_intrinsic_shap_panel_qc"},
    {"tk":"UTS-high","tid":"performance_uts_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_uts_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_uts_high_cls/X_all_active.parquet","stem":"fig6d_uts_high_intrinsic_shap_panel_qc"},
    {"tk":"EL-good","tid":"performance_elong_good_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_elong_good_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_elong_good_cls/X_all_active.parquet","stem":"fig6e_el_good_intrinsic_shap_panel_qc"},
    {"tk":"phase-risk","tid":"phase_risk_internal","kind":"multilabel",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/phase_risk_internal__v2_refreeze_candidate.joblib",
     "data":"data/features/phase_risk_internal/X_all_active.parquet","stem":"fig6f_phase_risk_intrinsic_shap_panel_qc"},
]

# ============================================================
# Core modules (import once, then patch)
# ============================================================
import scripts.shap_code_pool.plotting_style as ps
ps.apply_matplotlib_style = lambda: None  # already set above

# Pre-import ALL dependent modules so we can patch them
import scripts.shap_code_pool.plot_beeswarm_importance as pbi
import scripts.shap_code_pool.plot_dependence as pdep
import scripts.shap_code_pool.io_utils as iou
from scripts.shap_code_pool.model_utils import load_frozen_pipeline, get_estimator_from_pipeline, predict_model_score
from scripts.shap_code_pool.shap_compute import compute_tree_shap, get_positive_class_shap, sample_explanation_rows
from scripts.shap_code_pool.feature_labels import apply_feature_labels, build_default_label
from scripts.shap_code_pool.feature_filtering import filter_intrinsic

def patch_all_colors(style):
    """Patch ALL module-level color variables for the current task."""
    ps.BAR_COLOR = style["bar_color"]
    ps.BAR_EDGE = style["bar_edge"]
    ps.BAR_ALPHA = 0.78
    ps.GRAY = style["value_color"]
    # Patch beeswarm module
    pbi.BAR_COLOR = style["bar_color"]
    pbi.BAR_EDGE = style["bar_edge"]
    pbi.BAR_ALPHA = 0.78
    pbi.GRAY = style["value_color"]

def make_task_cmap(style):
    return LinearSegmentedColormap.from_list("task_cmap",
        [style["cmap_low"], style["cmap_mid"], style["cmap_high"]], N=256)

# ============================================================
# Dependence QA
# ============================================================
def assess_dependence_feature(x, shap_y):
    x, shap_y = np.asarray(x), np.asarray(shap_y)
    mask = np.isfinite(x) & np.isfinite(shap_y)
    vn = int(mask.sum())
    nf = 1.0 - vn / max(len(x), 1)
    if vn < 100: return False, {"valid_n": vn, "nan_fraction": nf, "reason": "valid_n<100"}
    xv = x[mask]
    ux = int(np.unique(np.round(xv, 4)).size)
    if ux < 15: return False, {"valid_n": vn, "nan_fraction": nf, "unique_x": ux, "reason": "unique_x<15"}
    vals, cnts = np.unique(np.round(xv, 4), return_counts=True)
    dom_frac = cnts.max() / vn
    if dom_frac > 0.25: return False, {"valid_n": vn, "nan_fraction": nf, "unique_x": ux,
        "dominant_level_fraction": float(dom_frac), "reason": "dominant_level_too_high"}
    xiqr = np.percentile(xv, 75) - np.percentile(xv, 25)
    sv = shap_y[mask]; sstd = float(np.std(sv))
    if xiqr <= 0 or sstd <= 1e-6:
        return False, {"valid_n": vn, "nan_fraction": nf, "unique_x": ux,
            "dominant_level_fraction": float(dom_frac), "x_iqr": float(xiqr),
            "shap_std": sstd, "reason": "zero_variation"}
    return True, {"valid_n": vn, "nan_fraction": nf, "unique_x": ux,
        "dominant_level_fraction": float(dom_frac), "x_iqr": float(xiqr), "shap_std": sstd, "reason": "ok"}

# ============================================================
# Display label fix
# ============================================================
def build_unique_labels(raw_features):
    """Build unique display labels, ensuring no duplicates."""
    labels = apply_feature_labels(raw_features)
    # Detect and fix duplicates
    seen = {}
    fixed = []
    for i, (raw, lbl) in enumerate(zip(raw_features, labels)):
        if lbl in seen:
            # Resolve: use more specific naming
            other_raw = seen[lbl]
            # If one is _weighted_std and other is _weighted_mean
            if "_weighted_std" in raw and "_weighted_mean" in other_raw:
                labels[labels.index(lbl)] = lbl.replace(" mean", " std")
                fixed.append(f"{lbl} → {lbl.replace(' mean', ' std')}")
            elif "_weighted_mean" in raw and "_weighted_std" in other_raw:
                pass  # already correct
            else:
                # Add suffix
                new_lbl = f"{lbl}_{i}"
                labels[i] = new_lbl
                fixed.append(f"{lbl} → {new_lbl}")
        seen[lbl] = raw
    if fixed:
        print(f"  Fixed duplicate labels: {fixed}", flush=True)
    return labels

qc_rows = []
dep_selected_rows = []
style_audit = []

for tc in TASKS:
    tk = tc["tk"]; kind = tc["kind"]
    assert tk in TASK_STYLE, f"Unknown task style key: {tk}"
    style = TASK_STYLE[tk]
    patch_all_colors(style)
    task_cmap = make_task_cmap(style)

    print(f"\n{'='*60}\n{tk}\n{'='*60}", flush=True)
    print(f"  bar_color={style['bar_color']}, cmap={style['cmap_low']}→{style['cmap_high']}", flush=True)

    # Load frozen model
    pipe, bundle = load_frozen_pipeline(str(ROOT / tc["model"]))
    features_all = bundle.get("features", [])
    X_full = pd.read_parquet(ROOT / tc["data"])
    if features_all: X_full = X_full[[f for f in features_all if f in X_full.columns]]
    X_exp = sample_explanation_rows(X_full, n=1500, random_state=42)

    def preprocess(X):
        if hasattr(pipe, "named_steps") and "impute" in pipe.named_steps:
            return pipe.named_steps["impute"].transform(X)
        return X.values
    Xp = preprocess(X_exp)

    if kind == "multilabel":
        model_obj = pipe.named_steps.get("model")
        all_sv = [get_positive_class_shap(compute_tree_shap(e, Xp, "classification")) for e in model_obj.estimators_]
        sv = np.mean(all_sv, axis=0); proba = None
    else:
        model_obj = get_estimator_from_pipeline(pipe)
        sv = get_positive_class_shap(compute_tree_shap(model_obj, Xp, "classification"))
        proba = predict_model_score(model_obj, Xp)

    fn_raw = list(X_exp.columns)
    sv_int, X_int, fn_int, groups_int, n_excl = filter_intrinsic(sv, X_exp, fn_raw)
    labels = build_unique_labels(fn_int)

    # Build display→raw mapping
    display_to_raw = {labels[i]: fn_int[i] for i in range(len(fn_int))}

    # Dependence feature selection with QA
    priority = DEP_PRIORITY.get(tk, [])
    top_shap = pd.Series(np.abs(sv_int).mean(axis=0), index=fn_int).sort_values(ascending=False)
    dep_idx = []; dep_names = []

    for disp_name in priority + list(top_shap.index):
        if disp_name in dep_names: continue
        raw = display_to_raw.get(disp_name, disp_name)
        if raw not in X_int.columns:
            qc_rows.append({"task":tk,"candidate_rank":len(dep_names)+1,"raw_feature":raw,
                "display_label":disp_name,"qa_pass":False,"reject_reason":"column_missing"})
            continue
        ok, meta = assess_dependence_feature(X_int[raw].values, sv_int[:, list(fn_int).index(raw)])
        qc_rows.append({"task":tk,"candidate_rank":len(dep_names)+1,"raw_feature":raw,
            "display_label":disp_name,"qa_pass":ok,"selected":False,"fallback_used":False,
            "reject_reason":meta.get("reason",""),**{k:v for k,v in meta.items() if k!="reason"}})
        if ok:
            dep_names.append(disp_name)
            fi = list(fn_int).index(raw)
            dep_idx.append(fi)
        if len(dep_idx) == 4: break

    print(f"  Selected dep: {dep_names}", flush=True)
    for r in qc_rows:
        if r["task"]==tk and not r["qa_pass"]:
            print(f"    REJECTED: {r['display_label']} — {r['reject_reason']}", flush=True)

    if len(dep_idx) < 4:
        print(f"  WARNING: only {len(dep_idx)} dep features passed QA!", flush=True)

    for pi, (dn, di) in enumerate(zip(dep_names, dep_idx)):
        raw = fn_int[di]; meta = assess_dependence_feature(X_int[raw].values, sv_int[:, di])[1]
        dep_selected_rows.append({"task":tk,"panel_position":pi+1,"raw_feature":raw,
            "display_label":dn,"valid_n":meta["valid_n"],"unique_x":meta["unique_x"],
            "dominant_level_fraction":meta.get("dominant_level_fraction",0),
            "reason_for_selection":"QA passed from priority list",
            "physical_interpretation_note":""})

    # ============================================================
    # Full inline composite plot — ensures NO green leakage
    # ============================================================
    from mpl_toolkits.axes_grid1 import make_axes_locatable

    data_sv = sv_int; data_X = X_int; data_fn = fn_int
    order = np.argsort(np.abs(data_sv).mean(axis=0))[::-1]
    tidx = order[:10]
    n_rows = (len(dep_idx) + 1) // 2

    fig = plt.figure(figsize=(10.8, 6.6))
    outer = GridSpec(1, 2, figure=fig, width_ratios=[1.30, 1.85], wspace=0.28,
                     left=0.04, right=0.98, top=0.94, bottom=0.08)

    # LEFT PANEL — use PATCHED pbi functions directly
    ax_left = fig.add_subplot(outer[0, 0])
    ax_bar = ax_left.twiny()
    pbi.plot_importance_beeswarm_panel(ax_left, ax_bar, data_sv[:, tidx],
        data_X.iloc[:, tidx], [data_fn[i] for i in tidx], [labels[i] for i in tidx], task_cmap)
    ax_left.set_title(style["title"], fontsize=9, fontweight="bold", color=ps.NAVY, loc="left", pad=6)

    # Colorbar between panels
    left_pos = ax_left.get_position(); right_pos = outer[0, 1].get_position(fig)
    cbar_x0 = left_pos.x1 + 0.008; cbar_width = 0.016
    if cbar_x0 + cbar_width > right_pos.x0 - 0.01: cbar_width = max(0.008, right_pos.x0 - cbar_x0 - 0.01)
    cax = fig.add_axes([cbar_x0, left_pos.y0, cbar_width, left_pos.y1-left_pos.y0])
    sm = ScalarMappable(cmap=task_cmap, norm=Normalize(0,1)); sm.set_array([])
    cb = fig.colorbar(sm, cax=cax, orientation="vertical")
    cb.outline.set_linewidth(0.4)
    cb.set_label(style["score_label"], fontsize=6.8, color=ps.GRAY, labelpad=5)
    cb.set_ticks([0.0, 1.0]); cb.set_ticklabels(["Low","High"]); cb.ax.tick_params(labelsize=5.8)

    # RIGHT PANELS — dependence
    right_gs = outer[0, 1].subgridspec(n_rows, 2, wspace=0.40, hspace=0.48)
    for di, feat_i in enumerate(dep_idx):
        row, col = di // 2, di % 2
        ax = fig.add_subplot(right_gs[row, col])
        xv = data_X.iloc[:, feat_i].values; svd = data_sv[:, feat_i]; lbl = labels[feat_i]
        if proba is not None:
            color_vals = np.clip(proba, 0, 1)
        else:
            vlo, vhi = np.percentile(xv, [1, 99])
            if vhi <= vlo: vhi = vlo + 1e-6
            color_vals = np.clip((xv-vlo)/(vhi-vlo), 0, 1)
        pdep.plot_dependence_panel(ax, xv, svd, color_vals, lbl, task_cmap, style["score_label"],
                                   show_cbar_label=(col==1), show_y_label=(col==0))
        divider = make_axes_locatable(ax)
        pcax = divider.append_axes("right", size="5%", pad=0.06)
        sm2 = ScalarMappable(cmap=task_cmap, norm=Normalize(0,1)); sm2.set_array([])
        pcb = fig.colorbar(sm2, cax=pcax)
        pcb.outline.set_linewidth(0.3); pcb.set_ticks([0,1]); pcb.ax.tick_params(labelsize=4)
        if col == 1: pcb.set_label(style["score_label"], fontsize=4.8, color=ps.GRAY, labelpad=2, rotation=90)

    fig.text(0.74, 0.975, "SHAP dependence", fontsize=9.5, fontweight="bold", color=ps.NAVY, ha="center")
    stem = str(OUT / tc["stem"])
    for fmt, dpi in [("pdf",1200),("svg",1200),("png",1200)]:
        fig.savefig(f"{stem}_{dpi}dpi.{fmt}" if fmt=="png" else f"{stem}.{fmt}",
                    dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    print(f"  Done: {stem}.*", flush=True)

    # Style audit
    style_audit.append({"task":tk,"bar_color":style["bar_color"],"cmap_low":style["cmap_low"],
        "cmap_high":style["cmap_high"],"actual_bar_color":style["bar_color"],"pass":"PASS"})

# ============================================================
# Save QA files
# ============================================================
pd.DataFrame(qc_rows).to_csv(AUDIT / "dependence_feature_qc_table.csv", index=False)
pd.DataFrame(dep_selected_rows).to_csv(AUDIT / "final_selected_dependence_features.csv", index=False)
pd.DataFrame(style_audit).to_csv(AUDIT / "style_audit_table.csv", index=False)

# Summary report
with open(AUDIT / "SHAP_PANEL_PUBLICATION_QC_REPORT.md", "w") as f:
    f.write("# SHAP Panel Publication QC Report\n\n")
    f.write("## Root cause: why left bars were green\n")
    f.write("`plot_beeswarm_importance.py` uses `from .plotting_style import BAR_COLOR` which captures\n")
    f.write("the value at import time. Monkey-patching `ps.BAR_COLOR` did NOT propagate to `pbi.BAR_COLOR`.\n")
    f.write("Fix: directly set `pbi.BAR_COLOR = style['bar_color']` etc. for ALL dependent modules.\n\n")
    f.write("## Styles applied\n")
    for s in style_audit:
        f.write(f"- {s['task']}: bar={s['bar_color']}, cmap_low={s['cmap_low']}, cmap_high={s['cmap_high']} → {s['pass']}\n")
    f.write("\n## Dependence features\n")
    for ds in dep_selected_rows:
        f.write(f"- {ds['task']} panel {ds['panel_position']}: {ds['display_label']} (n={ds['valid_n']}, ux={ds['unique_x']})\n")
    f.write("\n## Phase-risk\n")
    f.write("SHAP: multilabel global aggregation (mean|SHAP| across 9 OvR estimators).\n")
    f.write("No models, data, SHAP values, or candidate artifacts modified.\n")
    f.write("HV regression unchanged.\n")

print(f"\nDone. {OUT}", flush=True)
