"""
HV regression Spearman-VIF v3: upper-triangle heatmap + lower-triangle bubble + VIF.
Reads pre-computed rho, qval, VIF from v1 audit. No data/model changes.
Changes from v2: lower triangle → bubble correlation; red group brackets removed.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.colors import LinearSegmentedColormap, Normalize
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
IN_DIR = ROOT / "manuscript/workflow_audits/s3_2_hv_reg_spearman_vif_template_20260605"
OUT_DIR = IN_DIR

# ---- Read pre-computed CSVs ----
rho   = pd.read_csv(IN_DIR / "spearman_rho_hv_reg.csv", index_col=0)
qval  = pd.read_csv(IN_DIR / "spearman_q_fdr_hv_reg.csv", index_col=0)
vif   = pd.read_csv(IN_DIR / "vif_safe_hv_reg.csv")
mapping = pd.read_csv(IN_DIR / "selected_descriptor_mapping_hv_reg.csv")

features = list(rho.index)
n = len(features)

# ---- Display labels ----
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

# ---- Group assignment (for left text only, no brackets) ----
group_lookup = mapping.drop_duplicates("display_name").set_index("display_name")["group"].to_dict()
groups = []
for f in features:
    g = group_lookup.get(f, None)
    if g is None:
        match = mapping[mapping["actual_column_name"] == f]
        g = match.iloc[0]["group"] if len(match) > 0 else "Other"
    groups.append(g)

# ---- Style ----
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 7, "axes.titlesize": 9, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.linewidth": 0.8, "figure.facecolor": "white", "axes.facecolor": "white",
    "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.dpi": 600, "savefig.bbox": "tight",
})

cmap = LinearSegmentedColormap.from_list(
    "muted_orange_white_blue", ["#D98C3A", "#F7F7F7", "#3D6FA6"])
norm = Normalize(vmin=-1, vmax=1)

# ---- Bubble helper ----
def stars_from_q(q):
    if not np.isfinite(q):
        return ""
    if q < 0.001:
        return "***"
    if q < 0.01:
        return "**"
    if q < 0.05:
        return "*"
    return ""

def draw_bubble_cell(ax, i, j, r, q, cmap, norm):
    if not np.isfinite(r):
        return
    size = 20 + 260 * abs(r)
    color = cmap(norm(r))
    ax.scatter(j, i, s=size, color=color, edgecolor="white",
               linewidth=0.45, alpha=0.95, zorder=3)
    st = stars_from_q(q)
    if st:
        ax.text(j, i, st, ha="center", va="center",
                fontsize=5.4, color="#111111", zorder=4)

# ---- Build figure ----
fig = plt.figure(figsize=(7.2, 4.75))
gs = GridSpec(nrows=2, ncols=3,
              width_ratios=[0.40, 4.65, 1.55],
              height_ratios=[4.45, 0.28],
              wspace=0.045, hspace=0.22,
              left=0.06, right=0.97, top=0.92, bottom=0.13)

ax_group = fig.add_subplot(gs[0, 0])
ax_mat   = fig.add_subplot(gs[0, 1])
ax_vif   = fig.add_subplot(gs[0, 2])
ax_cb    = fig.add_subplot(gs[1, 1])

# ---- Matrix axes (x labels on top) ----
ax_mat.set_xlim(-0.5, n - 0.5)
ax_mat.set_ylim(n - 0.5, -0.5)
ax_mat.set_xticks(range(n))
ax_mat.set_yticks(range(n))
ax_mat.set_xticklabels(display_labels, rotation=90, ha="center", va="bottom", fontsize=7)
ax_mat.set_yticklabels(display_labels, fontsize=7)
ax_mat.tick_params(length=0)
ax_mat.xaxis.tick_top()
ax_mat.xaxis.set_label_position("top")
ax_mat.tick_params(axis="x", top=True, bottom=False, labeltop=True, labelbottom=False, pad=2, length=0)

# ---- Matrix cells ----
for i in range(n):
    for j in range(n):
        r = rho.iloc[i, j]

        # Cell background
        if i > j:
            # lower triangle: clean light background
            face = "#FBFBFB"
        elif np.isfinite(r):
            # upper triangle + diagonal: heatmap background
            face = cmap(norm(r))
        else:
            face = "#EEEEEE"

        ax_mat.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1,
                         facecolor=face, edgecolor="white", linewidth=0.55, zorder=1))

        # Upper triangle: rho values
        if i < j and np.isfinite(r):
            txt_c = "white" if abs(r) > 0.65 else "#222222"
            ax_mat.text(j, i, f"{r:.2f}", ha="center", va="center",
                        fontsize=5.4, color=txt_c, zorder=3)

        # Lower triangle: bubble correlation
        elif i > j and np.isfinite(r):
            q = qval.iloc[i, j]
            draw_bubble_cell(ax=ax_mat, i=i, j=j, r=r, q=q, cmap=cmap, norm=norm)

        # Diagonal: 1.00
        elif i == j and np.isfinite(r):
            ax_mat.text(j, i, "1.00", ha="center", va="center",
                        fontsize=5.3, color="white", zorder=3)

for s in ax_mat.spines.values():
    s.set_visible(False)

# ---- Left panel: group labels only, NO red brackets ----
ax_group.axis("off")
ax_group.set_xlim(0, 1)
ax_group.set_ylim(n - 0.5, -0.5)

# Compute group spans for text placement
start = 0
while start < n:
    g = groups[start]
    end = start
    while end + 1 < n and groups[end + 1] == g:
        end += 1
    ax_group.text(0.55, (start + end) / 2, g, rotation=90,
                  ha="center", va="center", fontsize=7, color="#555555")
    start = end + 1

# ---- VIF lollipop ----
ax_vif.set_ylim(n - 0.5, -0.5)
ax_vif.set_yticks(range(n))
ax_vif.set_yticklabels([])
ax_vif.set_title("VIF", fontsize=10, pad=8)
ax_vif.set_xlabel("Value", fontsize=8)
ax_vif.tick_params(axis="x", labelsize=7)
ax_vif.tick_params(axis="y", left=False, labelleft=False)
ax_vif.grid(axis="x", color="#DDDDDD", linewidth=0.6)
ax_vif.axvline(5, color="#888888", linestyle="--", linewidth=0.8)
ax_vif.axvline(10, color="#AAAAAA", linestyle=":", linewidth=0.8)

vif_lookup = vif.set_index("feature")
finite_vifs = vif_lookup["VIF"].replace([np.inf, -np.inf], np.nan).dropna()
xmax = max(10, min(30, finite_vifs.quantile(0.95) * 1.2 if len(finite_vifs) else 10))
ax_vif.set_xlim(0, xmax * 1.25)

for i, f in enumerate(features):
    if f not in vif_lookup.index:
        continue
    row = vif_lookup.loc[f]
    v = row["VIF"]
    if np.isfinite(v):
        plot_v = min(v, xmax)
        if v < 5:
            clr = "#BFC5CC"
        elif v < 10:
            clr = "#D9A441"
        else:
            clr = "#C44E52"
        ax_vif.hlines(i, 0, plot_v, color="#C8CDD3", linewidth=1.0)
        ax_vif.scatter(plot_v, i, s=24, color=clr, edgecolor="white", linewidth=0.4, zorder=3)
        lbl = f"{v:.1f}" if v <= xmax else f">{xmax:.0f}"
        ax_vif.text(plot_v + 0.25, i, lbl, va="center", fontsize=5.3)
    else:
        ax_vif.scatter(0.35, i, s=22, facecolor="white", edgecolor="#888888", linewidth=0.65)
        ax_vif.text(0.65, i, "ref.", va="center", fontsize=5.2, color="#666666")

for s in ["top", "right"]:
    ax_vif.spines[s].set_visible(False)

# ---- Colorbar ----
sm = plt.cm.ScalarMappable(norm=norm, cmap=cmap)
cb = plt.colorbar(sm, cax=ax_cb, orientation="horizontal")
cb.set_label("Spearman rank-correlation coefficient", fontsize=8)
cb.ax.tick_params(labelsize=7)

# ---- Save ----
for fmt in ["pdf", "svg", "png"]:
    fname = f"fig_hv_reg_spearman_vif_template_v3_bubble.{fmt}"
    fig.savefig(OUT_DIR / fname, bbox_inches="tight")

# ---- Caption ----
caption = """Figure Sx. Spearman rank-correlation diagnostic for the HV regression descriptor subset. The upper triangle reports Spearman rho values colour-coded by magnitude and sign, whereas the lower triangle shows bubble correlations, with bubble size proportional to |rho| and colour indicating the sign and magnitude of the rank correlation. Significance stars are based on FDR-adjusted q-values (*** q<0.001, ** q<0.01, * q<0.05). The right panel reports variance inflation factor (VIF) values as a linear multicollinearity diagnostic; dashed and dotted reference lines mark VIF=5 and VIF=10, respectively. Features marked as "ref." were excluded from VIF calculation due to near-deterministic composition constraints. This descriptor-space diagnostic is used to inspect the structure of the HV regression feature subset and does not modify feature selection, surrogate models, or downstream candidate scoring."""
(OUT_DIR / "FIGURE_CAPTION_DRAFT_v3_bubble.txt").write_text(caption)

# ---- README ----
readme = """# HV regression Spearman-VIF v3 bubble version

Changes from v2 scatter:
- lower triangle changed from rank-normalized scatter to bubble correlation;
- red group brackets removed (group labels retained in grey);
- upper triangle Spearman rho heatmap retained;
- VIF lollipop panel retained;
- top x-axis labels retained;
- display labels retained from v2;
- no feature selection, model, candidate prediction, T1--T5 score, Pareto rank, profile score, or VC selection was modified.
"""
(OUT_DIR / "README_v3_bubble.md").write_text(readme)

print(f"V3 bubble figure saved to {OUT_DIR}", flush=True)
