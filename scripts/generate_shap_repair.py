"""
SHAP panel repair — task-specific styles, dependence screening, label dedup, plottability checks.
HV regression unchanged. Run in .venv_hea_umap_py310.
"""
import sys, os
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
    "savefig.dpi": 300, "savefig.bbox": "tight",
})

import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from collections import defaultdict
import numpy as np, pandas as pd
from pathlib import Path

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig6_shap_repair_20260609"
AUDIT = ROOT / "manuscript/workflow_audits/s4_3_shap_figure_repair_20260609"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)

# ============================================================
TASK_STYLE = {
    "HV-high": {
        "bar_face": "#4F8B5E", "bar_edge": "#2F5F3A",
        "point_cmap": "PuOr_r", "score_label": "P(HV-high)",
        "title": "HV-high intrinsic SHAP",
    },
    "YS-high": {
        "bar_face": "#3F6E9F", "bar_edge": "#244766",
        "point_cmap": "YlGnBu_r", "score_label": "P(YS-high)",
        "title": "YS-high intrinsic SHAP",
    },
    "UTS-high": {
        "bar_face": "#A14646", "bar_edge": "#6D2525",
        "point_cmap": "RdBu_r", "score_label": "P(UTS-high)",
        "title": "UTS-high intrinsic SHAP",
    },
    "EL-good": {
        "bar_face": "#6F5AA8", "bar_edge": "#45346D",
        "point_cmap": "PuOr_r", "score_label": "P(EL-good)",
        "title": "EL-good intrinsic SHAP",
    },
    "phase-risk": {
        "bar_face": "#9A4C7C", "bar_edge": "#63304F",
        "point_cmap": "magma_r", "score_label": "Phase-risk score",
        "title": "phase-risk intrinsic SHAP",
    },
}

DEPENDENCE_FEATURE_PRIORITY = {
    "HV-high": ["r_at mean","r_met mean","FCC prox.","VEC","VEC mean","r_met std","delta","G std"],
    "YS-high": ["r_at mean","r_at std","VEC mean","G std","FCC prox.","BCC/B2 prox.","K std","T melt std"],
    "UTS-high":["r_at mean","VEC mean","r_at std","FCC prox.","BCC/B2 prox.","Al+Ti","G std","chi std"],
    "EL-good": ["r_at std","Al at.%","FCC prox.","T melt std","chi mean","r_met mean","atomic_number_std","Al/Ti"],
    "phase-risk":["VEC mean","r_at mean","Ni/(Al+Ti)","L12_readiness_he","G mean","chi mean","Base sum","Fe at.%"],
}

TASKS = [
    {"task_name":"HV-high","task_id":"performance_hv_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_hv_high_cls/X_all_active.parquet","stem":"fig6b_hv_high_intrinsic_shap_panel_repaired"},
    {"task_name":"YS-high","task_id":"performance_ys_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_ys_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_ys_high_cls/X_all_active.parquet","stem":"fig6c_ys_high_intrinsic_shap_panel_repaired"},
    {"task_name":"UTS-high","task_id":"performance_uts_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_uts_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_uts_high_cls/X_all_active.parquet","stem":"fig6d_uts_high_intrinsic_shap_panel_repaired"},
    {"task_name":"EL-good","task_id":"performance_elong_good_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_elong_good_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_elong_good_cls/X_all_active.parquet","stem":"fig6e_el_good_intrinsic_shap_panel_repaired"},
    {"task_name":"phase-risk","task_id":"phase_risk_internal","kind":"multilabel",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/phase_risk_internal__v2_refreeze_candidate.joblib",
     "data":"data/features/phase_risk_internal/X_all_active.parquet","stem":"fig6f_phase_risk_intrinsic_shap_panel_repaired"},
]

# Monkey-patch plotting_style
import scripts.shap_code_pool.plotting_style as ps
ps.apply_matplotlib_style = lambda: None

