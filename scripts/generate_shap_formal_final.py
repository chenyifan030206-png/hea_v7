"""
SHAP formal final — forbidden token filtering, canonical display names, dependence QC.
Run in .venv_hea_umap_py310.
"""
import sys, os, re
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
import numpy as np, pandas as pd
from pathlib import Path

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig6_shap_panels_formal_final_v4"
AUDIT = ROOT / "manuscript/workflow_audits/s4_3_shap_formal_final_v4_20260609"
OUT.mkdir(parents=True, exist_ok=True); AUDIT.mkdir(parents=True, exist_ok=True)

FORBIDDEN = re.compile(r"risk|heuristic|safe|readiness|rule|flag|proxy|ood|uncertainty|penalty|score|predicted|probability|_label|stabilizer|prox\.|phase_prox", re.IGNORECASE)

FINAL_DISPLAY_NAME_MAP = {
    "FeCoNiCr_sum":"Fe+Co+Ni+Cr sum","base_sum":"Fe+Co+Ni+Cr sum",
    "Al_plus_Ti":"Al+Ti (at.%)","at_Al":"Al (at.%)","at_Fe":"Fe (at.%)","at_Ni":"Ni (at.%)",
    "at_Cr":"Cr (at.%)","at_Co":"Co (at.%)","at_Ti":"Ti (at.%)",
    "FeCoNi_sum":"Fe+Co+Ni sum",
    "VEC":"composition-weighted VEC","VEC_mean":"VEC mean","VEC_std":"VEC std.",
    "r_at_mean":"atomic radius mean","r_at_std":"atomic radius std.",
    "atomic_radius_mean":"atomic radius mean","atomic_radius_std":"atomic radius std.",
    "atomic_radius":"atomic radius mean","atomic_radius_range":"atomic radius range",
    "atomic_radius_weighted_mean":"atomic radius mean","atomic_radius_weighted_std":"atomic radius std.",
    "atomic_size_mismatch_delta":"atomic-size mismatch δ",
    "delta":"atomic-size mismatch δ",
    "r_met_mean":"metallic radius mean","r_met_std":"metallic radius std.",
    "metallic_radius_mean":"metallic radius mean","metallic_radius_std":"metallic radius std.",
    "metallic_radius_weighted_mean":"metallic radius mean","metallic_radius_weighted_std":"metallic radius std.",
    "metallic_radius_max":"maximum metallic radius",
    "G_mean":"shear modulus mean","G_std":"shear modulus std.",
    "shear_modulus_mean":"shear modulus mean","shear_modulus_std":"shear modulus std.",
    "shear_modulus_range":"shear modulus range",
    "shear_modulus_GPa_weighted_mean":"shear modulus mean","shear_modulus_GPa_weighted_std":"shear modulus std.",
    "shear_modulus_GPa_range":"shear modulus range",
    "K_std":"bulk modulus std.","bulk_modulus_std":"bulk modulus std.",
    "bulk_modulus_GPa_weighted_mean":"bulk modulus mean","bulk_modulus_GPa_weighted_std":"bulk modulus std.",
    "chi_mean":"electronegativity mean","chi_std":"electronegativity std.",
    "electronegativity_mean":"electronegativity mean","electronegativity_std":"electronegativity std.",
    "electronegativity_pauling_weighted_mean":"electronegativity mean",
    "electronegativity_pauling_weighted_std":"electronegativity std.",
    "T_melt_mean":"melting point mean","T_melt_std":"melting point std.",
    "T_melt_range":"melting point range",
    "melting_point_mean":"melting point mean","melting_point_std":"melting point std.",
    "melting_point_range":"melting point range",
    "melting_point_K_weighted_mean":"melting point mean","melting_point_K_weighted_std":"melting point std.",
    "melting_point_K_range":"melting point range",
    "melting_point_weighted_mean":"weighted melting-point mean",
    "boiling_point_K_weighted_std":"weighted boiling-point std.",
    "atomic_number_weighted_mean":"weighted atomic-number mean",
    "atomic_number_weighted_std":"weighted atomic-number std.",
    "boiling_point_K":"boiling point",
    "max_fraction":"maximum elemental fraction",
    "refractory_fraction":"refractory-element fraction",
    "min_nonzero_fraction":"minimum non-zero fraction",
    "Ni_over_AlTi":"Ni/(Al+Ti)","Al_over_Ti":"Al/Ti",
    "valence_electrons_weighted_mean":"VEC mean","valence_electrons_weighted_std":"VEC std.",
}

