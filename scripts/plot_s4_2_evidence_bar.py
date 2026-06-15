from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")

mpl.rcParams["font.family"] = "Times New Roman"
mpl.rcParams["mathtext.fontset"] = "stix"
mpl.rcParams["pdf.fonttype"] = 42
mpl.rcParams["ps.fonttype"] = 42
mpl.rcParams["svg.fonttype"] = "none"
mpl.rcParams["axes.linewidth"] = 1.2
mpl.rcParams["xtick.major.width"] = 1.1
mpl.rcParams["ytick.major.width"] = 1.1

records = [
    ["HV regression", 0.7872, 0.7955, 0.7951, 0.7993, "R$^2$", 180, 50],
    ["HV-high",       0.9311, 0.9381, 0.9358, 0.9320, "PR-AUC", 180, 120],
    ["YS-high",       0.8327, 0.8589, 0.8457, 0.8571, "PR-AUC", 180, 135],
    ["UTS-high",      0.8267, 0.8427, 0.8361, 0.8287, "PR-AUC", 180, 137],
    ["EL-good",       0.8342, 0.8447, 0.8407, 0.8395, "PR-AUC", 180, 62],
    ["phase-risk",    0.7044, 0.7074, 0.7066, 0.7384, "macro PR-AUC", 179, 148],
]

df = pd.DataFrame(records, columns=[
    "task", "fs0_metric", "optimized_metric",
    "tuning_baseline", "tuned_metric",
    "metric_type", "fs0_features", "optimized_features"
])

df["delta_feature"] = df["optimized_metric"] - df["fs0_metric"]
df["delta_tuning"] = df["tuned_metric"] - df["tuning_baseline"]
df["visual_endpoint"] = df["optimized_metric"] + df["delta_tuning"]

audit_dir = ROOT / "manuscript/workflow_audits/s4_2_model_building_evidence_bar_20260608"
audit_dir.mkdir(parents=True, exist_ok=True)
df.to_csv(audit_dir / "Fig5a_source_model_building_evidence_bar.csv", index=False)

readme = """# Fig5a model-building evidence bar

This figure summarizes FS0 primary metric, feature-optimization gain, and controlled tuning sensitivity for the six task-wise surrogate models.

Definitions:
- FS0 metric: primary metric using the full descriptor set.
- Feature optimization gain: optimized metric minus FS0 metric.
- Tuning sensitivity: tuned metric minus tuning baseline.
- Tuning sensitivity is an independent controlled check and is not reported as final frozen-model performance.

No models, feature selections, candidate predictions, T1-T5, Pareto, profiles, or VC files were modified.
"""
(audit_dir / "README.md").write_text(readme)

tasks = df["task"].tolist()
y = np.arange(len(tasks))[::-1]
bar_h = 0.56
x_min = 0.68
x_max = 0.96
base_color = "#C9C9C9"
gain_color = "#4F7DB8"
tune_color = "#E58A47"
edge_color = "#303030"

task_label_colors = {
    "HV regression": "#4169A8",
    "HV-high": "#6CAED6",
    "YS-high": "#7A64B1",
    "UTS-high": "#665FA8",
    "EL-good": "#4FA36A",
    "phase-risk": "#E07B3F",
}

fig, ax = plt.subplots(figsize=(7.6, 3.9))

for i, row in df.iterrows():
    yi = y[i]
    fs0 = row["fs0_metric"]
    opt = row["optimized_metric"]
    dfeat = row["delta_feature"]
    dtune = row["delta_tuning"]

    ax.barh(yi, fs0 - x_min, left=x_min, height=bar_h,
            color=base_color, edgecolor=edge_color, linewidth=0.7, zorder=2)
    ax.barh(yi, dfeat, left=fs0, height=bar_h,
            color=gain_color, edgecolor=edge_color, linewidth=0.7, zorder=3)

    if dtune >= 0:
        left = opt; width = dtune
    else:
        left = opt + dtune; width = abs(dtune)
    ax.barh(yi, width, left=left, height=bar_h,
            color=tune_color, edgecolor=edge_color, linewidth=0.7,
            hatch="///", zorder=4)

    ax.plot([opt, opt], [yi - bar_h / 2, yi + bar_h / 2],
            color="black", linewidth=1.0, zorder=5)

    ax.text(x_min - 0.006, yi, row["task"],
            ha="right", va="center", fontsize=9.5,
            color=task_label_colors[row["task"]])

    label = f"opt={opt:.3f}; ΔFS={dfeat:+.3f}; Δtune={dtune:+.3f}"
    x_text = min(max(opt + max(dtune, 0) + 0.004, 0.855), x_max - 0.004)
    ax.text(x_text, yi, label, ha="left", va="center", fontsize=8.2, color="#303030")

    ftxt = f"{int(row['fs0_features'])}→{int(row['optimized_features'])} features"
    ax.text(x_min + 0.004, yi - 0.26, ftxt, ha="left", va="center", fontsize=7.6, color="#555555")

ax.set_xlim(x_min, x_max)
ax.set_ylim(-0.8, len(tasks) - 0.2)
ax.set_yticks([])
ax.set_xlabel("Primary metric (truncated axis)", fontsize=11)
ax.set_xticks(np.arange(0.70, 0.961, 0.05))
ax.tick_params(axis="x", labelsize=9.5, length=4)
ax.grid(axis="x", color="#E6E6E6", linewidth=0.6)
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_linewidth(1.2)
ax.spines["bottom"].set_linewidth(1.2)

legend_items = [
    Patch(facecolor=base_color, edgecolor=edge_color, label="FS0 primary metric"),
    Patch(facecolor=gain_color, edgecolor=edge_color, label="Feature optimization gain"),
    Patch(facecolor=tune_color, edgecolor=edge_color, hatch="///", label="Controlled tuning sensitivity"),
]
ax.legend(handles=legend_items, frameon=False, loc="lower right",
          bbox_to_anchor=(1.0, -0.02), fontsize=8.5, handlelength=1.8)

ax.text(x_min, -0.72,
        "Metrics: R² for HV regression; PR-AUC for binary tasks; macro PR-AUC for phase-risk. "
        "Orange segment denotes sensitivity check, not HPO.",
        ha="left", va="center", fontsize=7.6, color="#555555")

fig.tight_layout(pad=0.8)

out_dir = ROOT / "manuscript/latex/figures/fig5"
out_dir.mkdir(parents=True, exist_ok=True)
for ext in ["pdf", "svg", "png"]:
    fig.savefig(out_dir / f"fig5a_model_building_evidence_bar.{ext}", dpi=300, bbox_inches="tight")
plt.close(fig)
print("Saved Fig5a to:", out_dir)