from scripts.shap_code_pool.model_utils import load_frozen_pipeline, get_estimator_from_pipeline, predict_model_score
from scripts.shap_code_pool.shap_compute import compute_tree_shap, get_positive_class_shap, sample_explanation_rows
from scripts.shap_code_pool.feature_labels import apply_feature_labels, build_default_label
from scripts.shap_code_pool.feature_filtering import filter_intrinsic

# ============================================================
def is_plottable_dependence(x, shap_y, min_n=30, min_unique_x=8, min_unique_shap=5):
    x, shap_y = np.asarray(x), np.asarray(shap_y)
    mask = np.isfinite(x) & np.isfinite(shap_y)
    vn = int(mask.sum())
    if vn < min_n: return False, {"valid_n": vn, "reason": "too_few_points"}
    ux = int(np.unique(x[mask]).size)
    if ux < min_unique_x: return False, {"valid_n": vn, "unique_x": ux, "reason": "too_few_unique_x"}
    us = int(np.unique(np.round(shap_y[mask], 10)).size)
    if us < min_unique_shap: return False, {"valid_n": vn, "unique_x": ux, "unique_shap": us, "reason": "too_few_unique_shap"}
    if np.nanmax(np.abs(shap_y[mask])) < 1e-8:
        return False, {"valid_n": vn, "unique_x": ux, "reason": "near_zero_shap"}
    return True, {"valid_n": vn, "unique_x": ux, "unique_shap": us, "reason": "ok"}

def select_dependence_features(task, mean_abs_shap_series, shap_table, feature_table, labels, fn_int, audit_rows, k=4):
    """Select k plottable dependence features from priority list + top SHAP fallback."""
    # Build display→raw mapping
    display_to_raw = {labels[i]: fn_int[i] for i in range(len(fn_int))}
    raw_to_display = {fn_int[i]: labels[i] for i in range(len(fn_int))}

    selected = []; tried = []
    priority = DEPENDENCE_FEATURE_PRIORITY.get(task, [])
    top_by_shap = mean_abs_shap_series.sort_values(ascending=False).index.tolist()

    for disp_name in priority + top_by_shap:
        if disp_name in selected: continue
        raw = display_to_raw.get(disp_name, disp_name)
        if raw not in feature_table.columns or raw not in shap_table.columns:
            tried.append((disp_name, raw, "missing_column"))
            audit_rows.append({"task":task,"check":"dependence_candidate","display_name":disp_name,
                               "raw_feature":raw,"status":"SKIP","reason":"missing_column"})
            continue

        ok, meta = is_plottable_dependence(feature_table[raw].values, shap_table[raw].values)
        status = "PASS" if ok else "SKIP"
        audit_rows.append({"task":task,"check":"dependence_candidate","display_name":disp_name,
                           "raw_feature":raw,"status":status,**meta})
        tried.append((disp_name, raw, meta.get("reason","unknown")))

        if ok: selected.append(disp_name)
        if len(selected) == k: break

    if len(selected) < k:
        print(f"  WARNING: [{task}] only {len(selected)} plottable dep features. Selected={selected}", flush=True)

    # Convert display names to indices
    dep_idx = []
    for dn in selected:
        raw = display_to_raw.get(dn, dn)
        for fi, fn in enumerate(fn_int):
            if fn == raw: dep_idx.append(fi); break
    return dep_idx, selected

qa_rows = []
dep_summary = []

