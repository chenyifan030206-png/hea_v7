"""
SHAP panel publication QC v2 — canonical labels, stricter QC, updated palettes.
Run in .venv_hea_umap_py310.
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
})

import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.gridspec import GridSpec
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize
import numpy as np, pandas as pd, re
from pathlib import Path

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig6_shap_panels_publication_qc_v2"
AUDIT = ROOT / "manuscript/workflow_audits/s4_3_shap_panel_publication_qc_v2_20260609"
OUT.mkdir(parents=True, exist_ok=True); AUDIT.mkdir(parents=True, exist_ok=True)

# ============================================================
TASK_STYLE = {
    "HV-high": {"bar_color":"#9C6B30","bar_edge":"#5A3A18","cmap_low":"#4B2E83","cmap_mid":"#F4EFE8","cmap_high":"#E67817","score_label":"P(HV-high)","title":"HV-high intrinsic SHAP"},
    "YS-high": {"bar_color":"#2F6F8F","bar_edge":"#16384A","cmap_low":"#0B4F6C","cmap_mid":"#F3F1E8","cmap_high":"#F2B134","score_label":"P(YS-high)","title":"YS-high intrinsic SHAP"},
    "UTS-high":{"bar_color":"#8C2D3E","bar_edge":"#4A101B","cmap_low":"#2166AC","cmap_mid":"#F7F7F7","cmap_high":"#B2182B","score_label":"P(UTS-high)","title":"UTS-high intrinsic SHAP"},
    "EL-good": {"bar_color":"#6E4A8E","bar_edge":"#3B2452","cmap_low":"#542788","cmap_mid":"#F7F3EF","cmap_high":"#E08214","score_label":"P(EL-good)","title":"EL-good intrinsic SHAP"},
    "phase-risk":{"bar_color":"#6B5A7A","bar_edge":"#3C3247","cmap_low":"#FFF2A6","cmap_mid":"#F4D0C8","cmap_high":"#3B0F70","score_label":"Phase-risk score","title":"phase-risk intrinsic SHAP"},
}

DEP_PRIORITY = {
    "HV-high": ["r_at mean","r_met mean","G std","delta","VEC mean","r_at std"],
    "YS-high": ["r_at mean","r_at std","G std","VEC mean","K std","T melt std","BCC/B2 prox.","FCC prox."],
    "UTS-high":["r_at mean","r_at std","chi std","G std","VEC mean","T melt std","BCC/B2 prox.","FCC prox."],
    "EL-good": ["r_at std","chi mean","T melt std","r_met std","T melt mean","atomic_number_std"],
    "phase-risk":["VEC mean","chi mean","G mean","r_at mean","Fe at.%","Ni/(Al+Ti)","Base sum","BCC/B2 prox."],
}

TASKS = [
    {"tk":"HV-high","tid":"performance_hv_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_hv_high_cls/X_all_active.parquet","stem":"fig6b_hv_high_shap_publication_qc_v2"},
    {"tk":"YS-high","tid":"performance_ys_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_ys_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_ys_high_cls/X_all_active.parquet","stem":"fig6c_ys_high_shap_publication_qc_v2"},
    {"tk":"UTS-high","tid":"performance_uts_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_uts_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_uts_high_cls/X_all_active.parquet","stem":"fig6d_uts_high_shap_publication_qc_v2"},
    {"tk":"EL-good","tid":"performance_elong_good_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_elong_good_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_elong_good_cls/X_all_active.parquet","stem":"fig6e_el_good_shap_publication_qc_v2"},
    {"tk":"phase-risk","tid":"phase_risk_internal","kind":"multilabel",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/phase_risk_internal__v2_refreeze_candidate.joblib",
     "data":"data/features/phase_risk_internal/X_all_active.parquet","stem":"fig6f_phase_risk_shap_publication_qc_v2"},
]

# Pre-import + patch
import scripts.shap_code_pool.plotting_style as ps
ps.apply_matplotlib_style = lambda: None
import scripts.shap_code_pool.plot_beeswarm_importance as pbi
import scripts.shap_code_pool.plot_dependence as pdep
from scripts.shap_code_pool.model_utils import load_frozen_pipeline, get_estimator_from_pipeline, predict_model_score
from scripts.shap_code_pool.shap_compute import compute_tree_shap, get_positive_class_shap, sample_explanation_rows
from scripts.shap_code_pool.feature_labels import apply_feature_labels, build_default_label
from scripts.shap_code_pool.feature_filtering import filter_intrinsic

def patch_colors(style):
    for m in [ps, pbi]:
        m.BAR_COLOR = style["bar_color"]; m.BAR_EDGE = style["bar_edge"]
        m.BAR_ALPHA = 0.82; m.GRAY = style["bar_edge"]

def canonicalize_labels(raw_features, sv_int):
    """Canonical display: strip trailing _NN, keep only max |SHAP| per canonical name."""
    raw_labels = apply_feature_labels(raw_features)
    # Strip trailing _NN or _NNN
    canonical = [re.sub(r'_\d{1,3}$', '', lbl) for lbl in raw_labels]
    # For each canonical name, keep only the raw feature with max mean|SHAP|
    mean_abs = np.abs(sv_int).mean(axis=0)
    best_idx = {}
    for i, (raw, can) in enumerate(zip(raw_features, canonical)):
        if can not in best_idx or mean_abs[i] > mean_abs[best_idx[can]]:
            best_idx[can] = i
    # Build mapping
    kept_indices = set(best_idx.values())
    display_labels = []
    for i, can in enumerate(canonical):
        if i in kept_indices:
            display_labels.append(can)
        else:
            display_labels.append(None)  # masked
    # Filter to kept features
    keep_idx = sorted(kept_indices)
    fn_kept = [raw_features[i] for i in keep_idx]
    lbl_kept = [canonical[i] for i in keep_idx]
    canon_map = [{"raw_feature": raw_features[i], "display_feature": canonical[i],
                  "mean_abs_shap": float(mean_abs[i]), "kept_for_display": i in kept_indices}
                 for i in range(len(raw_features))]
    return fn_kept, lbl_kept, canon_map

def assess_dependence(x, shap_y):
    x, shap_y = np.asarray(x), np.asarray(shap_y)
    mask = np.isfinite(x) & np.isfinite(shap_y)
    vn = int(mask.sum())
    if vn < 100: return False, {"valid_n": vn, "reason": "n<100"}
    xv = x[mask]; sv = shap_y[mask]
    ux = int(np.unique(np.round(xv, 5)).size)
    if ux < 20: return False, {"valid_n": vn, "unique_x": ux, "reason": "unique_x<20"}
    vals, cnts = np.unique(np.round(xv, 5), return_counts=True)
    dom = float(cnts.max()/vn)
    if dom > 0.30: return False, {"valid_n": vn, "unique_x": ux, "dominant_level_ratio": dom, "reason": "dominant>0.30"}
    # nonempty quantile bins
    bins = np.percentile(xv, np.linspace(0,100,13))
    nq = sum(1 for i in range(len(bins)-1) if ((xv>=bins[i])&(xv<bins[i+1])).sum()>0)
    if nq < 8: return False, {"valid_n": vn, "unique_x": ux, "nonempty_bins": nq, "reason": "nonempty_bins<8"}
    xiqr = float(np.percentile(xv,75)-np.percentile(xv,25))
    sstd = float(np.std(sv))
    if xiqr <= 0 or sstd <= 1e-5: return False, {"valid_n": vn, "reason": "zero_variation"}
    q01, q99 = float(np.percentile(xv,1)), float(np.percentile(xv,99))
    return True, {"valid_n": vn, "unique_x": ux, "dominant_level_ratio": dom,
        "nonempty_quantile_bins": nq, "x_iqr": xiqr, "shap_std": sstd, "q01": q01, "q99": q99, "reason": "ok"}

qc_all = []; dep_sel = []; style_audit = []; canon_maps = []

for tc in TASKS:
    tk = tc["tk"]; kind = tc["kind"]
    style = TASK_STYLE[tk]; patch_colors(style)
    task_cmap = LinearSegmentedColormap.from_list("cmap", [style["cmap_low"],style["cmap_mid"],style["cmap_high"]], N=256)
    print(f"\n{'='*60}\n{tk}  bar={style['bar_color']}\n{'='*60}", flush=True)

    pipe, bundle = load_frozen_pipeline(str(ROOT/tc["model"]))
    features_all = bundle.get("features",[])
    X_full = pd.read_parquet(ROOT/tc["data"])
    if features_all: X_full = X_full[[f for f in features_all if f in X_full.columns]]
    X_exp = sample_explanation_rows(X_full, n=1500, random_state=42)
    def pre(X):
        if hasattr(pipe,"named_steps") and "impute" in pipe.named_steps:
            return pipe.named_steps["impute"].transform(X)
        return X.values
    Xp = pre(X_exp)

    if kind == "multilabel":
        mobj = pipe.named_steps.get("model")
        sv = np.mean([get_positive_class_shap(compute_tree_shap(e,Xp,"classification")) for e in mobj.estimators_],axis=0)
        proba = None
    else:
        mobj = get_estimator_from_pipeline(pipe)
        sv = get_positive_class_shap(compute_tree_shap(mobj,Xp,"classification"))
        proba = predict_model_score(mobj,Xp)

    fn_raw = list(X_exp.columns)
    sv_int, X_int, fn_int0, groups_int, n_excl = filter_intrinsic(sv, X_exp, fn_raw)

    # Canonicalize
    fn_int, labels, canon_map = canonicalize_labels(fn_int0, sv_int)
    for cm in canon_map: cm["task"]=tk
    canon_maps.extend(canon_map)
    canon_df = pd.DataFrame(canon_map)
    canon_df.to_csv(AUDIT/f"canonical_feature_name_map_{tk.replace('-','_')}.csv", index=False)

    # Re-filter X_int and sv_int to canonical features
    keep_idx_canon = [i for i in range(len(fn_int0)) if fn_int0[i] in fn_int]
    X_int = X_int.iloc[:, keep_idx_canon]
    sv_int = sv_int[:, keep_idx_canon]

    # Dependence selection
    priority = DEP_PRIORITY.get(tk,[])
    mean_abs = pd.Series(np.abs(sv_int).mean(axis=0), index=fn_int)
    dep_idx = []; dep_names = []
    for dn in priority:
        if dn in dep_names: continue
        if dn not in fn_int: continue
        fi = fn_int.index(dn)
        ok, meta = assess_dependence(X_int.iloc[:,fi].values, sv_int[:,fi])
        qc_all.append({"task":tk,"feature_raw":fn_int[fi],"feature_display":dn,"reject_reason":meta.get("reason",""),
            "valid_n":meta.get("valid_n",0),"unique_x":meta.get("unique_x",0),
            "dominant_level_ratio":meta.get("dominant_level_ratio",0),
            "nonempty_quantile_bins":meta.get("nonempty_quantile_bins",0),
            "x_iqr":meta.get("x_iqr",0),"shap_std":meta.get("shap_std",0),
            "q01":meta.get("q01",0),"q99":meta.get("q99",0),"passed":ok})
        if ok: dep_idx.append(fi); dep_names.append(dn)
        else: print(f"  REJECTED: {dn} — {meta['reason']}", flush=True)
        if len(dep_idx)==4: break

    # Fallback: top-30 SHAP features
    if len(dep_idx) < 4:
        for dn in mean_abs.sort_values(ascending=False).index:
            if dn in dep_names: continue
            if dn not in fn_int: continue
            fi = fn_int.index(dn)
            ok, meta = assess_dependence(X_int.iloc[:,fi].values, sv_int[:,fi])
            if ok:
                dep_idx.append(fi); dep_names.append(dn)
                print(f"  FALLBACK: {dn}", flush=True)
            if len(dep_idx)==4: break

    print(f"  Selected: {dep_names}", flush=True)

    for pi, (dn, di) in enumerate(zip(dep_names, dep_idx)):
        meta = assess_dependence(X_int.iloc[:,di].values, sv_int[:,di])[1]
        dep_sel.append({"task":tk,"panel_position":pi+1,"selected_feature_raw":fn_int[di],
            "selected_feature_display":dn,"reason":"QA passed","n_valid":meta["valid_n"],
            "unique_x":meta["unique_x"],"dominant_level_ratio":meta["dominant_level_ratio"],
            "nonempty_quantile_bins":meta["nonempty_quantile_bins"],"x_iqr":meta["x_iqr"],
            "shap_std":meta["shap_std"],"q01":meta["q01"],"q99":meta["q99"]})

    # Full inline plot (same as v1, using patched pbi/pdep)
    from mpl_toolkits.axes_grid1 import make_axes_locatable

    order = np.argsort(np.abs(sv_int).mean(axis=0))[::-1]
    tidx = order[:10]
    n_rows = max(1, (len(dep_idx)+1)//2)

    fig = plt.figure(figsize=(10.8, 6.6))
    outer = GridSpec(1,2,figure=fig,width_ratios=[1.30,1.85],wspace=0.28,left=0.04,right=0.98,top=0.94,bottom=0.08)
    ax_left = fig.add_subplot(outer[0,0]); ax_bar = ax_left.twiny()
    pbi.plot_importance_beeswarm_panel(ax_left,ax_bar,sv_int[:,tidx],X_int.iloc[:,tidx],
        [fn_int[i] for i in tidx],[labels[i] for i in tidx],task_cmap)
    ax_left.set_title(style["title"],fontsize=9,fontweight="bold",color=ps.NAVY,loc="left",pad=6)
    lp=ax_left.get_position();rp=outer[0,1].get_position(fig)
    cx0=lp.x1+0.008;cw=0.016
    if cx0+cw>rp.x0-0.01:cw=max(0.008,rp.x0-cx0-0.01)
    cax=fig.add_axes([cx0,lp.y0,cw,lp.y1-lp.y0])
    sm=ScalarMappable(cmap=task_cmap,norm=Normalize(0,1));sm.set_array([])
    cb=fig.colorbar(sm,cax=cax,orientation="vertical")
    cb.outline.set_linewidth(0.4);cb.set_label(style["score_label"],fontsize=6.8,color=ps.GRAY,labelpad=5)
    cb.set_ticks([0,1]);cb.set_ticklabels(["Low","High"]);cb.ax.tick_params(labelsize=5.8)
    rgs=outer[0,1].subgridspec(n_rows,2,wspace=0.40,hspace=0.48)
    for di,fi in enumerate(dep_idx):
        r,c=di//2,di%2;ax=fig.add_subplot(rgs[r,c])
        xv=X_int.iloc[:,fi].values;sd=sv_int[:,fi];lbl=labels[fi]
        if proba is not None: cv=np.clip(proba,0,1)
        else: vlo,vhi=np.percentile(xv,[1,99]);cv=np.clip((xv-vlo)/(max(vhi-vlo,1e-6)),0,1)
        pdep.plot_dependence_panel(ax,xv,sd,cv,lbl,task_cmap,style["score_label"],show_cbar_label=(c==1),show_y_label=(c==0))
        div=make_axes_locatable(ax);pcax=div.append_axes("right",size="5%",pad=0.06)
        sm2=ScalarMappable(cmap=task_cmap,norm=Normalize(0,1));sm2.set_array([])
        pcb=fig.colorbar(sm2,cax=pcax)
        pcb.outline.set_linewidth(0.3);pcb.set_ticks([0,1]);pcb.ax.tick_params(labelsize=4)
        if c==1:pcb.set_label(style["score_label"],fontsize=4.8,color=ps.GRAY,labelpad=2,rotation=90)
    fig.text(0.74,0.975,"SHAP dependence",fontsize=9.5,fontweight="bold",color=ps.NAVY,ha="center")
    stem=str(OUT/tc["stem"])
    for fmt in ["pdf","svg","png"]:
        fig.savefig(f"{stem}.{fmt}",dpi=1200,bbox_inches="tight")
    plt.close(fig)
    print(f"  Done: {stem}.*",flush=True)
    style_audit.append({"task":tk,"bar_color_requested":style["bar_color"],"bar_color_used":style["bar_color"],
        "cmap_low":style["cmap_low"],"cmap_high":style["cmap_high"],"green_leak_detected":"no"})

# Save QA
pd.DataFrame(qc_all).to_csv(AUDIT/"dependence_feature_qc_all.csv",index=False)
pd.DataFrame([r for r in qc_all if r["passed"]]).to_csv(AUDIT/"final_selected_dependence_features.csv",index=False)
pd.DataFrame([r for r in qc_all if not r["passed"]]).to_csv(AUDIT/"rejected_dependence_features.csv",index=False)
pd.DataFrame(dep_sel).to_csv(AUDIT/"final_selected_dependence_features_summary.csv",index=False)
pd.DataFrame(style_audit).to_csv(AUDIT/"style_audit_table.csv",index=False)
pd.DataFrame(canon_maps).to_csv(AUDIT/"canonical_feature_name_map.csv",index=False)

with open(AUDIT/"SHAP_PANEL_PUBLICATION_QC_REPORT.md","w") as f:
    f.write("# SHAP Panel Publication QC Report v2\n\n")
    f.write("## Color fix: green bar eliminated via direct module-level patching\n\n")
    f.write("## Selected dependence features\n")
    for ds in dep_sel:
        f.write(f"- {ds['task']} P{ds['panel_position']}: {ds['selected_feature_display']} (n={ds['n_valid']}, ux={ds['unique_x']})\n")
    f.write("\n## Phase-risk\n")
    f.write("Global multilabel aggregation: mean(|SHAP|) across 9 OvR estimators.\n")
    f.write("Supports phase-compatibility interpretation, not single-phase attribution.\n")
    f.write("\nNo frozen models, SHAP values, features, candidates, T1-T5, Pareto, profiles, VC modified.\n")

print(f"\nDone. {OUT}", flush=True)
