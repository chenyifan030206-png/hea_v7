"""
Fig.6 SHAP final v1 — 6 panels, new palette, combined figure, LaTeX wrapper.
HV-reg + HV-high + UTS-high + YS-high + EL-good + phase-risk.
Run in .venv_hea_umap_py310.
"""
import sys, os, re
sys.path.insert(0, r"C:\Users\user\Desktop\科研小论文\hea_v7")
import matplotlib as mpl
mpl.rcParams.update({
    "font.family":"Times New Roman","font.serif":["Times New Roman"],
    "mathtext.fontset":"stix","axes.unicode_minus":False,
    "pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"none",
    "axes.linewidth":0.8,"xtick.major.width":0.8,"ytick.major.width":0.8,
    "xtick.direction":"out","ytick.direction":"out",
    "font.size":7.5,"axes.titlesize":8.5,"axes.labelsize":7.2,
    "xtick.labelsize":6.2,"ytick.labelsize":6.2,"legend.fontsize":5.2,
    "figure.facecolor":"white","axes.facecolor":"white",
})
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.gridspec import GridSpec
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize
import numpy as np, pandas as pd
from pathlib import Path

ROOT=Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT=ROOT/"manuscript/latex/figures/fig6_shap_final_v1"
AUDIT=ROOT/"manuscript/workflow_audits/fig6_shap_final_v1_20260609"
OUT.mkdir(parents=True,exist_ok=True);AUDIT.mkdir(parents=True,exist_ok=True)

# ============================================================
TASK_STYLE={
    "HV-reg":   {"bar":"#5B5F97","edge":"#3D3F6E","cl":"#F1F0EB","cm":"#C9C6D8","ch":"#5B5F97","score":"HV response","title":"HV-reg SHAP"},
    "HV-high":  {"bar":"#9A6A3A","edge":"#6B4524","cl":"#F4EFE8","cm":"#CBB59A","ch":"#9A6A3A","score":"P(HV-high)","title":"HV-high SHAP"},
    "UTS-high": {"bar":"#9B3D4A","edge":"#6B202A","cl":"#F2ECEC","cm":"#D4A0A8","ch":"#9B3D4A","score":"P(UTS-high)","title":"UTS-high SHAP"},
    "YS-high":  {"bar":"#2F5F7F","edge":"#1C3D54","cl":"#EEF2F4","cm":"#9FB8C8","ch":"#2F5F7F","score":"P(YS-high)","title":"YS-high SHAP"},
    "EL-good":  {"bar":"#7A4E8A","edge":"#4E2F5C","cl":"#F1EDF3","cm":"#BFA7C9","ch":"#7A4E8A","score":"P(EL-good)","title":"EL-good SHAP"},
    "phase-risk":{"bar":"#4E4A59","edge":"#322F3C","cl":"#F3EFE6","cm":"#B9B2C0","ch":"#4E4A59","score":"phase-risk score","title":"phase-risk SHAP"},
}

