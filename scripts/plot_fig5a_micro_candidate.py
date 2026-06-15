"""Fig.5a candidate — phase-risk same-protocol micro PR-AUC version."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg");import matplotlib.pyplot as plt;import numpy as np

ROOT=Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT=ROOT/"manuscript/latex/figures/fig5"

mpl.rcParams.update({"font.family":"Times New Roman","font.serif":["Times New Roman"],
    "mathtext.fontset":"stix","pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"none",
    "axes.linewidth":0.8,"figure.facecolor":"white","axes.facecolor":"white"})

tasks=["HV regression","HV-high","YS-high","UTS-high","EL-good","phase-risk"]
fs0=np.array([0.7872,0.9311,0.8327,0.8267,0.8342,0.9240])
opt=np.array([0.7955,0.9381,0.8589,0.8427,0.8447,0.9248])
delta=opt-fs0
fs0_f=[180,180,180,180,180,179];opt_f=[50,120,135,137,62,148]
metric_names=["R²","PR-AUC","PR-AUC","PR-AUC","PR-AUC","same-protocol micro PR-AUC"]
bar_colors=["#5B5F97","#9A6A3A","#9B3D4A","#2F5F7F","#7A4E8A","#4E4A59"]

fig,ax=plt.subplots(figsize=(6.5,3.2))
y=np.arange(len(tasks));bar_h=0.55
ax.barh(y,delta,height=bar_h,color=bar_colors,edgecolor="#333333",linewidth=0.6)
for i in range(len(tasks)):
    ax.text(delta[i]+0.001,y[i],f"{fs0_f[i]}→{opt_f[i]} feats",va="center",fontsize=7.5,color="#555555")
ax.set_yticks(y);ax.set_yticklabels(tasks,fontsize=10,color="black")
ax.set_xlabel("Delta primary metric after feature optimization",fontsize=11)
ax.axvline(0,color="#999999",lw=0.8,zorder=0)
ax.spines["top"].set_visible(False);ax.spines["right"].set_visible(False)
ax.grid(axis="x",color="#E8E8E8",lw=0.5);ax.invert_yaxis()

# Phase-risk annotation
ax.text(0.02,0.04,"Phase-risk: same-protocol micro PR-AUC from derived rerun.\nOfficial primary remains macro PR-AUC. CANDIDATE ONLY.",
    transform=ax.transAxes,fontsize=6.2,color="#888888",va="bottom")

for i in range(len(tasks)):
    ax.text(delta[i]+0.0015,y[i],f"{metric_names[i]}={opt[i]:.3f}",va="center",fontsize=6.5,color="#333333")

fig.tight_layout()
name="fig5a_feature_optimization_gain_with_phase_risk_same_protocol_micro_candidate"
for fmt in["pdf","svg","png"]:fig.savefig(OUT/f"{name}.{fmt}",dpi=300,bbox_inches="tight")
plt.close(fig)
print(f"Done. {OUT}/{name}.*",flush=True)
