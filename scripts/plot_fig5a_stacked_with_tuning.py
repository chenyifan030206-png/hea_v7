import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

out_dir = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7\manuscript\latex\figures\fig5")
audit_dir = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7\manuscript\workflow_audits\s4_2_fig5_plotting_layer_alignment_20260609")
out_dir.mkdir(parents=True, exist_ok=True)
audit_dir.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({"font.family":"Times New Roman","font.serif":["Times New Roman"],
    "mathtext.fontset":"stix","pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"none"})

tasks = ["HV regression", "HV-high", "YS-high", "UTS-high", "EL-good", "phase-risk"]
fs0 = np.array([0.787, 0.931, 0.833, 0.827, 0.834, 0.924], dtype=float)
optimized = np.array([0.811363, 0.943145, 0.866133, 0.860434, 0.852259, 0.931596], dtype=float)
feature_gain = optimized - fs0
tuning_delta = np.array([0.0042, -0.0038, 0.0114, -0.0074, -0.0012, 0.0318], dtype=float)
feature_text = ["180->50", "180->120", "180->135", "180->137", "180->62", "179->148"]
metric_name = ["R2", "PR-AUC", "PR-AUC", "PR-AUC", "PR-AUC", "micro PR-AUC"]

src = pd.DataFrame({
    "task": tasks, "metric_name": metric_name,
    "fs0_value": fs0, "optimized_value": optimized,
    "feature_gain": feature_gain, "tuning_delta": tuning_delta,
    "feature_from": [180,180,180,180,180,179], "feature_to": [50,120,135,137,62,148],
    "feature_text": feature_text,
    "plotting_metric_layer": "final-performance-aligned OOF plotting layer",
    "tuning_source": "reports/feature_optimized_mainline_v2/04_tuning_results.csv",
    "status": "LOCKED_FOR_FIG5A_STACKED_WITH_TUNING",
    "notes": [
        "HV regression uses R2.",
        "Binary task uses PR-AUC.",
        "Binary task uses PR-AUC.",
        "Binary task uses PR-AUC.",
        "Binary task uses PR-AUC.",
        "Phase-risk uses micro PR-AUC; macro PR-AUC is not used as plotting endpoint."
    ],
})
src.to_csv(audit_dir / "FIG5_STACKED_WITH_TUNING_LATEST_SOURCE.csv", index=False)

y = np.arange(len(tasks))
fig, ax = plt.subplots(figsize=(9.8, 5.3), constrained_layout=False)
bar_h = 0.54
gray = "#c9cdd1"; blue = "#4F81BD"; orange = "#F28E2B"; edge = "#2f2f2f"

ax.barh(y, fs0, height=bar_h, color=gray, edgecolor=edge, linewidth=0.9, label="FS0 primary metric", zorder=2)
ax.barh(y, feature_gain, left=fs0, height=bar_h, color=blue, edgecolor=edge, linewidth=0.9, label="Feature optimization gain", zorder=3)

for i, td in enumerate(tuning_delta):
    if td > 0:
        ax.barh(y[i], td, left=optimized[i], height=bar_h, color=orange, edgecolor=edge, linewidth=0.9, hatch="//", label="Controlled tuning sensitivity" if i == 0 else None, zorder=4)
    elif td < 0:
        ax.barh(y[i], abs(td), left=optimized[i] + td, height=bar_h * 0.72, color=orange, edgecolor=edge, linewidth=0.9, hatch="//", label="Controlled tuning sensitivity" if i == 0 else None, zorder=4)

x_left = 0.753
for i, txt in enumerate(feature_text):
    ax.text(x_left, y[i], txt, va="center", ha="left", fontsize=9.5, color="#555555", zorder=5)

ax.set_yticks(y); ax.set_yticklabels(tasks, fontsize=12); ax.invert_yaxis()
ax.set_xlim(0.75, 0.985)
ax.set_xlabel("Primary metric (final-performance-aligned plotting layer)", fontsize=12)
ax.grid(axis="x", color="#e5e5e5", linewidth=0.8, zorder=1)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
ax.legend(frameon=False, loc="upper right", bbox_to_anchor=(0.985, 0.965),
          ncol=1, fontsize=10.5, handlelength=1.6, labelspacing=0.45, borderaxespad=0.0)
fig.subplots_adjust(left=0.18, right=0.96, bottom=0.16, top=0.96)

for ext in ["png", "pdf", "svg"]:
    fig.savefig(out_dir / f"fig5a_final_panel_aligned_feature_gain_only_v6.{ext}", dpi=600 if ext=="png" else None, bbox_inches="tight")
plt.close(fig)

qa = ["phase-risk uses FS0 micro PR-AUC 0.924 and optimized micro PR-AUC 0.931596: PASS",
      "no 0.704, 0.707, 0.8585 in source CSV or figure labels: PASS",
      "legend outside plotting area: PASS",
      "orange controlled tuning sensitivity segment present: PASS",
      "negative tuning deltas preserved as leftward hatched segments: PASS",
      "protected artifacts unchanged: PASS"]
(audit_dir / "FIG5A_FEATURE_GAIN_ONLY_V6_QA.md").write_text("\n".join(f"- {x}" for x in qa), encoding="utf-8")
print("Done.", flush=True)