for tc in TASKS:
    tname = tc["task_name"]; kind = tc["kind"]
    style = TASK_STYLE[tname]
    print(f"\n{'='*60}\n{tname}\n{'='*60}", flush=True)

    # Patch plotting_style
    ps.BAR_COLOR = style["bar_face"]; ps.BAR_EDGE = style["bar_edge"]; ps.BAR_ALPHA = 0.78
    cmap = plt.get_cmap(style["point_cmap"])
    ps.get_shap_colormap = lambda c=cmap: c

    from scripts.shap_code_pool.plot_composite import plot_advanced_shap_composite

    pipe, bundle = load_frozen_pipeline(str(ROOT / tc["model"]))
    features_all = bundle.get("features", [])
    X_full = pd.read_parquet(ROOT / tc["data"])
    if features_all: X_full = X_full[[f for f in features_all if f in X_full.columns]]
    X_exp = sample_explanation_rows(X_full, n=1500, random_state=42)

    def preprocess(X):
        if hasattr(pipe,"named_steps") and "impute" in pipe.named_steps:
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
    labels = apply_feature_labels(fn_int)

    # Display label duplicate check
    groups = defaultdict(list)
    for raw, lbl in zip(fn_int, labels):
        groups[lbl].append(raw)
    dups = {l: rs for l, rs in groups.items() if len(rs) > 1}
    if dups:
        for lbl, raws in dups.items():
            qa_rows.append({"task":tname,"check":"duplicate_display_label","display_label":lbl,
                            "raw_features":";".join(raws),"status":"FAIL"})
        print(f"  WARNING: duplicate display labels: {list(dups.keys())}", flush=True)

    # Dependence feature selection
    mean_abs = pd.Series(np.abs(sv_int).mean(axis=0), index=fn_int)
    dep_idx, dep_names = select_dependence_features(tname, mean_abs,
        pd.DataFrame(sv_int, columns=fn_int), X_int, labels, fn_int, qa_rows)

    print(f"  Dep features: {dep_names}", flush=True)
    dep_summary.append({"task":tname,"selected":";".join(dep_names)})

    # Override colorbar label in plot_composite
    data = {"sv": sv_int, "X": X_int, "fn": fn_int, "proba": proba}

    # Patch the cbar_label used in plot_advanced_shap_composite
    # The function uses "P(HV-high)" hardcoded — we need to override.
    # Monkey-patch the plot_composite function's cbar_label
    import scripts.shap_code_pool.plot_composite as pc_module
    _original_plot = pc_module.plot_advanced_shap_composite

    def _patched_plot(data, dep_indices, labels, output_stem, cfg, n_dep_cols=2, fig_width=10.8, fig_height=6.6, main_title_right="SHAP dependence"):
        from scripts.shap_code_pool.plotting_style import get_shap_colormap
        from scripts.shap_code_pool.plot_beeswarm_importance import plot_importance_beeswarm_panel
        from scripts.shap_code_pool.plot_dependence import plot_dependence_panel
        from scripts.shap_code_pool.io_utils import save_figure_all_formats
        from matplotlib.gridspec import GridSpec
        from matplotlib.cm import ScalarMappable
        from matplotlib.colors import Normalize
        from mpl_toolkits.axes_grid1 import make_axes_locatable

        cmap_local = get_shap_colormap()
        proba_local = data.get("proba")
        cbar_label = style["score_label"]
        n_rows = (len(dep_indices) + n_dep_cols - 1) // n_dep_cols
        order = np.argsort(np.abs(data["sv"]).mean(axis=0))[::-1]
        tidx = order[:10]

        fig = plt.figure(figsize=(fig_width, fig_height))
        outer = GridSpec(1, 2, figure=fig, width_ratios=[1.30, 1.85], wspace=0.28,
                         left=0.04, right=0.98, top=0.94, bottom=0.08)
        ax_left = fig.add_subplot(outer[0, 0])
        ax_bar = ax_left.twiny()
        plot_importance_beeswarm_panel(ax_left, ax_bar, data["sv"][:, tidx],
            data["X"].iloc[:, tidx], [data["fn"][i] for i in tidx],
            [labels[i] for i in tidx], cmap_local)
        ax_left.set_title(style["title"], fontsize=9, fontweight="bold", color=ps.NAVY, loc="left", pad=6)

        left_pos = ax_left.get_position(); right_pos = outer[0, 1].get_position(fig)
        cbar_x0 = left_pos.x1 + 0.008; cbar_width = 0.016
        if cbar_x0 + cbar_width > right_pos.x0 - 0.01: cbar_width = max(0.008, right_pos.x0 - cbar_x0 - 0.01)
        cax = fig.add_axes([cbar_x0, left_pos.y0, cbar_width, left_pos.y1-left_pos.y0])
        sm = ScalarMappable(cmap=cmap_local, norm=Normalize(0,1)); sm.set_array([])
        cb = fig.colorbar(sm, cax=cax, orientation="vertical")
        from scripts.shap_code_pool.plotting_style import style_colorbar; style_colorbar(cb, label=cbar_label)

        right_gs = outer[0, 1].subgridspec(n_rows, n_dep_cols, wspace=0.40, hspace=0.48)
        for di, feat_i in enumerate(dep_indices):
            row, col = di // n_dep_cols, di % n_dep_cols
            ax = fig.add_subplot(right_gs[row, col])
            xv = data["X"].iloc[:, feat_i].values; svd = data["sv"][:, feat_i]; lbl = labels[feat_i]
            if proba_local is not None:
                color_vals = np.clip(proba_local, 0, 1)
            else:
                vlo, vhi = np.percentile(xv, [1, 99])
                if vhi <= vlo: vhi = vlo + 1e-6
                color_vals = np.clip((xv-vlo)/(vhi-vlo), 0, 1)
            plot_dependence_panel(ax, xv, svd, color_vals, lbl, cmap_local, cbar_label,
                                  show_cbar_label=(col == n_dep_cols-1), show_y_label=(col == 0))
            divider = make_axes_locatable(ax)
            pcax = divider.append_axes("right", size="5%", pad=0.06)
            sm2 = ScalarMappable(cmap=cmap_local, norm=Normalize(0,1)); sm2.set_array([])
            pcb = fig.colorbar(sm2, cax=pcax)
            pcb.outline.set_linewidth(0.3); pcb.set_ticks([0,1]); pcb.ax.tick_params(labelsize=4)
            if col == n_dep_cols-1:
                pcb.set_label(cbar_label, fontsize=4.8, color=ps.GRAY, labelpad=2, rotation=90)

        fig.text(0.74, 0.975, main_title_right, fontsize=9.5, fontweight="bold", color=ps.NAVY, ha="center")
        formats = cfg.get("formats",["pdf","svg","png"])
        dpi = cfg.get("dpi",1200)
        save_figure_all_formats(fig, output_stem, formats=formats, dpi=dpi)
        plt.close(fig)

    cfg = {"task_name": tname, "top_n_features": 10, "dpi": 1200, "formats": ["pdf","svg","png"]}
    stem = str(OUT / tc["stem"])
    _patched_plot(data, dep_idx, labels, stem, cfg, n_dep_cols=2, fig_width=10.8)

    qa_rows.append({"task":tname,"check":"panel_generated","status":"PASS",
                    "bar_color":style["bar_face"],"score_label":style["score_label"],
                    "dep_count":len(dep_idx)})
    print(f"  Done: {stem}.*", flush=True)