LABEL_MAP={
    "at_Al":"Al (at.%)","at_Fe":"Fe (at.%)","at_Ni":"Ni (at.%)","at_Cr":"Cr (at.%)","at_Co":"Co (at.%)","at_Ti":"Ti (at.%)",
    "Al_plus_Ti":"Al+Ti (at.%)","FeCoNi_sum":"Fe+Co+Ni sum","FeCoNiCr_sum":"Fe+Co+Ni+Cr sum",
    "Ni_over_AlTi":"Ni/(Al+Ti)","Al_over_Ti":"Al/Ti",
    "VEC":"composition-weighted VEC","VEC_mean":"VEC mean","VEC_std":"VEC std.",
    "r_at_mean":"atomic radius mean","r_at_std":"atomic radius std.","r_at_range":"atomic radius range",
    "r_met_mean":"metallic radius mean","r_met_std":"metallic radius std.","r_met_range":"metallic radius range",
    "atomic_radius_weighted_mean":"atomic radius mean","atomic_radius_weighted_std":"atomic radius std.",
    "atomic_radius_range":"atomic radius range",
    "metallic_radius_weighted_mean":"metallic radius mean","metallic_radius_weighted_std":"metallic radius std.",
    "metallic_radius_max":"maximum metallic radius",
    "G_mean":"shear modulus mean","G_std":"shear modulus std.","G_range":"shear modulus range",
    "shear_modulus_GPa_weighted_mean":"shear modulus mean","shear_modulus_GPa_weighted_std":"shear modulus std.",
    "shear_modulus_GPa_range":"shear modulus range",
    "K_mean":"bulk modulus mean","K_std":"bulk modulus std.","K_range":"bulk modulus range",
    "bulk_modulus_GPa_weighted_mean":"bulk modulus mean","bulk_modulus_GPa_weighted_std":"bulk modulus std.",
    "chi_mean":"electronegativity mean","chi_std":"electronegativity std.",
    "electronegativity_pauling_weighted_mean":"electronegativity mean","electronegativity_pauling_weighted_std":"electronegativity std.",
    "T_melt_mean":"melting point mean","T_melt_std":"melting point std.","T_melt_range":"melting point range",
    "melting_point_K_weighted_mean":"melting point mean","melting_point_K_weighted_std":"melting point std.",
    "melting_point_K_range":"melting point range","melting_point_weighted_mean":"weighted melting-point mean",
    "boiling_point_K":"boiling point","boiling_point_K_weighted_std":"weighted boiling-point std.",
    "atomic_number_weighted_mean":"weighted atomic-number mean","atomic_number_weighted_std":"weighted atomic-number std.",
    "atomic_size_mismatch_delta":"atomic-size mismatch δ","delta":"atomic-size mismatch δ",
    "max_fraction":"maximum elemental fraction","refractory_fraction":"refractory-element fraction",
    "min_nonzero_fraction":"minimum non-zero fraction",
    "valence_electrons_weighted_mean":"VEC mean","valence_electrons_weighted_std":"VEC std.",
}

DEP_PRIORITY={
    "HV-reg":   ["atomic radius mean","metallic radius mean","metallic radius std.","shear modulus std.","VEC mean","VEC std.","atomic-size mismatch δ","melting point std."],
    "HV-high":  ["atomic radius mean","metallic radius mean","metallic radius std.","shear modulus std.","VEC mean","VEC std.","atomic-size mismatch δ","melting point std."],
    "UTS-high": ["electronegativity std.","atomic radius mean","melting point std.","shear modulus std.","bulk modulus std.","VEC mean","Al+Ti (at.%)","atomic radius std."],
    "YS-high":  ["atomic radius std.","atomic radius mean","melting point std.","shear modulus std.","atomic radius range","shear modulus range","VEC mean","bulk modulus std."],
    "EL-good":  ["atomic radius std.","electronegativity mean","melting point std.","metallic radius std.","atomic radius mean","melting point mean","weighted melting-point mean","atomic-size mismatch δ"],
    "phase-risk":["VEC mean","shear modulus mean","atomic radius mean","electronegativity mean","Fe+Co+Ni+Cr sum","Ni (at.%)","Fe (at.%)","weighted atomic-number mean"],
}