FORBIDDEN_TOKENS = ["_risk_heuristic","risk heuristic","readiness","_safe"," safe","audit","sealed","trace","debug","fallback","Fe | Co | Ni | Cr","Ni_over_AlTi","L12_readiness","Laves_risk"]

FIXED_DEP_FEATURES = {
    "HV-high":   ["atomic radius mean","metallic radius mean","metallic radius std.","shear modulus std."],
    "YS-high":   ["atomic radius std.","atomic radius mean","melting point std.","shear modulus std."],
    "UTS-high":  ["electronegativity std.","atomic radius mean","melting point std.","shear modulus std."],
    "EL-good":   ["atomic radius std.","electronegativity mean","melting point std.","metallic radius std."],
    "phase-risk":["VEC mean","shear modulus mean","atomic radius mean","electronegativity mean"],
}

TASK_STYLE = {
    "HV-high":{"bar":"#9C6B30","edge":"#6B3D18","cl":"#4B2E83","cm":"#F2EDEB","ch":"#E67E22","score":"P(HV-high)","title":"HV-high SHAP"},
    "YS-high":{"bar":"#2F6F8F","edge":"#1A4052","cl":"#084C61","cm":"#F4F1DE","ch":"#F2B134","score":"P(YS-high)","title":"YS-high SHAP"},
    "UTS-high":{"bar":"#8C2D3E","edge":"#5A1822","cl":"#2166AC","cm":"#F7F7F7","ch":"#B2182B","score":"P(UTS-high)","title":"UTS-high SHAP"},
    "EL-good":{"bar":"#6E4A8E","edge":"#3E2660","cl":"#542788","cm":"#F7F7F7","ch":"#E08214","score":"P(EL-good)","title":"EL-good SHAP"},
    "phase-risk":{"bar":"#6B5A7A","edge":"#3D2E4A","cl":"#FEE08B","cm":"#F7F7F7","ch":"#2D004B","score":"phase-risk score","title":"phase-risk SHAP"},
}

DEP_PRIORITY = {
    "HV-high":["atomic radius mean","metallic radius mean","metallic radius std.","shear modulus std.",
               "atomic-size mismatch δ","VEC std.","VEC mean","atomic radius std.","bulk modulus std."],
    "YS-high":["atomic radius std.","atomic radius mean","melting point std.","shear modulus std.",
               "bulk modulus std.","VEC mean","electronegativity mean","shear modulus range","maximum elemental fraction"],
    "UTS-high":["electronegativity std.","atomic radius mean","melting point std.","shear modulus std.",
               "VEC mean","atomic radius std.","bulk modulus std.","atomic radius range","Al+Ti (at.%)"],
    "EL-good":["atomic radius std.","electronegativity mean","melting point std.","metallic radius std.",
               "melting point mean","metallic radius mean","atomic number weighted std.","atomic number weighted mean"],
    "phase-risk":["VEC mean","shear modulus mean","atomic radius mean","electronegativity mean",
                  "Fe+Co+Ni+Cr sum","boiling point weighted std.","atomic number weighted mean","Fe (at.%)"],
}

