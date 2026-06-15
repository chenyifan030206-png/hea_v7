"""S4.2 Fig5a v2 — cleaner evidence bar for main text."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig5"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT = ROOT / "manuscript/workflow_audits/s4_2_model_building_evidence_bar_20260608"
AUDIT.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.family"] = "Times New Roman"
plt.rcParams["mathtext.fontset"] = "stix"

tasks = [
    "HV regression", "HV-high", "YS-high",
    "UTS-high", "EL-good", "phase-risk"
]

fs0 = np.array([0.7872, 0.9311, 0.8327, 0.8267, 0.8342, 0.7044])
opt = np.array([0.7955, 0.9381, 0.8589, 0.8427, 0.8447, 0.7074])
tune_delta = np.array([0.0042, -0.0038, 0.0114, -0.0074, -0.0012, 0.0318])
fs_gain = opt - fs0
feature_text = ["180→50", "180→120", "180→135", "180→137", "180→62", "179→148"]

y = np.arange(len(tasks))

fig, ax = plt.subplots(figsize=(7.2, 3.8))
bar_h = 0.52
x_min = 0.68

# FS0 grey
ax.barh(y, fs0 - x_min, left=x_min, height=bar_h, color="0.78",
        edgecolor="0.15", linewidth=0.8, label="FS0 primary metric")

# Feature optimization gain blue
ax.barh(y, fs_gain, left=fs0, height=bar_h, color="#4C78A8",
        edgecolor="0.15", linewidth=0.8, label="Feature optimization gain")

# Tuning sensitivity orange (hatched)
for i, d in enumerate(tune_delta):
    if d >= 0:
        ax.barh(y[i], d, left=opt[i], height=bar_h,
                color="#E6863A", edgecolor="0.15", linewidth=0.8, hatch="//",
                label="Controlled tuning sensitivity" if i == 0 else "")
    else:
        ax.barh(y[i], abs(d), left=opt[i] + d, height=bar_h,
                color="#E6863A", edgecolor="0.15", linewidth=0.8, hatch="\\\\",
                label="Controlled tuning sensitivity" if i == 0 else "")

# Feature count annotation
for i, txt in enumerate(feature_text):
    ax.text(x_min + 0.004, y[i], txt, ha="left", va="center", fontsize=8.5, color="0.35")

# Axes
ax.set_yticks(y)
ax.set_yticklabels(tasks, color="black", fontsize=10)
ax.tick_params(axis="y", colors="black")
ax.invert_yaxis()
ax.set_xlim(0.68, 0.965)
ax.set_xlabel("Primary metric (truncated axis)", fontsize=12)
ax.tick_params(axis="x", labelsize=10)
ax.grid(axis="x", color="0.90", linewidth=0.8)
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Legend outside right
ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5), frameon=False, fontsize=9)

plt.subplots_adjust(left=0.20, right=0.78, bottom=0.18, top=0.96)

for fmt in ["pdf", "svg", "png"]:
    fig.savefig(OUT / f"fig5a_model_building_evidence_bar.{fmt}", dpi=600, bbox_inches="tight")
plt.close(fig)

# Audit
with open(AUDIT / "README.md", "w") as f:
    f.write("# Fig5a v2 — cleaner evidence bar\n\n")
    f.write("Style refinement only: black task names, legend outside right, no long annotations, no footnote.\n")
    f.write("No models, data, feature selections, candidates, T1-T5, Pareto, profiles, or VC modified.\n")

print(f"Saved to {OUT}", flush=True)