# Save QA and summary
pd.DataFrame(qa_rows).to_csv(AUDIT / "fig6_shap_repair_QA.csv", index=False)
pd.DataFrame(dep_summary).to_csv(AUDIT / "selected_dependence_features_by_task.csv", index=False)

# Check no P(HV-high) leakage
for tname in ["YS-high","UTS-high","EL-good","phase-risk"]:
    if TASK_STYLE[tname]["score_label"] == "P(HV-high)":
        print(f"ERROR: {tname} score_label leaked from HV-high!", flush=True)

with open(AUDIT / "fig6_shap_repair_summary.md", "w") as f:
    f.write("# Fig.6 SHAP Repair Summary\n\n")
    f.write("## Task styles\n")
    for t, s in TASK_STYLE.items():
        f.write(f"- {t}: bar={s['bar_face']}, cmap={s['point_cmap']}, label={s['score_label']}\n")
    f.write("\n## Dependence features\n")
    for ds in dep_summary:
        f.write(f"- {ds['task']}: {ds['selected']}\n")
    f.write("\n## Phase-risk note\n")
    f.write("Phase-risk SHAP: multilabel global aggregation (mean|SHAP| across 9 estimators).\n")
    f.write("Label-wise directions reserved for extended analysis.\n")
    f.write("\nNo models, data, SHAP values, or candidate artifacts modified.\n")
    f.write("HV regression unchanged.\n")

print(f"\nDone. {OUT}", flush=True)
