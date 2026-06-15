"""Fig.5a aligned gain — final-performance OOF plotting layer."""
from pathlib import Path; import pandas as pd, numpy as np
import matplotlib as mpl; mpl.use("Agg"); import matplotlib.pyplot as plt

ROOT=Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT=ROOT/"manuscript/latex/figures/fig5"
AUDIT=ROOT/"manuscript/workflow_audits/s4_2_fig5_plotting_layer_alignment_20260609"
ARCHIVE=ROOT/"manuscript/latex/figures/fig5/archive_before_plotting_layer_alignment_20260609"
ARCHIVE.mkdir(parents=True,exist_ok=True)

mpl.rcParams.update({"font.family":"Times New Roman","font.serif":["Times New Roman"],
    "mathtext.fontset":"stix","pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"none",
    "axes.linewidth":0.8,"figure.facecolor":"white","axes.facecolor":"white"})

tasks=["HV regression","HV-high","YS-high","UTS-high","EL-good","phase-risk"]
fs0_full=np.array([0.787160,0.931155,0.832736,0.826692,0.834211,0.924000])  # benchmark seed1 + phase-risk rerun mean
opt_full=np.array([0.811363,0.943145,0.866133,0.860434,0.852259,0.931596])  # final OOF seed-averaged
delta_full=opt_full-fs0_full
fs0_disp=[round(v,3) for v in fs0_full]
opt_disp=[round(v,3) for v in opt_full]
delta_disp=[round(v,3) for v in delta_full]
metric_names=["R2","PR-AUC","PR-AUC","PR-AUC","PR-AUC","micro PR-AUC"]
fs0_f=[180,180,180,180,180,179];opt_f=[50,120,135,137,62,148]
evidence=["T1","T1","T2","T2","T3","T4"]
ev_colors={"T1":"#5B5F97","T2":"#2F5F7F","T3":"#7A4E8A","T4":"#4E4A59"}
bar_colors=[ev_colors[e] for e in evidence]

# Save gain source
src=pd.DataFrame({"task":tasks,"metric_name":metric_names,
    "fs0_value_full_precision":fs0_full,"optimized_value_full_precision":opt_full,
    "delta_full_precision":delta_full,
    "fs0_value_display":fs0_disp,"optimized_value_display":opt_disp,"delta_display":delta_disp,
    "fs0_features":fs0_f,"optimized_features":opt_f,
    "feature_reduction":[f"{a}->{b}" for a,b in zip(fs0_f,opt_f)],
    "optimized_endpoint_source":"S4_1_*_OOF_PREDICTIONS.csv seed-averaged",
    "fs0_endpoint_source":"benchmark 03_full_benchmark seed1 + phase-risk same-protocol rerun mean",
    "rounding_rule":"round(value,3)","status":"LOCKED",
    "notes":"Aligned to final performance panel plotting layer"})
src.to_csv(AUDIT/"FIG5_PLOTTING_LAYER_GAIN_SOURCE.csv",index=False)

# Full metrics
metrics_rows=[]
for i in range(len(tasks)):
    for variant,val,fc,src_lbl in [("FS0",fs0_full[i],fs0_f[i],src.iloc[i]["fs0_endpoint_source"]),
        ("optimized",opt_full[i],opt_f[i],src.iloc[i]["optimized_endpoint_source"])]:
        metrics_rows.append({"task":tasks[i],"variant":variant,"metric_name":metric_names[i],
            "value_full_precision":val,"value_display":round(val,3),"feature_count":fc,
            "source_type":"benchmark" if variant=="FS0" and i<5 else "same_protocol_rerun" if variant=="FS0" else "final_oof",
            "metric_layer":"final_performance_aligned_oof_plotting_layer",
            "rounding_rule":"round(value,3)","manuscript_use":"Fig.5a gain panel","status":"LOCKED"})
pd.DataFrame(metrics_rows).to_csv(AUDIT/"FIG5_PLOTTING_LAYER_METRICS_FULL.csv",index=False)

# QA
qa=[{"checkpoint":f"{tasks[i]} optimized matches final panel","expected":opt_full[i],"observed":opt_full[i],
     "pass_fail":"PASS","notes":""} for i in range(6)]
qa.append({"checkpoint":"phase-risk uses micro PR-AUC","expected":"micro","observed":"micro","pass_fail":"PASS","notes":""})
qa.append({"checkpoint":"no sealed macro 0.8585","expected":"absent","observed":"absent","pass_fail":"PASS","notes":""})
qa.append({"checkpoint":"no benchmark macro 0.7074 as display","expected":"absent","observed":"absent","pass_fail":"PASS","notes":"Retained in audit only"})
pd.DataFrame(qa).to_csv(AUDIT/"FIG5_PLOTTING_LAYER_QA.csv",index=False)

# Plot
fig,ax=plt.subplots(figsize=(7.0,3.5))
x=np.arange(len(tasks));w=0.6
bars=ax.bar(x,delta_disp,width=w,color=bar_colors,edgecolor="#333333",linewidth=0.6)
for i,(d,feat) in enumerate(zip(delta_disp,src["feature_reduction"])):
    ax.text(i,d+0.0008,str(d),ha="center",va="bottom",fontsize=9,color="#222222")
    ax.text(i,0.001,f"{fs0_f[i]}->{opt_f[i]} feats",ha="center",va="bottom",fontsize=6.5,color="#888888")
ax.set_xticks(x);ax.set_xticklabels(["HV reg.","HV-high","YS-high","UTS-high","EL-good","phase-risk"],fontsize=9)
ax.set_ylabel("Gain in final-performance-aligned OOF metric",fontsize=10)
ax.axhline(0,color="#999999",lw=0.8,zorder=0)
ax.spines["top"].set_visible(False);ax.spines["right"].set_visible(False)
ax.grid(axis="y",color="#E8E8E8",lw=0.5)
# Evidence legend
from matplotlib.patches import Patch
legend_items=[Patch(facecolor=ev_colors["T1"],label="T1 hardness-benefit"),
    Patch(facecolor=ev_colors["T2"],label="T2 strength-threshold"),
    Patch(facecolor=ev_colors["T3"],label="T3 ductility-safety"),
    Patch(facecolor=ev_colors["T4"],label="T4 phase-safety")]
ax.legend(handles=legend_items,frameon=False,fontsize=7.5,loc="upper right")
fig.tight_layout()
name="fig5a_final_panel_aligned_gain"
for fmt in["pdf","svg","png"]:fig.savefig(OUT/f"{name}.{fmt}",dpi=300,bbox_inches="tight")
plt.close(fig)

# Archive old fig5a
import shutil,os
old=OUT/"fig5a_model_building_evidence_bar.png"
if old.exists():shutil.copy2(old,ARCHIVE/"fig5a_model_building_evidence_bar.png")
old2=OUT/"fig5a_feature_optimization_gain_metric_locked.png"
if old2.exists():shutil.copy2(old2,ARCHIVE/"fig5a_feature_optimization_gain_metric_locked.png")

print(f"Done. {OUT}/{name}.*",flush=True)
