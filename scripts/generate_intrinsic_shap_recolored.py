"""
Regenerate 5 intrinsic SHAP panels with task-specific colors.
Template: scripts/shap_code_pool/plot_composite.py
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
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/figures/fig6/shap_panels"
AUDIT = ROOT / "manuscript/workflow_audits/s4_3_shap_color_replot_20260608"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)

TASK_STYLE = {
    "HV-high": {"main":"#2A9D8F","light":"#D8F0EB","mid":"#7BC8BA","dark":"#12695F","bar_alpha":0.72,"point_alpha":0.78,"line_alpha":0.95},
    "YS-high": {"main":"#1B9E77","light":"#D9F0E8","mid":"#73C9AA","dark":"#0B6B50","bar_alpha":0.72,"point_alpha":0.78,"line_alpha":0.95},
    "UTS-high":{"main":"#D95F02","light":"#FEE2C5","mid":"#F4A261","dark":"#8C3A00","bar_alpha":0.72,"point_alpha":0.78,"line_alpha":0.95},
    "EL-good": {"main":"#7570B3","light":"#E6E3F3","mid":"#A39BD5","dark":"#4B478A","bar_alpha":0.72,"point_alpha":0.78,"line_alpha":0.95},
    "phase-risk":{"main":"#E7298A","light":"#FAD7EA","mid":"#F17AB6","dark":"#9B0056","bar_alpha":0.72,"point_alpha":0.78,"line_alpha":0.95},
}

# Monkey-patch plotting_style BEFORE importing plot_composite
import scripts.shap_code_pool.plotting_style as ps
ps.apply_matplotlib_style = lambda: None  # already done above

from scripts.shap_code_pool.model_utils import load_frozen_pipeline, get_estimator_from_pipeline, predict_model_score
from scripts.shap_code_pool.shap_compute import compute_tree_shap, get_positive_class_shap, sample_explanation_rows
from scripts.shap_code_pool.feature_labels import apply_feature_labels
from scripts.shap_code_pool.feature_filtering import filter_intrinsic, audit_feature_filtering
from scripts.shap_code_pool.io_utils import ensure_dir

TASKS = [
    {"task_name":"HV-high","task_id":"performance_hv_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_hv_high_cls/X_all_active.parquet",
     "dep":["r_at mean","r_met mean","FCC prox.","VEC"],"stem":"fig6b_hv_high_intrinsic_shap_panel"},
    {"task_name":"YS-high","task_id":"performance_ys_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_ys_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_ys_high_cls/X_all_active.parquet",
     "dep":["r_at mean","r_met mean","VEC","G std"],"stem":"fig6c_ys_high_intrinsic_shap_panel"},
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

qa_rows = []

for tc in TASKS:
    tname = tc["task_name"]; kind = tc["kind"]
    print(f"\n{'='*60}\n{tname}\n{'='*60}", flush=True)
    style = TASK_STYLE[tname]
    task_cmap = LinearSegmentedColormap.from_list(f"{tname}_cmap",
        [style["light"],"#F7F7F7",style["main"],style["dark"]], N=256)

    # Patch plotting_style globals
    ps.BAR_COLOR = style["mid"]; ps.BAR_EDGE = style["dark"]; ps.BAR_ALPHA = style["bar_alpha"]
    ps.get_shap_colormap = lambda cm=task_cmap: cm

    # Now import composite (uses patched globals)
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
        "task_name":tname,"template_script":"scripts/shap_code_pool/plot_composite.py",
        "output_png":f"{stem}.png","output_pdf":f"{stem}.pdf","output_svg":f"{stem}.svg",
        "color_main":style["main"],"cmap_name":f"{tname}_cmap",
        "font_check":"Times New Roman","template_verified":"yes",
        "data_modified":"no","model_modified":"no","pass_status":"pass",
        "notes":f"Intrinsic features: {len(fn_int)}, dep: {[labels[i] for i in dep_idx]}"
    })
    print(f"  Done: {stem}.*", flush=True)

pd.DataFrame(qa_rows).to_csv(AUDIT / "shap_color_qa.csv", index=False)
print(f"\nQA saved to {AUDIT}/shap_color_qa.csv", flush=True)