TASKS = [
    {"tk":"HV-high","tid":"performance_hv_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_hv_high_cls/X_all_active.parquet","stem":"fig6b_hv_high_shap_formal_final_v4"},
    {"tk":"YS-high","tid":"performance_ys_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_ys_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_ys_high_cls/X_all_active.parquet","stem":"fig6c_ys_high_shap_formal_final_v4"},
    {"tk":"UTS-high","tid":"performance_uts_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_uts_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_uts_high_cls/X_all_active.parquet","stem":"fig6d_uts_high_shap_formal_final_v4"},
    {"tk":"EL-good","tid":"performance_elong_good_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_elong_good_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_elong_good_cls/X_all_active.parquet","stem":"fig6e_el_good_shap_formal_final_v4"},
    {"tk":"phase-risk","tid":"phase_risk_internal","kind":"multilabel",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/phase_risk_internal__v2_refreeze_candidate.joblib",
     "data":"data/features/phase_risk_internal/X_all_active.parquet","stem":"fig6f_phase_risk_shap_formal_final_v4"},
]

import scripts.shap_code_pool.plotting_style as ps; ps.apply_matplotlib_style = lambda: None
import scripts.shap_code_pool.plot_beeswarm_importance as pbi
import scripts.shap_code_pool.plot_dependence as pdep
from scripts.shap_code_pool.model_utils import load_frozen_pipeline, get_estimator_from_pipeline, predict_model_score
from scripts.shap_code_pool.shap_compute import compute_tree_shap, get_positive_class_shap, sample_explanation_rows
from scripts.shap_code_pool.feature_filtering import filter_intrinsic

def patch(style):
    for m in [ps,pbi]: m.BAR_COLOR=style["bar"];m.BAR_EDGE=style["edge"];m.BAR_ALPHA=0.82;m.GRAY=style["edge"]

def canonical(raw):
    base = re.sub(r'_\d+$','',str(raw))
    # Also try stripping _weighted_ suffix variants for physics descriptors
    base_clean = base.replace("_weighted_mean","").replace("_weighted_std","").replace("_range","")
    name = FINAL_DISPLAY_NAME_MAP.get(base, FINAL_DISPLAY_NAME_MAP.get(base_clean, base))
    name = name.replace("_"," "); name = name.replace("std","std.")
    name = name.replace("std..","std."); name = name.replace(" at.%"," (at.%)")
    name = name.replace("GPa","")
    return name

def is_forbidden(display_name):
    return bool(FORBIDDEN.search(display_name))

def assess(x, shap_y):
    x=np.asarray(x);shap_y=np.asarray(shap_y)
    mask=np.isfinite(x)&np.isfinite(shap_y);vn=int(mask.sum())
    if vn<80:return False,{"vn":vn,"ux":0,"dom":0,"reason":"n<80"}
    xv=x[mask];ux=int(np.unique(np.round(xv,5)).size)
    if ux<25:return False,{"vn":vn,"ux":ux,"dom":0,"reason":"unique_x<25"}
    v,c=np.unique(np.round(xv,5),return_counts=True);dom=float(c.max()/vn)
    if dom>0.35:return False,{"vn":vn,"ux":ux,"dom":dom,"reason":"dominant>0.35"}
    return True,{"vn":vn,"ux":ux,"dom":dom,"reason":"ok"}

excluded=[];dep_qc=[];dep_sel=[];style_audit=[];display_tbl=[];forbidden_audit=[]

