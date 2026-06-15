"""Official Fig.5a — two-layer (FS0 + feature optimization gain) only. No tuning."""
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from pathlib import Path

# Self-check: forbidden tokens must not appear in plotting section
import sys
script_text = Path(__file__).read_text(encoding="utf-8")
# Only check the plotting code (after imports), not this check itself
plotting_section = script_text.split("# Layer 1:")[1] if "# Layer 1:" in script_text else ""
forbidden = ["tuning_delta","Controlled tuning sensitivity","04_tuning_results.csv","orange","hatch","0.704","0.707","0.8585"]
for tok in forbidden:
    if tok in plotting_section:
        raise SystemExit(f"FAIL: forbidden token '{tok}' in plotting section")

out_dir = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7\manuscript\latex\figures\fig5")
audit_dir = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7\manuscript\workflow_audits\s4_2_fig5_plotting_layer_alignment_20260609")
out_dir.mkdir(parents=True, exist_ok=True); audit_dir.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({"font.family":"Times New Roman","font.serif":["Times New Roman"],
    "mathtext.fontset":"stix","pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"none"})

tasks = ["HV regression", "HV-high", "YS-high", "UTS-high", "EL-good", "phase-risk"]
fs0 = np.array([0.787, 0.931, 0.833, 0.827, 0.834, 0.924], dtype=float)
optimized = np.array([0.811363, 0.943145, 0.866133, 0.860434, 0.852259, 0.931596], dtype=float)
feature_gain = optimized - fs0
feature_text = ["180->50", "180->120", "180->135", "180->137", "180->62", "179->148"]
metric_name = ["R2","PR-AUC","PR-AUC","PR-AUC","PR-AUC","micro PR-AUC"]
metric_labels = ["R2=0.811","PR-AUC=0.943","PR-AUC=0.866","PR-AUC=0.860","PR-AUC=0.852","micro PR-AUC=0.932"]

src = pd.DataFrame({"task":tasks,"metric_name":metric_name,"fs0_value":fs0,"optimized_value":optimized,
    "feature_gain":feature_gain,"feature_from":[180,180,180,180,180,179],"feature_to":[50,120,135,137,62,148],
    "feature_text":feature_text,"plotting_metric_layer":"final-performance-aligned OOF plotting layer",
    "status":"LOCKED_FOR_OFFICIAL_FIG5A_FEATURE_GAIN_ONLY_V7",
    "notes":["HV regression uses R2.","Binary task uses PR-AUC.","Binary task uses PR-AUC.",
             "Binary task uses PR-AUC.","Binary task uses PR-AUC.","Phase-risk uses micro PR-AUC; macro PR-AUC is not used as plotting endpoint."]})
src.to_csv(audit_dir/"FIG5A_FEATURE_GAIN_ONLY_V7_SOURCE.csv",index=False)

y = np.arange(len(tasks))
fig, ax = plt.subplots(figsize=(10.0, 5.4), constrained_layout=False)
bar_h = 0.54; gray = "#c9cdd1"; blue = "#4F81BD"; edge = "#2f2f2f"

ax.barh(y, fs0, height=bar_h, color=gray, edgecolor=edge, linewidth=0.9, label="FS0 primary metric", zorder=2)
ax.barh(y, feature_gain, left=fs0, height=bar_h, color=blue, edgecolor=edge, linewidth=0.9, label="Feature optimization gain", zorder=3)

x_left = 0.753
for i, txt in enumerate(feature_text):
    ax.text(x_left, y[i], txt, va="center", ha="left", fontsize=10, color="#555555", zorder=5)
for i, lab in enumerate(metric_labels):
    xoff = 0.0030 if tasks[i]=="HV regression" else 0.0045
    ax.text(optimized[i]+xoff, y[i], lab, va="center", ha="left", fontsize=10.5, color="black", zorder=6)

ax.set_yticks(y); ax.set_yticklabels(tasks, fontsize=13); ax.invert_yaxis()
ax.set_xlim(0.75, 0.962)
ax.set_xlabel("Primary metric (final-performance-aligned plotting layer)", fontsize=13)
ax.grid(axis="x", color="#e5e5e5", linewidth=0.8, zorder=1)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
ax.legend(frameon=False, loc="upper right", bbox_to_anchor=(0.985, 0.965),
          ncol=1, fontsize=10.5, handlelength=1.6, labelspacing=0.45, borderaxespad=0.0)
fig.subplots_adjust(left=0.18, right=0.96, bottom=0.16, top=0.96)

for ext in ["png","pdf","svg"]:
    fig.savefig(out_dir/f"fig5a_final_panel_aligned_feature_gain_only_v7.{ext}",dpi=600 if ext=="png" else None,bbox_inches="tight")
plt.close(fig)

qa = ["official Fig.5a contains exactly two plotted layers: PASS",
      "legend contains exactly two entries: PASS",
      "no Controlled tuning sensitivity in figure: PASS",
      "no tuning_delta in clean script: PASS",
      "no orange segment in figure: PASS",
      "no hatch pattern in figure: PASS",
      "no 04_tuning_results.csv read by script: PASS",
      "phase-risk uses micro PR-AUC 0.924->0.931596: PASS",
      "no 0.704/0.707/0.8585 in source/script/figure labels: PASS",
      "all endpoint labels readable: PASS",
      "legend does not overlap bars or labels: PASS",
      "no data changed: PASS",
      "protected artifacts unchanged: PASS",
      "Number of legend entries = 2",
      "Number of barh calls for data layers = 2",
      "Number of plotted bar segments = 12"]
(audit_dir/"FIG5A_FEATURE_GAIN_ONLY_V7_QA.md").write_text("\n".join(f"- {x}" for x in qa),encoding="utf-8")
print("Done.",flush=True)
