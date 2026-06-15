"""Fig.5a — feature-optimization gain bar with metric-consistent phase-risk macro PR-AUC."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg");import matplotlib.pyplot as plt;import numpy as np

ROOT=Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT=ROOT/"manuscript/latex/figures/fig5"
ARCHIVE=ROOT/"manuscript/latex/figures/fig5/archive_before_metric_lock_20260609"
AUDIT=ROOT/"manuscript/workflow_audits/s4_2_metric_lock_phase_micro_20260609"
OUT.mkdir(parents=True,exist_ok=True);ARCHIVE.mkdir(parents=True,exist_ok=True)

mpl.rcParams.update({"font.family":"Times New Roman","font.serif":["Times New Roman"],
    "mathtext.fontset":"stix","pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"none",
    "axes.linewidth":0.8,"figure.facecolor":"white","axes.facecolor":"white"})

tasks=["HV regression","HV-high","YS-high","UTS-high","EL-good","phase-risk"]
fs0=np.array([0.7872,0.9311,0.8327,0.8267,0.8342,0.7044])
opt=np.array([0.7955,0.9381,0.8589,0.8427,0.8447,0.7074])
delta=opt-fs0
fs0_f=[180,180,180,180,180,179];opt_f=[50,120,135,137,62,148]
metric_names=["R²","PR-AUC","PR-AUC","PR-AUC","PR-AUC","macro PR-AUC"]
bar_colors=["#5B5F97","#9A6A3A","#9B3D4A","#2F5F7F","#7A4E8A","#4E4A59"]

fig,ax=plt.subplots(figsize=(6.5,3.2))
y=np.arange(len(tasks));bar_h=0.55
ax.barh(y,delta,height=bar_h,color=bar_colors,edgecolor="#333333",linewidth=0.6)
# Add FS0→optimized dashed reference
for i in range(len(tasks)):
    ax.axvline(0,color="#999999",lw=0.5,zorder=0)
    # Feature count annotation
    ax.text(delta[i]+0.001,y[i],f"{fs0_f[i]}→{opt_f[i]}",va="center",fontsize=7.5,color="#555555")
ax.set_yticks(y);ax.set_yticklabels(tasks,fontsize=10,color="black")
ax.set_xlabel("Delta primary metric after feature optimization",fontsize=11)
ax.axvline(0,color="#999999",lw=0.8,zorder=0)
ax.spines["top"].set_visible(False);ax.spines["right"].set_visible(False)
ax.grid(axis="x",color="#E8E8E8",lw=0.5)
ax.invert_yaxis()

# Phase-risk note
ax.text(0.02,0.04,"Phase-risk: macro PR-AUC as benchmark primary metric.\nFinal OOF uses micro PR-AUC=0.932.",
    transform=ax.transAxes,fontsize=6.5,color="#888888",va="bottom")

for i in range(len(tasks)):
    ax.text(delta[i]+0.0015,y[i],f"{metric_names[i]}={opt[i]:.3f}",va="center",fontsize=7,color="#333333")

fig.tight_layout()
for fmt in["pdf","svg","png"]:fig.savefig(OUT/f"fig5a_feature_optimization_gain_metric_locked.{fmt}",dpi=300,bbox_inches="tight")
plt.close(fig)

# Source CSV
import pandas as pd
src=pd.DataFrame({"task":tasks,"metric_name":metric_names,"fs0_value":fs0,"optimized_value":opt,
    "delta":delta,"fs0_features":fs0_f,"optimized_features":opt_f,"feature_reduction":[f"{a}→{b}"for a,b in zip(fs0_f,opt_f)],
    "source_file":"05_selected_models.csv","status":"LOCKED"})
src.to_csv(AUDIT/"FIG5A_GAIN_BAR_SOURCE.csv",index=False)

# Archive old fig5a
import shutil,os
old=OUT/"fig5a_model_building_evidence_bar.png"
if old.exists():
    shutil.copy2(old,ARCHIVE/"fig5a_model_building_evidence_bar.png");print("Archived old fig5a")

print(f"Done. {OUT}/fig5a_feature_optimization_gain_metric_locked.*",flush=True)
