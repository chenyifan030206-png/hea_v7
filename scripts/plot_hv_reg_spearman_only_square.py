"""
HV regression Spearman correlation matrix — standalone, square cells, no VIF.
Upper triangle: rho heatmap. Lower triangle: bounded bubble circles.
Reads pre-computed rho/qval. No data/model changes.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.patches import Rectangle, Circle
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
IN_DIR = ROOT / "manuscript/workflow_audits/s3_2_hv_reg_spearman_vif_template_20260605"
OUT_DIR = IN_DIR

# ---- Read pre-computed CSVs ----
rho  = pd.read_csv(IN_DIR / "spearman_rho_hv_reg.csv", index_col=0)
qval = pd.read_csv(IN_DIR / "spearman_q_fdr_hv_reg.csv", index_col=0)

features = list(rho.index)
n = len(features)

def short_label(name):
    replacements = {
        "shear_modulus_GPa_weighted_std": "shear modulus",
        "metallic_radius_weighted_mean": "metallic radius",
        "atomic_radius_weighted_mean": "atomic radius",
        "bulk_modulus_GPa_weighted_std": "bulk modulus",
        "electronegativity": "electroneg.",
    }
    return replacements.get(name, name)

display_labels = [short_label(f) for f in features]

# ---- Style ----
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 9, "axes.titlesize": 9, "axes.labelsize": 8,
    "xtick.labelsize": 9, "ytick.labelsize": 9,
    "axes.linewidth": 0.8, "figure.facecolor": "white", "axes.facecolor": "white",
    "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.dpi": 600, "savefig.bbox": "tight",
})

cmap = LinearSegmentedColormap.from_list(
    "muted_orange_white_blue", ["#D98C3A", "#F7F7F7", "#3D6FA6"])
norm = Normalize(vmin=-1, vmax=1)

# ---- Figure: single panel + colorbar, near-square aspect ----
fig = plt.figure(figsize=(8.6, 9.0))
gs = GridSpec(nrows=2, ncols=1, figure=fig,
              height_ratios=[20, 1.2],
              hspace=0.15,
              left=0.12, right=0.96, top=0.97, bottom=0.06)

ax_mat = fig.add_subplot(gs[0, 0])
ax_cb  = fig.add_subplot(gs[1, 0])

# ---- Matrix: enforce square cells ----
ax_mat.set_xlim(-0.5, n - 0.5)
ax_mat.set_ylim(n - 0.5, -0.5)
ax_mat.set_xticks(range(n))
ax_mat.set_yticks(range(n))
ax_mat.set_xticklabels(display_labels, rotation=90, ha="center", va="bottom", fontsize=9)
ax_mat.set_yticklabels(display_labels, fontsize=9)
ax_mat.tick_params(length=0)
ax_mat.xaxis.tick_top()
ax_mat.xaxis.set_label_position("top")
ax_mat.tick_params(axis="x", top=True, bottom=False, labeltop=True, labelbottom=False, pad=2, length=0)
ax_mat.set_aspect("equal", adjustable="box")

# ---- Lower triangle: cell backgrounds + bounded Circle bubbles ----
r_min = 0.05
r_max = 0.38

for i in range(n):
    for j in range(i):
        r = rho.iloc[i, j]

        # Cell background
        rect = Rectangle((j - 0.5, i - 0.5), 1.0, 1.0,
                         facecolor="white", edgecolor="#e0e0e0",
                         lw=0.5, zorder=0)
        ax_mat.add_patch(rect)

        if not np.isfinite(r):
            continue

        radius = r_min + (r_max - r_min) * abs(r)
        circ = Circle((j, i), radius=radius,
                      facecolor=cmap(norm(r)), edgecolor="none",
                      alpha=0.95, zorder=2)
        ax_mat.add_patch(circ)

        qv = qval.iloc[i, j]
        if np.isfinite(qv):
            if qv < 0.001:
                stars = "***"
            elif qv < 0.01:
                stars = "**"
            elif qv < 0.05:
                stars = "*"
            else:
                stars = ""
            if stars:
                ax_mat.text(j, i, stars, ha="center", va="center",
                            fontsize=5.5, color="#111111", zorder=3)

# ---- Upper triangle: colored heatmap with rho values ----
for i in range(n):
    for j in range(i, n):
        r = rho.iloc[i, j]
        face = cmap(norm(r)) if np.isfinite(r) else "#EEEEEE"

        rect = Rectangle((j - 0.5, i - 0.5), 1.0, 1.0,
                         facecolor=face, edgecolor="white",
                         lw=0.8, zorder=1)
        ax_mat.add_patch(rect)

        if i < j and np.isfinite(r):
            txt_c = "white" if abs(r) > 0.62 else "#222222"
            ax_mat.text(j, i, f"{r:.2f}", ha="center", va="center",
                        fontsize=8, color=txt_c, zorder=3)
        elif i == j and np.isfinite(r):
            ax_mat.text(j, i, "1.00", ha="center", va="center",
                        fontsize=7.5, color="white", zorder=3)

for s in ax_mat.spines.values():
    s.set_visible(False)

# ---- Colorbar ----
sm = plt.cm.ScalarMappable(norm=norm, cmap=cmap)
cb = plt.colorbar(sm, cax=ax_cb, orientation="horizontal")
cb.set_label("Spearman rank-correlation coefficient", fontsize=10)
cb.ax.tick_params(labelsize=9)

# ---- Save ----
for fmt in ["pdf", "svg", "png"]:
    fname = f"fig_hv_reg_spearman_only_square.{fmt}"
    fig.savefig(OUT_DIR / fname, bbox_inches="tight")

# ---- README ----
readme = """# HV regression Spearman correlation matrix — standalone square-cell version

- VIF panel completely removed; figure is Spearman matrix only.
- All cells are enforced as perfect squares via set_aspect('equal').
- Upper triangle: rho value heatmap (diverging orange/white/blue).
- Lower triangle: bounded Circle bubbles, radius scaled by |rho|
  (r_min=0.05, r_max=0.38), strictly within each cell.
- Significance stars use FDR-adjusted q-values (*** q<0.001, ** q<0.01, * q<0.05).
- No title, no left group labels, no red brackets.
- x-axis labels at top, rotated 90 deg.
- No data, correlation values, significance results, or feature sets were modified.
"""
(OUT_DIR / "README_hv_reg_spearman_only_square.md").write_text(readme)

print(f"Spearman-only square figure saved to {OUT_DIR}", flush=True)
