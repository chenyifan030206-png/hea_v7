"""Fig.5a stacked baseline+gain bar — final-performance-aligned plotting layer."""
from pathlib import Path; import pandas as pd, numpy as np
import matplotlib as mpl; mpl.use("Agg"); import matplotlib.pyplot as plt

ROOT=Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT=ROOT/"manuscript/latex/figures/fig5"
AUDIT=ROOT/"manuscript/workflow_audits/s4_2_fig5_plotting_layer_alignment_20260609"
OUT.mkdir(parents=True,exist_ok=True)

mpl.rcParams.update({"font.family":"Times New Roman","font.serif":["Times New Roman"],
    "mathtext.fontset":"stix","pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"none",
    "axes.linewidth":0.8,"figure.facecolor":"white","axes.facecolor":"white"})

tasks=["HV regression","HV-high","YS-high","UTS-high","EL-good","phase-risk"]
fs0=np.array([0.787,0.931,0.833,0.827,0.834,0.924])
opt=np.array([0.811363,0.943145,0.866133,0.860434,0.852259,0.931596])
gain=opt-fs0
feat_txt=["180"+chr(0x2192)+"50","180"+chr(0x2192)+"120","180"+chr(0x2192)+"135",
          "180"+chr(0x2192)+"137","180"+chr(0x2192)+"62","179"+chr(0x2192)+"148"]
metrics=["R2=0.811","PR-AUC=0.943","PR-AUC=0.866","PR-AUC=0.860","PR-AUC=0.852","micro PR-AUC=0.932"]
bar_h=0.55;xmin=0.75;xmax=0.96;text_offset=0.004

fig,ax=plt.subplots(figsize=(7.5,3.6))
y=np.arange(len(tasks))

# Draw bars
ax.barh(y,fs0,height=bar_h,color="#C8CDD3",edgecolor="#333333",linewidth=0.6,label="FS0 primary metric")
ax.barh(y,gain,left=fs0,height=bar_h,color="#4F81BD",edgecolor="#333333",linewidth=0.6,label="Feature optimization gain")

# Feature text inside grey bar
for i in range(len(tasks)):
    ax.text(xmin+0.003,y[i],feat_txt[i],va="center",ha="left",fontsize=7.2,color="#555555")

# Total metric label at right
for i in range(len(tasks)):
    ax.text(opt[i]+text_offset,y[i],metrics[i],va="center",ha="left",fontsize=8,color="#222222")

ax.set_yticks(y);ax.set_yticklabels(tasks,fontsize=10,color="black")
ax.set_xlabel("Primary metric (final-performance-aligned plotting layer)",fontsize=10)
ax.set_xlim(xmin,xmax);ax.invert_yaxis()
ax.spines["top"].set_visible(False);ax.spines["right"].set_visible(False)
ax.grid(axis="x",color="#E8E8E8",lw=0.5)
ax.legend(frameon=False,fontsize=8.5,loc="lower right")

fig.tight_layout()
name="fig5a_final_panel_aligned_stacked"
for fmt in["pdf","svg","png"]:fig.savefig(OUT/f"{name}.{fmt}",dpi=300,bbox_inches="tight")
plt.close(fig)

# Source CSV
src=pd.DataFrame({"task":tasks,"metric_label":metrics,"fs0_value":fs0,"optimized_value":opt,
    "gain_value":gain,"feature_from":[180,180,180,180,180,179],"feature_to":[50,120,135,137,62,148],
    "feature_text":feat_txt,"display_text":metrics})
src.to_csv(AUDIT/"FIG5_STACKED_LATEST_SOURCE.csv",index=False)
print(f"Done. {OUT}/{name}.*",flush=True)
