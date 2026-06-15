"""
SHAP panel regeneration v3 — distinct task palettes + dependence feature eligibility screening.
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

from matplotlib.colors import LinearSegmentedColormap
import matplotlib.pyplot as plt
import numpy as np, pandas as pd
from pathlib import Path

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/figures/fig6/shap_panels_v3"
AUDIT = ROOT / "manuscript/workflow_audits/s4_3_shap_dep_screening_20260609"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)

# ============================================================
# PALETTE REGISTRY — 5 distinct bar colors, NO green/cyan duplication
# ============================================================
TASK_PALETTES = {
    "HV-high": {
        "bar_fill": "#2E7D32", "bar_edge": "#1B4D1F", "bar_alpha": 0.78,
        "annotation_color": "#0D2E10",
        "cmap_colors": ["#2E1065", "#9B7EC4", "#F5F2F9", "#FDBB84", "#E6550D"],
        "trend_line": "#1B4D1F", "transition_line": "#2E7D32", "median_line": "#7F8C8D",
    },
    "YS-high": {
        "bar_fill": "#1565C0", "bar_edge": "#0A3D7A", "bar_alpha": 0.78,
        "annotation_color": "#06244A",
        "cmap_colors": ["#0B3D5C", "#3A7CA5", "#F7F6F4", "#F6C85C", "#E89C0C"],
        "trend_line": "#0A3D7A", "transition_line": "#1565C0", "median_line": "#7F8C8D",
    },
    "UTS-high": {
        "bar_fill": "#C62828", "bar_edge": "#7A1818", "bar_alpha": 0.78,
        "annotation_color": "#4A0E0E",
        "cmap_colors": ["#2166AC", "#92C5DE", "#F7F7F7", "#F4A582", "#B2182B"],
        "trend_line": "#7A1818", "transition_line": "#C62828", "median_line": "#7F8C8D",
    },
    "EL-good": {
        "bar_fill": "#00838F", "bar_edge": "#004D55", "bar_alpha": 0.78,
        "annotation_color": "#002D33",
        "cmap_colors": ["#54278F", "#A67CDF", "#F5F3F7", "#FDBB84", "#E6550D"],
        "trend_line": "#004D55", "transition_line": "#00838F", "median_line": "#7F8C8D",
    },
    "phase-risk": {
        "bar_fill": "#8E24AA", "bar_edge": "#561468", "bar_alpha": 0.78,
        "annotation_color": "#3A0D46",
        "cmap_colors": ["#4A1486", "#9A7FBF", "#F5F0F7", "#FDD49E", "#CB181D"],
        "trend_line": "#561468", "transition_line": "#8E24AA", "median_line": "#7F8C8D",
    },
}

# ============================================================
# DEPENDENCE FEATURE CANDIDATE POOLS (per task)
# ============================================================
DEP_CANDIDATES = {
    "HV-high": ["r_at mean","r_met mean","FCC prox.","VEC","VEC mean","r_met std","delta","G std"],
    "YS-high": ["r_at mean","r_at std","VEC mean","G std","K std","FCC prox.","BCC/B2 prox.","T melt std"],
    "UTS-high":["r_at mean","VEC mean","r_at std","FCC prox.","G std","Base sum","BCC/B2 prox.","T melt std","chi std"],
    "EL-good": ["r_at std","FCC prox.","atomic_number_std","Al at.%","r_met mean","chi mean","T melt std","T melt mean"],
    "phase-risk":["r_at mean","VEC mean","FCC prox.","G mean","Base sum","chi mean","L12_readiness_he","Fe at.%","boiling_point_K"],
}

TASKS = [
    {"task_name":"HV-high","task_id":"performance_hv_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_hv_high_cls/X_all_active.parquet",
     "stem":"fig6b_hv_high_intrinsic_shap_panel"},
    {"task_name":"YS-high","task_id":"performance_ys_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_ys_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_ys_high_cls/X_all_active.parquet",
     "stem":"fig6c_ys_high_intrinsic_shap_panel"},
    {"task_name":"UTS-high","task_id":"performance_uts_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_uts_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_uts_high_cls/X_all_active.parquet",
     "stem":"fig6d_uts_high_intrinsic_shap_panel"},
    {"task_name":"EL-good","task_id":"performance_elong_good_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_elong_good_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_elong_good_cls/X_all_active.parquet",
     "stem":"fig6e_el_good_intrinsic_shap_panel"},
    {"task_name":"phase-risk","task_id":"phase_risk_internal","kind":"multilabel",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/phase_risk_internal__v2_refreeze_candidate.joblib",
     "data":"data/features/phase_risk_internal/X_all_active.parquet",
     "stem":"fig6f_phase_risk_intrinsic_shap_panel"},
]

# Monkey-patch plotting_style globals
import scripts.shap_code_pool.plotting_style as ps
ps.apply_matplotlib_style = lambda: None

from scripts.shap_code_pool.model_utils import load_frozen_pipeline, get_estimator_from_pipeline, predict_model_score
from scripts.shap_code_pool.shap_compute import compute_tree_shap, get_positive_class_shap, sample_explanation_rows
from scripts.shap_code_pool.feature_labels import apply_feature_labels
from scripts.shap_code_pool.feature_filtering import filter_intrinsic, audit_feature_filtering

# ============================================================
# Dependence feature eligibility screening
# ============================================================
def screen_dependence_candidates(candidate_names, labels, sv_int, X_int, fn_int):
    """
    Evaluate each candidate feature for dependence plotting eligibility.
    Returns list of (index, score) sorted best-first.
    """
    order = np.argsort(np.abs(sv_int).mean(axis=0))[::-1]  # mean|SHAP| rank
    results = []

    for cname in candidate_names:
        # Find intrinsic index
        fi = None
        for idx, lbl in enumerate(labels):
            if lbl == cname or cname.lower() in lbl.lower():
                fi = idx; break
        if fi is None:
            results.append({"candidate": cname, "found": False, "score": -1,
                            "notes": "Not found in intrinsic features"})
            continue

        xv = X_int.iloc[:, fi].values
        shap_v = sv_int[:, fi]
        valid = np.isfinite(xv) & np.isfinite(shap_v)
        valid_n = valid.sum()
        x_valid = xv[valid]
        s_valid = shap_v[valid]
        unique_n = len(np.unique(np.round(x_valid, 4)))
        x_iqr = np.percentile(x_valid, 75) - np.percentile(x_valid, 25)

        # Scoring
        score = 0
        if valid_n >= 200: score += 25
        elif valid_n >= 100: score += 15
        elif valid_n >= 50: score += 5
        if unique_n >= 20: score += 20
        elif unique_n >= 10: score += 10
        elif unique_n >= 5: score += 3
        if x_iqr > 0.01: score += 25
        elif x_iqr > 0.001: score += 15
        elif x_iqr > 0.0001: score += 5
        shap_std = np.std(s_valid)
        if shap_std > 0.5: score += 15
        elif shap_std > 0.1: score += 10
        elif shap_std > 0.01: score += 5
        # Rank bonus: higher importance = better
        rank = np.where(order == fi)[0][0] + 1
        if rank <= 8: score += 15
        elif rank <= 16: score += 8
        elif rank <= 24: score += 3

        fit_feasible = valid_n >= 50 and unique_n >= 8 and x_iqr > 0.001

        results.append({
            "candidate": cname, "found": True, "index": fi, "score": score,
            "valid_n": valid_n, "unique_n": unique_n, "x_iqr": float(x_iqr),
            "shap_std": float(shap_std), "rank": rank,
            "fit_feasible": fit_feasible,
            "notes": ""
        })

    results.sort(key=lambda r: r["score"], reverse=True)
    return results

all_screening = []

for tc in TASKS:
    tname = tc["task_name"]; kind = tc["kind"]
    pal = TASK_PALETTES[tname]
    print(f"\n{'='*60}\n{tname}\n{'='*60}", flush=True)

    task_cmap = LinearSegmentedColormap.from_list(f"{tname}_cmap_v3", pal["cmap_colors"], N=256)
    ps.BAR_COLOR = pal["bar_fill"]; ps.BAR_EDGE = pal["bar_edge"]
    ps.BAR_ALPHA = pal["bar_alpha"]; ps.GRAY = pal["annotation_color"]
    ps.get_shap_colormap = lambda cm=task_cmap: cm

    from scripts.shap_code_pool.plot_composite import plot_advanced_shap_composite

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
        model = pipe.named_steps.get("model")
        all_sv = [get_positive_class_shap(compute_tree_shap(est, Xp, "classification")) for est in model.estimators_]
        sv = np.mean(all_sv, axis=0); proba = None
    else:
        model = get_estimator_from_pipeline(pipe)
        sv = get_positive_class_shap(compute_tree_shap(model, Xp, "classification"))
        proba = predict_model_score(model, Xp)

    fn_raw = list(X_exp.columns)
    sv_int, X_int, fn_int, groups_int, n_excl = filter_intrinsic(sv, X_exp, fn_raw)
    labels = apply_feature_labels(fn_int)
    print(f"  Intrinsic: {len(fn_int)} (excl: {n_excl})", flush=True)

    # ---- Dependence feature screening ----
    candidates = DEP_CANDIDATES[tname]
    screening = screen_dependence_candidates(candidates, labels, sv_int, X_int, fn_int)
    for s in screening:
        s["task_name"] = tname; s["mean_abs_shap_rank"] = s.get("rank", -1)
        s["selected_for_plot"] = False; s["reject_reason"] = ""
        if "rank" not in s: s["rank"] = -1
    all_screening.extend(screening)

    # Select top 4 eligible features
    eligible = [s for s in screening if s.get("found") and s.get("fit_feasible", False)]
    if len(eligible) < 4:
        eligible = [s for s in screening if s.get("found") and s.get("valid_n", 0) >= 50]
    if len(eligible) < 4:
        eligible = [s for s in screening if s.get("found")]

    selected = eligible[:4]
    for s in selected:
        s["selected_for_plot"] = True
    # Mark unselected with reason
    for s in screening:
        if not s["selected_for_plot"]:
            if not s.get("found"):
                s["reject_reason"] = "Not found in intrinsic features"
            elif not s.get("fit_feasible", False):
                s["reject_reason"] = f"Insufficient data (n={s['valid_n']}, unique={s['unique_n']}, iqr={s['x_iqr']:.4f})"
            else:
                s["reject_reason"] = "Lower score than top 4"

    dep_idx = [s["index"] for s in selected]
    print(f"  Selected dep features: {[labels[i] for i in dep_idx]}", flush=True)
    for s in screening:
        flag = "SELECTED" if s["selected_for_plot"] else f"REJECTED: {s.get('reject_reason','')}"
        vn = s.get("valid_n", "?"); un = s.get("unique_n", "?")
        print(f"    {s['candidate']}: score={s['score']}, n={vn}, uniq={un} -> {flag}", flush=True)

    data = {"sv": sv_int, "X": X_int, "fn": fn_int, "proba": proba}
    cfg = {"task_name": tname, "top_n_features": 10, "dpi": 1200, "formats": ["pdf", "svg", "png"]}
    stem = str(OUT / tc["stem"])
    plot_advanced_shap_composite(data, dep_idx, labels, stem, cfg, n_dep_cols=2, fig_width=10.8)
    print(f"  Done: {stem}.*", flush=True)

# Save screening table
screen_df = pd.DataFrame(all_screening)
screen_df.to_csv(AUDIT / "dependence_feature_selection.csv", index=False)

# Summary
with open(AUDIT / "PALETTE_AND_DEP_SUMMARY.md", "w") as f:
    f.write("# SHAP v3 — Palette + Dependence Screening Summary\n\n")
    for tname, pal in TASK_PALETTES.items():
        f.write(f"## {tname}\n")
        f.write(f"- Bar fill: {pal['bar_fill']}, Bar edge: {pal['bar_edge']}\n")
        f.write(f"- Cmap: {' → '.join(pal['cmap_colors'])}\n")
        sel = [s for s in all_screening if s["task_name"] == tname and s["selected_for_plot"]]
        f.write(f"- Selected dep features: {[s['candidate'] for s in sel]}\n\n")
    f.write("HV regression: unchanged.\n")
    f.write("No models, data, SHAP values, or candidate artifacts modified.\n")

print(f"\nDone. {OUT}", flush=True)
print(f"Screening table: {AUDIT}/dependence_feature_selection.csv", flush=True)