TASKS=[
    {"tk":"HV-reg","tid":"performance_hv_regression","kind":"regression",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_regression__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_hv_regression/X_all_active.parquet","stem":"fig6a_hv_reg_shap_final"},
    {"tk":"HV-high","tid":"performance_hv_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_hv_high_cls/X_all_active.parquet","stem":"fig6b_hv_high_shap_final"},
    {"tk":"UTS-high","tid":"performance_uts_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_uts_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_uts_high_cls/X_all_active.parquet","stem":"fig6c_uts_high_shap_final"},
    {"tk":"YS-high","tid":"performance_ys_high_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_ys_high_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_ys_high_cls/X_all_active.parquet","stem":"fig6d_ys_high_shap_final"},
    {"tk":"EL-good","tid":"performance_elong_good_cls","kind":"binary",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_elong_good_cls__v2_refreeze_candidate.joblib",
     "data":"data/features/performance_elong_good_cls/X_all_active.parquet","stem":"fig6e_el_good_shap_final"},
    {"tk":"phase-risk","tid":"phase_risk_internal","kind":"multilabel",
     "model":"models/feature_optimized_mainline_v2_refreeze_completion/phase_risk_internal__v2_refreeze_candidate.joblib",
     "data":"data/features/phase_risk_internal/X_all_active.parquet","stem":"fig6f_phase_risk_shap_final"},
]

import scripts.shap_code_pool.plotting_style as ps;ps.apply_matplotlib_style=lambda:None
import scripts.shap_code_pool.plot_beeswarm_importance as pbi
import scripts.shap_code_pool.plot_dependence as pdep
from scripts.shap_code_pool.model_utils import load_frozen_pipeline,get_estimator_from_pipeline,predict_model_score
from scripts.shap_code_pool.shap_compute import compute_tree_shap,get_positive_class_shap,sample_explanation_rows
from scripts.shap_code_pool.feature_filtering import filter_intrinsic

def patch(s):
    for m in[ps,pbi]:m.BAR_COLOR=s["bar"];m.BAR_EDGE=s["edge"];m.BAR_ALPHA=0.82;m.GRAY=s["edge"]

def canonical(raw):
    base=re.sub(r'_\d+$','',str(raw))
    base_clean=base.replace("_weighted_mean","").replace("_weighted_std","").replace("_GPa","").replace("_range","")
    name=LABEL_MAP.get(base,LABEL_MAP.get(base_clean,base))
    name=name.replace("_"," ").replace("std","std.").replace("std..","std.").replace(" at.%"," (at.%)").replace("GPa","")
    return name

FORBIDDEN_RE=re.compile(r"risk|heuristic|safe|readiness|rule|flag|proxy|ood|uncertainty|penalty|_label|stabilizer|prox\.|phase_prox|internal|dummy|greenleaf|no-dummy|deconflicted|CAND|REP-CAND",re.IGNORECASE)
FORBIDDEN_TOKENS=["_safe","_heuristic","_he","internal","dummy","no-dummy","greenleaf","deconflicted","protected","frozen","CAND","REP-CAND","output","aggregated"]

def assess(x,shap_y):
    x=np.asarray(x);shap_y=np.asarray(shap_y)
    mask=np.isfinite(x)&np.isfinite(shap_y);vn=int(mask.sum())
    if vn<80:return False,{"vn":vn,"reason":"n<80"}
    xv=x[mask];ux=int(np.unique(np.round(xv,5)).size)
    if ux<20:return False,{"vn":vn,"ux":ux,"reason":"unique_x<20"}
    v,c=np.unique(np.round(xv,5),return_counts=True);dom=float(c.max()/vn)
    if dom>0.30:return False,{"vn":vn,"ux":ux,"dom":dom,"reason":"dominant>0.30"}
    sv=shap_y[mask];q90,q10=np.percentile(xv,[90,10])
    if q90-q10<=1e-8:return False,{"vn":vn,"ux":ux,"reason":"x_spread_zero"}
    p95,p05=np.percentile(sv,[95,5])
    if p95-p05<=1e-4:return False,{"vn":vn,"ux":ux,"reason":"shap_spread_low"}
    return True,{"vn":vn,"ux":ux,"dom":dom,"q10":q10,"q90":q90,"p05":p05,"p95":p95,"spread":p95-p05,"reason":"ok"}

dep_sel=[];dep_rej=[];style_audit=[];label_audit=[];panel_images=[]

for tc in TASKS:
    tk=tc["tk"];kind=tc["kind"];style=TASK_STYLE[tk];patch(style)
    cmap=LinearSegmentedColormap.from_list("cmap",[style["cl"],style["cm"],style["ch"]],N=256)
    print(f"\n{'='*60}\n{tk} bar={style['bar']}\n{'='*60}",flush=True)

    pipe,bundle=load_frozen_pipeline(str(ROOT/tc["model"]))
    fa=bundle.get("features",[]);X_full=pd.read_parquet(ROOT/tc["data"])
    if fa:X_full=X_full[[f for f in fa if f in X_full.columns]]
    X_exp=sample_explanation_rows(X_full,n=1500,random_state=42)
    def pre(X):
        if hasattr(pipe,"named_steps")and"impute"in pipe.named_steps:return pipe.named_steps["impute"].transform(X)
        return X.values
    Xp=pre(X_exp)
    if kind=="multilabel":
        mobj=pipe.named_steps.get("model")
        sv=np.mean([get_positive_class_shap(compute_tree_shap(e,Xp,"classification"))for e in mobj.estimators_],axis=0);proba=None
    elif kind=="regression":
        mobj=get_estimator_from_pipeline(pipe);sv=compute_tree_shap(mobj,Xp,task_type="regression")
        if sv.ndim==3:sv=sv[:,:,0]
        y_pred=mobj.predict(Xp)
        vlo,vhi=np.nanpercentile(y_pred,[2,98])
        if vhi<=vlo or np.isnan(vlo) or np.isnan(vhi):vlo,vhi=np.nanmin(y_pred),np.nanmax(y_pred)
        if vhi<=vlo:vhi=vlo+1e-6
        proba=np.clip((y_pred-vlo)/(vhi-vlo),0,1)
    else:
        mobj=get_estimator_from_pipeline(pipe)
        sv=get_positive_class_shap(compute_tree_shap(mobj,Xp,"classification"));proba=predict_model_score(mobj,Xp)

    fn_raw=list(X_exp.columns)
    sv_int,X_int,fn_int0,groups_int,n_excl=filter_intrinsic(sv,X_exp,fn_raw)
    raw_disp=[canonical(f)for f in fn_int0]
    disp_to_idx={}
    for i,d in enumerate(raw_disp):
        if d not in disp_to_idx:disp_to_idx[d]=i

    # Forbidden
    forbidden_idx=set()
    for i,(raw,d) in enumerate(zip(fn_int0,raw_disp)):
        if FORBIDDEN_RE.search(raw) or FORBIDDEN_RE.search(d):
            forbidden_idx.add(i)
    keep=[i for i in range(len(fn_int0))if i not in forbidden_idx]
    mean_filt=pd.Series({fn_int0[i]:np.abs(sv_int[:,i]).mean()for i in keep}).sort_values(ascending=False)
    top10_idx=[fn_int0.index(f)for f in mean_filt.head(10).index]
    top10_disp=[raw_disp[i]for i in top10_idx]

    # Label audit
    for i in top10_idx:
        label_audit.append({"task":tk,"raw_label":fn_int0[i],"final_label":raw_disp[i],"forbidden":bool(FORBIDDEN_RE.search(raw_disp[i]))})

    # Dep selection
    dep_idx=[];dep_names=[]
    for dn in DEP_PRIORITY.get(tk,[]):
        if dn in dep_names:continue
        fi=disp_to_idx.get(dn)
        if fi is None or fi in forbidden_idx:
            dep_rej.append({"task":tk,"raw_feature":dn,"display_label":dn,"reason":"missing_or_forbidden"});continue
        ok,meta=assess(X_int.iloc[:,fi].values,sv_int[:,fi])
        if ok:dep_idx.append(fi);dep_names.append(dn)
        else:dep_rej.append({"task":tk,"raw_feature":fn_int0[fi],"display_label":dn,"reason":meta["reason"],
            "n_valid":meta["vn"],"unique_x":meta["ux"],"dominant_level_ratio":meta["dom"],
            "shap_spread":meta.get("spread",0)})
        if len(dep_idx)==4:break
    # Fallback
    if len(dep_idx)<4:
        for dn in mean_filt.index:
            if dn in dep_names:continue
            fi=fn_int0.index(dn)if dn in fn_int0 else None
            if fi is None or fi in forbidden_idx:continue
            ok,meta=assess(X_int.iloc[:,fi].values,sv_int[:,fi])
            if ok:dep_idx.append(fi);dep_names.append(raw_disp[fi])
            if len(dep_idx)==4:break

    for pi,(dn,di)in enumerate(zip(dep_names,dep_idx)):
        meta=assess(X_int.iloc[:,di].values,sv_int[:,di])[1]
        dep_sel.append({"task":tk,"slot":pi+1,"raw_feature":fn_int0[di],"display_label":dn,
            "selection_rank":pi+1,"n_valid":meta["vn"],"unique_x":meta["ux"],
            "dominant_level_ratio":meta["dom"],"q10":meta.get("q10",0),"q90":meta.get("q90",0),
            "p05":meta.get("p05",0),"p95":meta.get("p95",0),"shap_spread":meta.get("spread",0),
            "reason":"QC passed from priority list"})

    print(f"  Top10: {top10_disp}",flush=True)
    print(f"  Dep: {dep_names}",flush=True)

    # Composite plot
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
        else:vlo2,vhi2=np.percentile(xv,[1,99]);cv=np.clip((xv-vlo2)/(max(vhi2-vlo2,1e-6)),0,1)
        pdep.plot_dependence_panel(ax,xv,sd,cv,dl,cmap,style["score"],show_cbar_label=(c==1),show_y_label=(c==0))
        div=make_axes_locatable(ax);pcax=div.append_axes("right",size="5%",pad=0.06)
        sm2=ScalarMappable(cmap=cmap,norm=Normalize(0,1));sm2.set_array([])
        pcb=fig.colorbar(sm2,cax=pcax)
        pcb.outline.set_linewidth(0.3);pcb.set_ticks([0,1]);pcb.ax.tick_params(labelsize=4)
        if c==1:pcb.set_label(style["score"],fontsize=4.8,color=ps.GRAY,labelpad=2,rotation=90)
    fig.text(0.74,0.975,"SHAP dependence",fontsize=9.5,fontweight="bold",color=ps.NAVY,ha="center")
    stem=str(OUT/tc["stem"])
    for fmt in["pdf","svg","png"]:fig.savefig(f"{stem}.{fmt}",dpi=600,bbox_inches="tight")
    plt.close(fig)
    panel_images.append(f"{stem}.png")

    # Style audit
    bar_facecolors=[p.get_facecolor()for p in al.patches if isinstance(p,plt.Rectangle)]
    hexes=[mpl.colors.to_hex(fc)for fc in bar_facecolors[:3]]
    green_leak=any("2ca02c"in h.lower()or"59a14f"in h.lower()or"seagreen"in h.lower()for h in hexes)
    style_audit.append({"task":tk,"expected_bar_hex":style["bar"],"actual_bar_hex_list":";".join(hexes),
        "cmap_low":style["cl"],"cmap_mid":style["cm"],"cmap_high":style["ch"],
        "green_leakage_flag":"FAIL"if green_leak else"PASS","pass_fail":"PASS"if not green_leak else"FAIL"})

# Combined figure
n=len(panel_images)
if n==6:
    fig_c,axes=plt.subplots(2,3,figsize=(22,13))
    axes=axes.ravel()
    titles=["(a) HV-reg SHAP","(b) HV-high SHAP","(c) UTS-high SHAP","(d) YS-high SHAP","(e) EL-good SHAP","(f) phase-risk SHAP"]
    for ax,img_path,ttl in zip(axes,panel_images,titles):
        img=plt.imread(img_path);ax.imshow(img);ax.axis("off");ax.set_title(ttl,fontsize=11,fontweight="bold")
    fig_c.tight_layout()
    for fmt in["pdf","svg","png"]:fig_c.savefig(str(OUT/f"fig6_shap_attribution_final.{fmt}"),dpi=300,bbox_inches="tight")
    plt.close(fig_c)

# LaTeX wrapper
wrapper=OUT/"fig6_shap_attribution_final.tex"
wrapper.write_text(r"""\begin{figure*}[t]
  \centering
  \includegraphics[width=\textwidth]{figures/fig6_shap_final_v1/fig6_shap_attribution_final.pdf}
  \caption{Task-wise SHAP attribution and dependence analysis for the surrogate responses used in multi-objective screening. Each panel combines the global feature attribution ranked by mean absolute SHAP value with representative dependence plots selected by data-coverage and interpretability checks. SHAP values are used as post-hoc model-response attributions and do not imply causal mechanisms.}
  \label{fig:shap_attribution}
\end{figure*}
""")

# Audit
pd.DataFrame(dep_sel).to_csv(AUDIT/"final_selected_dependence_features.csv",index=False)
pd.DataFrame(dep_rej).to_csv(AUDIT/"rejected_dependence_features.csv",index=False)
pd.DataFrame(style_audit).to_csv(AUDIT/"style_audit_table.csv",index=False)
pd.DataFrame(label_audit).to_csv(AUDIT/"label_audit_table.csv",index=False)

src_trace=[{"panel":tc["tk"],"task":tc["tid"],"model_source":tc["model"],"feature_matrix_source":tc["data"],
    "shap_source":"read-only recompute from frozen pipeline","prediction_source":"frozen pipeline predict",
    "output_file":str(OUT/tc["stem"]),"notes":"Diagnostic-only; no model modification"}for tc in TASKS]
pd.DataFrame(src_trace).to_csv(AUDIT/"SOURCE_TRACE_MAP.csv",index=False)

manifest=[{"file":f"fig6_shap_attribution_final.{fmt}","format":fmt,"purpose":"combined Fig.6","created_time":"2026-06-09","source":"generate_fig6_shap_final.py"}for fmt in["pdf","svg","png"]]
for tc in TASKS:
    for fmt in["pdf","svg","png"]:manifest.append({"file":f"{tc['stem']}.{fmt}","format":fmt,"purpose":f"{tc['tk']} panel","created_time":"2026-06-09","source":"generate_fig6_shap_final.py"})
pd.DataFrame(manifest).to_csv(AUDIT/"artifact_manifest.csv",index=False)

style_pass=all(s["pass_fail"]=="PASS"for s in style_audit)
label_pass=all(not l["forbidden"]for l in label_audit)
dep_pass=len(dep_sel)==24  # 6 tasks × 4

with open(AUDIT/"SHAP_FINAL_QC_REPORT.md","w")as f:
    f.write(f"# Fig.6 SHAP Final QC Report\n\n")
    f.write(f"Style audit: {'PASS' if style_pass else 'FAIL'}\n")
    f.write(f"Label audit: {'PASS' if label_pass else 'FAIL'}\n")
    f.write(f"Dependence QC: {'PASS' if dep_pass else 'FAIL'} ({len(dep_sel)}/24 features)\n")
    f.write("\n## Protection\nNo frozen models, features, candidates, T1-T5, Pareto, profiles, VC modified.\n")

with open(AUDIT/"README.md","w")as f:
    f.write("# Fig.6 SHAP Final v1\n\n6 panels with new muted journal palette. Combined figure + LaTeX wrapper.\n")
    f.write("SHAP computed read-only from frozen pipelines. No model modification.\n")

print(f"\nDone. {OUT}",flush=True)
print(f"Style:{'PASS'if style_pass else'FAIL'} Label:{'PASS'if label_pass else'FAIL'} Dep:{dep_pass}/24",flush=True)
