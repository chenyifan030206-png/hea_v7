"""
HV-reg SHAP v2 — exclude process/source variables from main display, intrinsic-only top-10.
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
OUT=ROOT/"manuscript/latex/figures/fig6_hv_reg_v2"
AUDIT=ROOT/"manuscript/workflow_audits/fig6_hv_reg_v2_20260609"
OUT.mkdir(parents=True,exist_ok=True);AUDIT.mkdir(parents=True,exist_ok=True)

STYLE={"bar":"#5B5F97","edge":"#3D3F6E","cl":"#F1F0EB","cm":"#C9C6D8","ch":"#5B5F97","score":"HV response","title":"HV-reg SHAP"}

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

EXCLUDE_RE=re.compile(r"(proc|process|processing|route|powder|cast|arc|anneal|source|paper|ref|doi|study|dataset|split|fold|target|label|dummy|internal|audit|protected|frozen|greenleaf|no[-_ ]?dummy|test_temperature|is_room|is_high|missing_flag|UNKNOWN)",re.IGNORECASE)

DEP_PRIORITY=["atomic radius mean","metallic radius mean","metallic radius std.","shear modulus std.",
              "VEC mean","VEC std.","atomic-size mismatch δ","melting point std."]

import scripts.shap_code_pool.plotting_style as ps;ps.apply_matplotlib_style=lambda:None
import scripts.shap_code_pool.plot_beeswarm_importance as pbi
import scripts.shap_code_pool.plot_dependence as pdep
from scripts.shap_code_pool.model_utils import load_frozen_pipeline,get_estimator_from_pipeline
from scripts.shap_code_pool.shap_compute import compute_tree_shap,sample_explanation_rows
from scripts.shap_code_pool.feature_filtering import filter_intrinsic

def patch(s):
    for m in[ps,pbi]:m.BAR_COLOR=s["bar"];m.BAR_EDGE=s["edge"];m.BAR_ALPHA=0.82;m.GRAY=s["edge"]

def canonical(raw):
    base=re.sub(r'_\d+$','',str(raw))
    base_clean=base.replace("_weighted_mean","").replace("_weighted_std","").replace("_GPa","").replace("_range","")
    name=LABEL_MAP.get(base,LABEL_MAP.get(base_clean,base))
    name=name.replace("_"," ").replace("std","std.").replace("std..","std.").replace(" at.%"," (at.%)").replace("GPa","")
    return name

def is_intrinsic(raw_name):
    return not bool(EXCLUDE_RE.search(str(raw_name)))

patch(STYLE)
cmap=LinearSegmentedColormap.from_list("cmap",[STYLE["cl"],STYLE["cm"],STYLE["ch"]],N=256)

print("HV-reg SHAP v2",flush=True)

# Load frozen model
model_path=ROOT/"models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_regression__v2_refreeze_candidate.joblib"
data_path=ROOT/"data/features/performance_hv_regression/X_all_active.parquet"
pipe,bundle=load_frozen_pipeline(str(model_path))
fa=bundle.get("features",[]);X_full=pd.read_parquet(data_path)
if fa:X_full=X_full[[f for f in fa if f in X_full.columns]]
X_exp=sample_explanation_rows(X_full,n=1500,random_state=42)
def pre(X):
    if hasattr(pipe,"named_steps")and"impute"in pipe.named_steps:return pipe.named_steps["impute"].transform(X)
    return X.values
Xp=pre(X_exp)

mobj=get_estimator_from_pipeline(pipe)
sv=compute_tree_shap(mobj,Xp,task_type="regression")
if sv.ndim==3:sv=sv[:,:,0]
y_pred=mobj.predict(Xp);vlo,vhi=np.nanpercentile(y_pred,[2,98])
if vhi<=vlo or np.isnan(vlo) or np.isnan(vhi):vlo,vhi=np.nanmin(y_pred),np.nanmax(y_pred)
if vhi<=vlo:vhi=vlo+1e-6
proba=np.clip((y_pred-vlo)/(vhi-vlo),0,1)

fn_raw=list(X_exp.columns)
sv_int,X_int,fn_int0,groups_int,n_excl=filter_intrinsic(sv,X_exp,fn_raw)
raw_disp=[canonical(f)for f in fn_int0]
disp_to_idx={}
for i,d in enumerate(raw_disp):
    if d not in disp_to_idx:disp_to_idx[d]=i

# Full ranking (save)
full_ranking=[]
for i in range(len(fn_int0)):
    full_ranking.append({"rank":i+1,"raw_feature":fn_int0[i],"display":raw_disp[i],
        "mean_abs_shap":float(np.abs(sv_int[:,i]).mean()),"intrinsic":is_intrinsic(fn_int0[i])})
pd.DataFrame(full_ranking).to_csv(AUDIT/"full_hv_reg_shap_ranking.csv",index=False)

# Excluded from main figure
excluded=[r for r in full_ranking if not r["intrinsic"]]
pd.DataFrame(excluded).to_csv(AUDIT/"hv_reg_excluded_features_from_main_figure.csv",index=False)
print(f"  Excluded from main figure: {len(excluded)} features",flush=True)

# Filtered top-10 (intrinsic only)
keep=[i for i in range(len(fn_int0)) if is_intrinsic(fn_int0[i])]
mean_filt=pd.Series({fn_int0[i]:np.abs(sv_int[:,i]).mean()for i in keep}).sort_values(ascending=False)
top10_idx=[fn_int0.index(f)for f in mean_filt.head(10).index]
top10_disp=[raw_disp[i]for i in top10_idx]
pd.DataFrame([{"rank":ri+1,"raw_feature":fn_int0[i],"display":raw_disp[i],
    "mean_abs_shap":float(np.abs(sv_int[:,i]).mean())}for ri,i in enumerate(top10_idx)]
    ).to_csv(AUDIT/"hv_reg_intrinsic_shap_ranking_used_for_figure.csv",index=False)
print(f"  Intrinsic top10: {top10_disp}",flush=True)

# Dependence selection
dep_idx=[];dep_names=[]
for dn in DEP_PRIORITY:
    if dn in dep_names:continue
    fi=disp_to_idx.get(dn)
    if fi is None or fi not in keep:continue
    xv=X_int.iloc[:,fi].values;sd=sv_int[:,fi]
    mask=np.isfinite(xv)&np.isfinite(sd)
    if mask.sum()<80 or np.unique(np.round(xv[mask],5)).size<20:continue
    v,c=np.unique(np.round(xv[mask],5),return_counts=True)
    if float(c.max()/mask.sum())>0.30:continue
    dep_idx.append(fi);dep_names.append(dn)
    if len(dep_idx)==4:break
# Fallback
if len(dep_idx)<4:
    for fn in mean_filt.index:
        if fn in dep_names:continue
        fi=fn_int0.index(fn)if fn in fn_int0 else None
        if fi is None or fi not in keep:continue
        dep_idx.append(fi);dep_names.append(raw_disp[fi])
        if len(dep_idx)==4:break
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
al.set_title(STYLE["title"],fontsize=9,fontweight="bold",color=ps.NAVY,loc="left",pad=6)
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
    cv=np.clip(proba,0,1)
    pdep.plot_dependence_panel(ax,xv,sd,cv,dl,cmap,STYLE["score"],show_cbar_label=(c==1),show_y_label=(c==0))
    div=make_axes_locatable(ax);pcax=div.append_axes("right",size="5%",pad=0.06)
    sm2=ScalarMappable(cmap=cmap,norm=Normalize(0,1));sm2.set_array([])
    pcb=fig.colorbar(sm2,cax=pcax)
    pcb.outline.set_linewidth(0.3);pcb.set_ticks([0,1]);pcb.ax.tick_params(labelsize=4)
    if c==1:pcb.set_label(STYLE["score"],fontsize=4.8,color=ps.GRAY,labelpad=2,rotation=90)
fig.text(0.74,0.975,"SHAP dependence",fontsize=9.5,fontweight="bold",color=ps.NAVY,ha="center")
stem=str(OUT/"fig6a_hv_reg_shap_v2")
for fmt in["pdf","svg","png"]:fig.savefig(f"{stem}.{fmt}",dpi=600,bbox_inches="tight")
plt.close(fig)

# Audit
with open(AUDIT/"README.md","w")as f:
    f.write("# HV-reg SHAP v2\n\nExcluded process/source/dummy variables from main figure.\n")
    f.write(f"Model: {model_path}\nData: {data_path}\n")
    f.write(f"Excluded: {len(excluded)} features. Intrinsic top-10 used for figure.\n")
    f.write("No frozen models, features, candidates, T1-T5, Pareto, profiles, VC modified.\n")

print(f"Done. {stem}.*",flush=True)
