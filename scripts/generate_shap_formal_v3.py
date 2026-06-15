"""
SHAP formal v3 — phase-proxy filtering, canonical display names, dependence QC, contact sheet.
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
OUT = ROOT / "manuscript/latex/figures/fig6_shap_panels_formal_v3"
AUDIT = ROOT / "manuscript/workflow_audits/s4_3_shap_panel_formal_v3_20260609"
OUT.mkdir(parents=True, exist_ok=True); AUDIT.mkdir(parents=True, exist_ok=True)

# ============================================================
TASK_STYLE = {
    "HV-high":  {"bar":"#9C6B30","edge":"#6B3D18","cl":"#4B2E83","cm":"#F2EDEB","ch":"#E67E22","score":"P(HV-high)","title":"HV-high SHAP"},
    "YS-high":  {"bar":"#2F6F8F","edge":"#1A4052","cl":"#084C61","cm":"#F4F1DE","ch":"#F2B134","score":"P(YS-high)","title":"YS-high SHAP"},
    "UTS-high": {"bar":"#8C2D3E","edge":"#5A1822","cl":"#2166AC","cm":"#F7F7F7","ch":"#B2182B","score":"P(UTS-high)","title":"UTS-high SHAP"},
    "EL-good":  {"bar":"#6E4A8E","edge":"#3E2660","cl":"#542788","cm":"#F7F7F7","ch":"#E08214","score":"P(EL-good)","title":"EL-good SHAP"},
    "phase-risk":{"bar":"#6B5A7A","edge":"#3D2E4A","cl":"#FEE08B","cm":"#F7F7F7","ch":"#2D004B","score":"Phase-risk score","title":"phase-risk SHAP"},
}

DEP_PRIORITY = {
    "HV-high": ["atomic radius mean","metallic radius mean","metallic radius std.","shear modulus std.",
                "atomic-size mismatch δ","VEC mean","VEC std.","atomic radius std.","bulk modulus std."],
    "YS-high": ["atomic radius std.","atomic radius mean","melting point std.","shear modulus std.",
                "shear modulus mean","VEC mean","bulk modulus std.","melting point mean","maximum elemental fraction"],
    "UTS-high":["electronegativity std.","atomic radius mean","melting point std.","shear modulus std.",
               "Al+Ti (at.%)","VEC mean","atomic radius std.","base-element sum","melting point mean"],
    "EL-good": ["atomic radius std.","electronegativity mean","melting point std.","metallic radius std.",
                "melting point mean","metallic radius mean","atomic number std.","atomic number mean","boiling point"],
    "phase-risk":["VEC mean","shear modulus mean","atomic radius mean","electronegativity mean",
                  "base-element sum","Ni/(Al+Ti)","Fe (at.%)","boiling point","atomic number mean"],
}

EXCLUDE_DISPLAY = {"L12_readiness_he","FCC prox.","BCC/B2 prox.","B2 prox.","phase prox.",
    "Laves prox.","Sigma prox.","IM prox.","SS prox.","AM prox."}
EXCLUDE_PATTERN = re.compile(r"readiness|_prox\.|phase_prox", re.IGNORECASE)

DISPLAY_MAP = {
    "r_at mean":"atomic radius mean","r_at std":"atomic radius std.",
    "r_met mean":"metallic radius mean","r_met std":"metallic radius std.",
    "VEC":"VEC","VEC mean":"VEC mean","VEC std":"VEC std.",
    "G mean":"shear modulus mean","G std":"shear modulus std.",
    "K mean":"bulk modulus mean","K std":"bulk modulus std.",
    "chi mean":"electronegativity mean","chi std":"electronegativity std.",
    "T melt mean":"melting point mean","T melt std":"melting point std.",
    "boiling_point_K":"boiling point","boiling_point_K_":"boiling point",
    "atomic_number":"atomic number mean","atomic_number_std":"atomic number std.",
    "atomic_radius_weighted_mean":"atomic radius mean","atomic_radius_weighted_std":"atomic radius std.",
    "metallic_radius_weighted_mean":"metallic radius mean","metallic_radius_weighted_std":"metallic radius std.",
    "shear_modulus_GPa_weighted_mean":"shear modulus mean","shear_modulus_GPa_weighted_std":"shear modulus std.",
    "bulk_modulus_GPa_weighted_mean":"bulk modulus mean","bulk_modulus_GPa_weighted_std":"bulk modulus std.",
    "valence_electrons_weighted_mean":"VEC mean","valence_electrons_weighted_std":"VEC std.",
    "electronegativity_pauling_weighted_mean":"electronegativity mean","electronegativity_pauling_weighted_std":"electronegativity std.",
    "melting_point_K_weighted_mean":"melting point mean","melting_point_K_weighted_std":"melting point std.",
    "melting_point_K_range":"melting point range",
    "delta":"atomic-size mismatch δ","atomic_size_mismatch_delta":"atomic-size mismatch δ",
    "Al at.%":"Al (at.%)","Fe at.%":"Fe (at.%)","Al+Ti":"Al+Ti (at.%)",
    "max_fraction":"maximum elemental fraction","Base sum":"base-element sum",
    "Ni/(Al+Ti)":"Ni/(Al+Ti)","Al/Ti":"Al/Ti",
    "FCC_stabilizer_sum":"FCC prox.","BCC_B2_stabilizer_sum":"BCC/B2 prox.",
}

def canonical_display(raw_name):
    """Canonical display name, stripping _NN suffix, applying DISPLAY_MAP."""
    base = re.sub(r'_\d{1,3}$', '', str(raw_name))
    if base in DISPLAY_MAP: return DISPLAY_MAP[base]
    return base

TASKS = [
    {"tk":"HV-high","tid":"performance_hv_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_hv_high_cls/X_all_active.parquet","stem":"fig6b_hv_high_shap_formal_v3"},
    {"tk":"YS-high","tid":"performance_ys_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_ys_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_ys_high_cls/X_all_active.parquet","stem":"fig6c_ys_high_shap_formal_v3"},
    {"tk":"UTS-high","tid":"performance_uts_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_uts_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_uts_high_cls/X_all_active.parquet","stem":"fig6d_uts_high_shap_formal_v3"},
    {"tk":"EL-good","tid":"performance_elong_good_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_elong_good_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_elong_good_cls/X_all_active.parquet","stem":"fig6e_el_good_shap_formal_v3"},
    {"tk":"phase-risk","tid":"phase_risk_internal","kind":"multilabel",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/phase_risk_internal__v2_refreeze_candidate.joblib",
     "data":"data/features/phase_risk_internal/X_all_active.parquet","stem":"fig6f_phase_risk_shap_formal_v3"},
]

# Pre-import + patch all modules
import scripts.shap_code_pool.plotting_style as ps
ps.apply_matplotlib_style = lambda: None
import scripts.shap_code_pool.plot_beeswarm_importance as pbi
import scripts.shap_code_pool.plot_dependence as pdep
from scripts.shap_code_pool.model_utils import load_frozen_pipeline, get_estimator_from_pipeline, predict_model_score
from scripts.shap_code_pool.shap_compute import compute_tree_shap, get_positive_class_shap, sample_explanation_rows
from scripts.shap_code_pool.feature_filtering import filter_intrinsic

def patch_colors(style):
    for m in [ps, pbi]:
        m.BAR_COLOR = style["bar"]; m.BAR_EDGE = style["edge"]; m.BAR_ALPHA = 0.82
        m.GRAY = style["edge"]

def assess(x, shap_y):
    x=np.asarray(x);shap_y=np.asarray(shap_y)
    mask=np.isfinite(x)&np.isfinite(shap_y);vn=int(mask.sum())
    if vn<100: return False,{"vn":vn,"reason":"n<100"}
    xv=x[mask];ux=int(np.unique(np.round(xv,5)).size)
    if ux<20: return False,{"vn":vn,"ux":ux,"reason":"unique_x<20"}
    v,c=np.unique(np.round(xv,5),return_counts=True);dom=float(c.max()/vn)
    if dom>0.45: return False,{"vn":vn,"ux":ux,"dom":dom,"reason":"dominant>0.45"}
    return True,{"vn":vn,"ux":ux,"dom":dom,"reason":"ok"}

excluded_features = []; dep_qc = []; dep_sel = []; style_audit = []  ; filtered_summaries = []
contact_images = []

for tc in TASKS:
    tk=tc["tk"];kind=tc["kind"];style=TASK_STYLE[tk];patch_colors(style)
    cmap=LinearSegmentedColormap.from_list("cmap",[style["cl"],style["cm"],style["ch"]],N=256)
    print(f"\n{'='*60}\n{tk}  bar={style['bar']}\n{'='*60}",flush=True)

    pipe,bundle=load_frozen_pipeline(str(ROOT/tc["model"]))
    fa=bundle.get("features",[]);X_full=pd.read_parquet(ROOT/tc["data"])
    if fa:X_full=X_full[[f for f in fa if f in X_full.columns]]
    X_exp=sample_explanation_rows(X_full,n=1500,random_state=42)
    def pre(X):
        if hasattr(pipe,"named_steps")and"impute"in pipe.named_steps:
            return pipe.named_steps["impute"].transform(X)
        return X.values
    Xp=pre(X_exp)
    if kind=="multilabel":
        mobj=pipe.named_steps.get("model")
        sv=np.mean([get_positive_class_shap(compute_tree_shap(e,Xp,"classification"))for e in mobj.estimators_],axis=0);proba=None
    else:
        mobj=get_estimator_from_pipeline(pipe)
        sv=get_positive_class_shap(compute_tree_shap(mobj,Xp,"classification"));proba=predict_model_score(mobj,Xp)

    fn_raw=list(X_exp.columns)
    sv_int,X_int,fn_int0,groups_int,n_excl=filter_intrinsic(sv,X_exp,fn_raw)

    # Canonical display names (strip _NN, apply display map)
    raw_display=[canonical_display(f) for f in fn_int0]

    # Identify excluded (phase-proxy/readiness)
    excluded_idx=set()
    for i,d in enumerate(raw_display):
        if d in EXCLUDE_DISPLAY or EXCLUDE_PATTERN.search(d):
            excluded_idx.add(i)
            excluded_features.append({"task":tk,"feature":fn_int0[i],"display":d,
                "mean_abs_shap":float(np.abs(sv_int[:,i]).mean()),"exclusion_reason":"phase_proxy_or_readiness"})

    # Unfiltered Top-10
    mean_abs_full=pd.Series(np.abs(sv_int).mean(axis=0),index=fn_int0).sort_values(ascending=False)
    for ri,(fn,v) in enumerate(mean_abs_full.head(20).items()):
        filtered_summaries.append({"task":tk,"rank":ri+1,"feature":fn,"display":raw_display[fn_int0.index(fn)],
            "mean_abs_shap":float(v),"excluded":fn_int0.index(fn) in excluded_idx})

    # Filtered top-10: exclude phase proxies
    keep_idx=[i for i in range(len(fn_int0)) if i not in excluded_idx]
    mean_abs_filt=pd.Series({fn_int0[i]:np.abs(sv_int[:,i]).mean() for i in keep_idx}).sort_values(ascending=False)
    top10_idx=[fn_int0.index(f) for f in mean_abs_filt.head(10).index]
    top10_display=[raw_display[i] for i in top10_idx]

    # Dependence selection
    dep_idx=[];dep_names=[]
    priority=DEP_PRIORITY.get(tk,[])
    for dn in priority:
        if dn in dep_names:continue
        candidates=[i for i in keep_idx if raw_display[i]==dn]
        if not candidates:continue
        fi=candidates[0]
        ok,meta=assess(X_int.iloc[:,fi].values,sv_int[:,fi])
        dep_qc.append({"task":tk,"feature":fn_int0[fi],"display":dn,"exists":True,
            "n_non_missing":meta.get("vn",0),"unique_x":meta.get("ux",0),
            "dominant_value_fraction":meta.get("dom",0),"selected":ok,"fallback_rank":len(dep_idx)+1,
            "rejection_reason":""if ok else meta["reason"]})
        if ok:dep_idx.append(fi);dep_names.append(dn)
        if len(dep_idx)==4:break
    # Fallback
    if len(dep_idx)<4:
        for fi in keep_idx:
            if fi in dep_idx:continue
            ok,meta=assess(X_int.iloc[:,fi].values,sv_int[:,fi])
            if ok:dep_idx.append(fi);dep_names.append(raw_display[fi]);dep_qc.append(
                {"task":tk,"feature":fn_int0[fi],"display":raw_display[fi],"selected":True,"fallback_rank":len(dep_idx)})
            if len(dep_idx)==4:break

    for pi,(dn,di) in enumerate(zip(dep_names,dep_idx)):
        meta=assess(X_int.iloc[:,di].values,sv_int[:,di])[1]
        dep_sel.append({"task":tk,"panel":pi+1,"feature":fn_int0[di],"display":dn,
            "vn":meta["vn"],"ux":meta["ux"],"dom":meta["dom"]})
    print(f"  Summary top10: {top10_display}",flush=True)
    print(f"  Dep selected: {dep_names}",flush=True)

    # Full inline composite plot
    from mpl_toolkits.axes_grid1 import make_axes_locatable
    tidx=np.argsort(np.abs(sv_int[:,top10_idx]).mean(axis=0))[::-1]
    tidx=[top10_idx[i] for i in tidx]
    n_rows=max(1,(len(dep_idx)+1)//2)

    fig=plt.figure(figsize=(10.8,6.6))
    outer=GridSpec(1,2,figure=fig,width_ratios=[1.30,1.85],wspace=0.28,left=0.04,right=0.98,top=0.94,bottom=0.08)
    ax_left=fig.add_subplot(outer[0,0]);ax_bar=ax_left.twiny()
    pbi.plot_importance_beeswarm_panel(ax_left,ax_bar,sv_int[:,tidx],X_int.iloc[:,tidx],
        [raw_display[i] for i in tidx],[raw_display[i] for i in tidx],cmap)
    ax_left.set_title(style["title"],fontsize=9,fontweight="bold",color=ps.NAVY,loc="left",pad=6)
    lp=ax_left.get_position();rp=outer[0,1].get_position(fig)
    cx0=lp.x1+0.008;cw=0.016
    if cx0+cw>rp.x0-0.01:cw=max(0.008,rp.x0-cx0-0.01)
    cax=fig.add_axes([cx0,lp.y0,cw,lp.y1-lp.y0])
    sm=ScalarMappable(cmap=cmap,norm=Normalize(0,1));sm.set_array([])
    cb=fig.colorbar(sm,cax=cax,orientation="vertical")
    cb.outline.set_linewidth(0.4);cb.set_label("Feature value",fontsize=6.8,color=ps.GRAY,labelpad=5)
    cb.set_ticks([0,1]);cb.set_ticklabels(["Low","High"]);cb.ax.tick_params(labelsize=5.8)
    rgs=outer[0,1].subgridspec(n_rows,2,wspace=0.40,hspace=0.48)
    for di,fi in enumerate(dep_idx):
        r,c=di//2,di%2;ax=fig.add_subplot(rgs[r,c])
        xv=X_int.iloc[:,fi].values;sd=sv_int[:,fi];dl=raw_display[fi]
        if proba is not None:cv=np.clip(proba,0,1)
        else:vlo,vhi=np.percentile(xv,[1,99]);cv=np.clip((xv-vlo)/(max(vhi-vlo,1e-6)),0,1)
        pdep.plot_dependence_panel(ax,xv,sd,cv,dl,cmap,style["score"],
            show_cbar_label=(c==1),show_y_label=(c==0))
        div=make_axes_locatable(ax);pcax=div.append_axes("right",size="5%",pad=0.06)
        sm2=ScalarMappable(cmap=cmap,norm=Normalize(0,1));sm2.set_array([])
        pcb=fig.colorbar(sm2,cax=pcax)
        pcb.outline.set_linewidth(0.3);pcb.set_ticks([0,1]);pcb.ax.tick_params(labelsize=4)
        if c==1:pcb.set_label(style["score"],fontsize=4.8,color=ps.GRAY,labelpad=2,rotation=90)
    fig.text(0.74,0.975,"SHAP dependence",fontsize=9.5,fontweight="bold",color=ps.NAVY,ha="center")
    stem=str(OUT/tc["stem"])
    for fmt in["pdf","svg","png"]:
        fig.savefig(f"{stem}.{fmt}",dpi=1200,bbox_inches="tight")
    plt.close(fig)
    contact_images.append(f"{stem}.png")
    style_audit.append({"task":tk,"bar_color":style["bar"],"cmap_low":style["cl"],"cmap_high":style["ch"],"green_leak":"no"})
    print(f"  Done",flush=True)

# Contact sheet
n=len(contact_images)
if n>0:
    fig_cs,axes=plt.subplots(1,n,figsize=(4*n,4))
    if n==1:axes=[axes]
    for ax,img_path in zip(axes,contact_images):
        img=plt.imread(img_path);ax.imshow(img);ax.axis("off")
        ax.set_title(os.path.basename(img_path).replace("fig6","").replace("_shap_formal_v3.png",""),fontsize=8)
    fig_cs.tight_layout()
    fig_cs.savefig(str(OUT/"fig6_shap_formal_v3_contact_sheet.png"),dpi=300,bbox_inches="tight")
    plt.close(fig_cs)

# Save audit
pd.DataFrame(excluded_features).to_csv(AUDIT/"excluded_features_with_reason.csv",index=False)
pd.DataFrame(filtered_summaries).to_csv(AUDIT/"unfiltered_shap_top_features_by_task.csv",index=False)
pd.DataFrame(dep_qc).to_csv(AUDIT/"dependence_feature_qc_table.csv",index=False)
pd.DataFrame(dep_sel).to_csv(AUDIT/"final_selected_dependence_features.csv",index=False)
pd.DataFrame(style_audit).to_csv(AUDIT/"style_audit_table.csv",index=False)

with open(AUDIT/"FORMAL_SHAP_V3_REPORT.md","w")as f:
    f.write("# SHAP Formal v3 Report\n\n")
    f.write("## Phase-proxy exclusion\n")
    for ef in excluded_features:
        f.write(f"- {ef['task']}: {ef['feature']} ({ef['display']}) — {ef['exclusion_reason']}\n")
    f.write("\n## Selected dependence features\n")
    for ds in dep_sel:
        f.write(f"- {ds['task']} P{ds['panel']}: {ds['display']} (n={ds['vn']},ux={ds['ux']})\n")
    f.write("\n## Phase-risk: global multilabel aggregation\n")
    f.write("\nNo frozen models, features, candidates, T1-T5, Pareto, profiles, VC modified.\n")

print(f"\nDone. {OUT}",flush=True)
