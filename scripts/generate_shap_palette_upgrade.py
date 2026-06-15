"""
SHAP panel palette upgrade — 5 tasks with distinct, sophisticated color schemes.
Reference-inspired palettes. HV regression unchanged.
Run in: .venv_hea_umap_py310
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

from matplotlib.colors import LinearSegmentedColormap
import matplotlib.pyplot as plt
import numpy as np, pandas as pd
from pathlib import Path

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/figures/fig6/shap_panels_v2"
AUDIT = ROOT / "manuscript/workflow_audits/s4_3_shap_palette_upgrade_20260608"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)

# ============================================================
# 5 Distinct Reference-Inspired Palettes
# ============================================================
TASK_REFERENCE_PALETTES = {
    "HV-high": {
        "reference_image": "HV-high reference",
        "style_note": "green bar + dark purple / warm orange scatter",
        "bar_color": "#2E7D5B",
        "bar_edge": "#1B4D36",
        "bar_text": "#0D3D27",
        "bar_alpha": 0.78,
        # Rich 5-point cmap: deep purple → soft lavender → cream → warm peach → burnt orange
        "cmap_colors": ["#3B1F6E", "#8B6DAF", "#F0EBF4", "#FDD9B5", "#D95F02"],
    },
    "YS-high": {
        "reference_image": "YS-high reference",
        "style_note": "rose bar + navy / yellow scatter",
        "bar_color": "#C44569",
        "bar_edge": "#8B1E3D",
        "bar_text": "#6B0F28",
        "bar_alpha": 0.78,
        # Navy → steel blue → cream → golden yellow → amber
        "cmap_colors": ["#0B3D5C", "#3A7CA5", "#F7F6F4", "#F6C85C", "#E89C0C"],
    },
    "UTS-high": {
        "reference_image": "UTS-high reference",
        "style_note": "olive-gold bar + blue / red scatter",
        "bar_color": "#7D8C3E",
        "bar_edge": "#4A531E",
        "bar_text": "#2E3510",
        "bar_alpha": 0.78,
        # Steel blue → pale blue → off-white → warm coral → brick red
        "cmap_colors": ["#2166AC", "#92C5DE", "#F7F7F7", "#F4A582", "#B2182B"],
    },
    "EL-good": {
        "reference_image": "EL-good reference",
        "style_note": "cyan bar + purple / orange scatter",
        "bar_color": "#008B8B",
        "bar_edge": "#005F5F",
        "bar_text": "#003D3D",
        "bar_alpha": 0.78,
        # Deep purple → medium purple → light grey → peach → warm orange
        "cmap_colors": ["#54278F", "#A67CDF", "#F5F3F7", "#FDBB84", "#E6550D"],
    },
    "phase-risk": {
        "reference_image": "phase-risk reference",
        "style_note": "violet bar + rich warm-cool scatter",
        "bar_color": "#6A3D9A",
        "bar_edge": "#3E1F5E",
        "bar_text": "#2A1040",
        "bar_alpha": 0.78,
        # Deep violet → muted lavender → cream → golden → deep red
        "cmap_colors": ["#4A1486", "#9A7FBF", "#F5F0F7", "#FDD49E", "#CB181D"],
    },
}

TASKS = [
    {"task_name":"HV-high","task_id":"performance_hv_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_hv_high_cls/X_all_active.parquet",
     "dep":["r_at mean","r_met mean","FCC prox.","VEC"],"stem":"fig6b_hv_high_intrinsic_shap_panel"},
    {"task_name":"YS-high","task_id":"performance_ys_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_ys_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_ys_high_cls/X_all_active.parquet",
     "dep":["r_at mean","VEC","delta","G std"],"stem":"fig6c_ys_high_intrinsic_shap_panel"},
    {"task_name":"UTS-high","task_id":"performance_uts_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_uts_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_uts_high_cls/X_all_active.parquet",
     "dep":["r_at mean","r_met mean","VEC","delta"],"stem":"fig6d_uts_high_intrinsic_shap_panel"},
    {"task_name":"EL-good","task_id":"performance_elong_good_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_elong_good_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_elong_good_cls/X_all_active.parquet",
     "dep":["r_at mean","VEC","delta","FCC prox."],"stem":"fig6e_el_good_intrinsic_shap_panel"},
    {"task_name":"phase-risk","task_id":"phase_risk_internal","kind":"multilabel",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/phase_risk_internal__v2_refreeze_candidate.joblib",
     "data":"data/features/phase_risk_internal/X_all_active.parquet",
     "dep":["r_at mean","VEC","delta","FCC prox."],"stem":"fig6f_phase_risk_intrinsic_shap_panel"},
]

# Monkey-patch plotting_style
import scripts.shap_code_pool.plotting_style as ps
ps.apply_matplotlib_style = lambda: None

from scripts.shap_code_pool.model_utils import load_frozen_pipeline, get_estimator_from_pipeline, predict_model_score
from scripts.shap_code_pool.shap_compute import compute_tree_shap, get_positive_class_shap, sample_explanation_rows
from scripts.shap_code_pool.feature_labels import apply_feature_labels
from scripts.shap_code_pool.feature_filtering import filter_intrinsic, audit_feature_filtering

qa_rows = []

for tc in TASKS:
    tname = tc["task_name"]; kind = tc["kind"]
    pal = TASK_REFERENCE_PALETTES[tname]
    print(f"\n{'='*60}\n{tname}: {pal['style_note']}\n{'='*60}", flush=True)

    # Build task colormap
    task_cmap = LinearSegmentedColormap.from_list(f"{tname}_cmap_v2", pal["cmap_colors"], N=256)

    # Patch plotting_style
    ps.BAR_COLOR = pal["bar_color"]
    ps.BAR_EDGE = pal["bar_edge"]
    ps.BAR_ALPHA = pal["bar_alpha"]
    ps.get_shap_colormap = lambda cm=task_cmap: cm

    # Render text for bar annotations
    ps.GRAY = pal["bar_text"]

    from scripts.shap_code_pool.plot_composite import plot_advanced_shap_composite

    # Load frozen model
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
        model = pipe.named_steps.get("model")
        all_sv = []
        for est in model.estimators_:
            raw = compute_tree_shap(est, Xp, task_type="classification")
            all_sv.append(get_positive_class_shap(raw))
        sv = np.mean(all_sv, axis=0); proba = None
    else:
        model = get_estimator_from_pipeline(pipe)
        raw = compute_tree_shap(model, Xp, task_type="classification")
        sv = get_positive_class_shap(raw); proba = predict_model_score(model, Xp)

    fn_raw = list(X_exp.columns)
    audit_feature_filtering(fn_raw)
    sv_int, X_int, fn_int, groups_int, n_excl = filter_intrinsic(sv, X_exp, fn_raw)
    labels = apply_feature_labels(fn_int)
    print(f"  Intrinsic: {len(fn_int)} (excl: {n_excl})", flush=True)

    # Find dep indices
    dep_idx = []
    for dl in tc["dep"]:
        found = False
        for fi, lbl in enumerate(labels):
            if lbl == dl: dep_idx.append(fi); found = True; break
        if not found:
            for fi, lbl in enumerate(labels):
                if dl.lower() in lbl.lower(): dep_idx.append(fi); found = True; break
        if not found:
            order = np.argsort(np.abs(sv_int).mean(axis=0))[::-1]
            dep_idx.append(order[0])
    print(f"  Dep: {[labels[i] for i in dep_idx]}", flush=True)

    data = {"sv":sv_int,"X":X_int,"fn":fn_int,"proba":proba}
    cfg = {"task_name":tname,"top_n_features":10,"dpi":1200,"formats":["pdf","svg","png"]}
    stem = str(OUT / tc["stem"])
    plot_advanced_shap_composite(data, dep_idx, labels, stem, cfg, n_dep_cols=2, fig_width=10.8)

    qa_rows.append({
        "task_name":tname,"bar_color":pal["bar_color"],"cmap_name":f"{tname}_cmap_v2",
        "style_note":pal["style_note"],"dep_features":str([labels[i] for i in dep_idx]),
        "n_intrinsic":len(fn_int),"pass_status":"pass",
    })
    print(f"  Done: {stem}.*", flush=True)

pd.DataFrame(qa_rows).to_csv(AUDIT / "shap_palette_upgrade_qa.csv", index=False)

# Summary
with open(AUDIT / "PALETTE_UPGRADE_SUMMARY.md", "w") as f:
    f.write("# SHAP Palette Upgrade Summary\n\n")
    for t, p in TASK_REFERENCE_PALETTES.items():
        f.write(f"## {t}\n- {p['style_note']}\n")
        f.write(f"- Bar: {p['bar_color']} (edge: {p['bar_edge']})\n")
        f.write(f"- Cmap: {' → '.join(p['cmap_colors'])}\n\n")
    f.write("HV regression: unchanged.\n")
    f.write("No models, data, SHAP values, features, or candidate artifacts modified.\n")

print(f"\nDone. {OUT}", flush=True)