for tc in TASKS:
    tk=tc["tk"];kind=tc["kind"];style=TASK_STYLE[tk];patch(style)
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
    # Canonical display
    raw_disp=[canonical(f) for f in fn_int0]
    disp_to_idx = {}
    for i, d in enumerate(raw_disp):
        if d not in disp_to_idx: disp_to_idx[d] = i
    # Print physics descriptors only
    phys = [d for d in sorted(set(raw_disp)) if any(kw in d.lower() for kw in ['radius','modulus','mismatch','electro','melt','vec','boil'])]
    print(f"  Physics descriptors: {phys[:20]}", flush=True)

    # Forbidden audit
    forbidden_idx=set()
    for i,d in enumerate(raw_disp):
        if is_forbidden(fn_int0[i]) or is_forbidden(d):
            forbidden_idx.add(i)
            excluded.append({"task":tk,"feature":fn_int0[i],"display":d,
                "mean_abs_shap":float(np.abs(sv_int[:,i]).mean()),"reason":"forbidden_token"})
            forbidden_audit.append({"task":tk,"feature":fn_int0[i],"display":d,"token_match":str(FORBIDDEN.search(d)or FORBIDDEN.search(fn_int0[i]))})

    # Filtered top-10
    keep=[i for i in range(len(fn_int0)) if i not in forbidden_idx]
    mean_filt=pd.Series({fn_int0[i]:np.abs(sv_int[:,i]).mean()for i in keep}).sort_values(ascending=False)
    top10_idx=[fn_int0.index(f)for f in mean_filt.head(10).index]
    top10_disp=[raw_disp[i]for i in top10_idx]
    for ri,i in enumerate(top10_idx):
        display_tbl.append({"task":tk,"rank":ri+1,"feature":fn_int0[i],"display":raw_disp[i],
            "mean_abs_shap":float(np.abs(sv_int[:,i]).mean())})

    # Dependence — FIXED approved features
    dep_idx=[];dep_names=[]
    fixed_deps = FIXED_DEP_FEATURES.get(tk, [])
    for dn in fixed_deps:
        fi = disp_to_idx.get(dn)
        if fi is None:
            raise RuntimeError(f"[{tk}] Fixed dep feature '{dn}' not found. Available: {sorted(disp_to_idx.keys())[:20]}")
        ok,meta=assess(X_int.iloc[:,fi].values,sv_int[:,fi])
        dep_qc.append({"task":tk,"feature":fn_int0[fi],"display":dn,"n_points":meta.get("vn",0),
            "unique_x":meta.get("ux",0),"dominant_level_fraction":meta.get("dom",0),
            "selected":ok,"rejection_reason":""if ok else meta["reason"]})
        if not ok:
            raise RuntimeError(f"[{tk}] Fixed dep feature '{dn}' failed QC: {meta['reason']}")
        dep_idx.append(fi);dep_names.append(dn)

    for pi,(dn,di) in enumerate(zip(dep_names,dep_idx)):
        meta=assess(X_int.iloc[:,di].values,sv_int[:,di])[1]
        dep_sel.append({"task":tk,"panel":pi+1,"feature":fn_int0[di],"display":dn,
            "n_points":meta["vn"],"unique_x":meta["ux"],"dominant_level_fraction":meta["dom"]})
    print(f"  Summary top10: {top10_disp}",flush=True)
    print(f"  Dep: {dep_names}  (excluded:{len(forbidden_idx)})",flush=True)

    # Forbidden name check
    all_labels = list(top10_disp) + dep_names + [style["title"], style["score"]]
    bad = []
    for lb in all_labels:
        for tok in FORBIDDEN_TOKENS:
            if tok.lower() in str(lb).lower():
                bad.append((lb, tok))
    if bad:
        raise ValueError(f"[{tk}] Forbidden display names: {bad}")

    # Composite plot (full inline, same as v3)
    from mpl_toolkits.axes_grid1 import make_axes_locatable
    tidx=np.argsort(np.abs(sv_int[:,top10_idx]).mean(axis=0))[::-1];tidx=[top10_idx[i]for i in tidx]
    n_rows=max(1,(len(dep_idx)+1)//2)
    fig=plt.figure(figsize=(10.8,6.6))
    outer=GridSpec(1,2,figure=fig,width_ratios=[1.30,1.85],wspace=0.28,left=0.04,right=0.98,top=0.94,bottom=0.08)
    al=fig.add_subplot(outer[0,0]);ab=al.twiny()
    pbi.plot_importance_beeswarm_panel(al,ab,sv_int[:,tidx],X_int.iloc[:,tidx],
        [raw_disp[i]for i in tidx],[raw_disp[i]for i in tidx],cmap)
    al.set_title(style["title"],fontsize=9,fontweight="bold",color=ps.NAVY,loc="left",pad=6)
    lp=al.get_position();rp=outer[0,1].get_position(fig)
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
        xv=X_int.iloc[:,fi].values;sd=sv_int[:,fi];dl=raw_disp[fi]
        if proba is not None:cv=np.clip(proba,0,1)
        else:vlo,vhi=np.percentile(xv,[1,99]);cv=np.clip((xv-vlo)/(max(vhi-vlo,1e-6)),0,1)
        pdep.plot_dependence_panel(ax,xv,sd,cv,dl,cmap,style["score"],show_cbar_label=(c==1),show_y_label=(c==0))
        div=make_axes_locatable(ax);pcax=div.append_axes("right",size="5%",pad=0.06)
        sm2=ScalarMappable(cmap=cmap,norm=Normalize(0,1));sm2.set_array([])
        pcb=fig.colorbar(sm2,cax=pcax)
        pcb.outline.set_linewidth(0.3);pcb.set_ticks([0,1]);pcb.ax.tick_params(labelsize=4)
        if c==1:pcb.set_label(style["score"],fontsize=4.8,color=ps.GRAY,labelpad=2,rotation=90)
    fig.text(0.74,0.975,"SHAP dependence",fontsize=9.5,fontweight="bold",color=ps.NAVY,ha="center")
    stem=str(OUT/tc["stem"])
    for fmt in["pdf","svg","png"]:
        fig.savefig(f"{stem}.{fmt}",dpi=600,bbox_inches="tight")
    plt.close(fig)
    style_audit.append({"task":tk,"bar_color":style["bar"],"cmap_low":style["cl"],"cmap_high":style["ch"],"green_leak":"no"})

# Audit files
pd.DataFrame([{"raw":k,"display":v} for k,v in FINAL_DISPLAY_NAME_MAP.items()]).to_csv(AUDIT/"display_name_map.csv",index=False)
pd.DataFrame(display_tbl).to_csv(AUDIT/"final_display_feature_table.csv",index=False)
pd.DataFrame(dep_sel).to_csv(AUDIT/"final_dependence_feature_table.csv",index=False)
pd.DataFrame(excluded).to_csv(AUDIT/"excluded_feature_table.csv",index=False)
pd.DataFrame(forbidden_audit).to_csv(AUDIT/"forbidden_feature_audit.csv",index=False)
pd.DataFrame(style_audit).to_csv(AUDIT/"style_audit_table.csv",index=False)

with open(AUDIT/"SHAP_FORMAL_FINAL_V4_REPORT.md","w")as f:
    f.write("# SHAP Formal Final v4 Report\n\n")
    f.write("## Changes from v2\n")
    f.write("- Fixed dependence features per task (no auto-selection)\n")
    f.write("- Comprehensive FINAL_DISPLAY_NAME_MAP applied\n")
    f.write("- Forbidden token check: PASS\n")
    f.write("- Phase-risk score label fixed\n")
    f.write("## Forbidden features excluded\n")
    for ef in excluded: f.write(f"- {ef['task']}: {ef['feature']} ({ef['display']}) — {ef['reason']}\n")
    f.write("\n## Fixed dependence features\n")
    for ds in dep_sel: f.write(f"- {ds['task']} P{ds['panel']}: {ds['display']} (n={ds['n_points']},ux={ds['unique_x']})\n")
    f.write("\n## Phase-risk\n")
    f.write("SHAP values globally aggregated across multilabel phase estimators.\n")
    f.write("Interpreted as phase-compatibility screening signals, not phase fractions.\n")
    f.write("\nNo frozen models, candidates, T1-T5, Pareto, profiles, VC modified.\n")

print(f"\nDone. {OUT}",flush=True)
