"""
Phase-risk UMAP coverage — run in isolated venv .venv_hea_umap_py310.
Generates overall label-count UMAP and label-wise facet UMAPs.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
import umap.umap_ as umap

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig4_dataset_architecture_single_panels"
AUDIT = ROOT / "manuscript/workflow_audits/s4_1_dataset_architecture_fig4_20260608"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.linewidth": 0.8, "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.dpi": 600, "savefig.bbox": "tight", "svg.fonttype": "none",
})

PHASE_LABELS = ["FCC_present","BCC_present","SS_present","IM_present",
                "B2_present","L12_present","Laves_present","Sigma_present","unknown_phase"]

def savefig(fig, name):
    for ext in ["pdf","svg","png"]:
        fig.savefig(OUT / f"{name}.{ext}", dpi=600, bbox_inches="tight")
    plt.close(fig)

# Load phase-risk data
df = pd.read_csv(ROOT / "data/releases/phase_risk_internal.csv")
out = pd.DataFrame()
for el in ["Fe","Co","Ni","Cr","Al","Ti"]:
    col = f"at_frac_{el}"
    if col in df.columns:
        out[el] = pd.to_numeric(df[col], errors="coerce") * 100
out = out.dropna(subset=["Fe","Co","Ni","Cr","Al","Ti"])
out = out[(out[["Fe","Co","Ni","Cr","Al","Ti"]]>=0).all(axis=1)]
out["Al+Ti"] = out["Al"]+out["Ti"]
out["Al/Ti"] = np.where(out["Ti"]>0, out["Al"]/out["Ti"], np.nan)
out["Ni/(Al+Ti)"] = np.where(out["Al+Ti"]>0, out["Ni"]/out["Al+Ti"], np.nan)
out["log1p_Al/Ti"] = np.log1p(out["Al/Ti"])
out["log1p_Ni/(Al+Ti)"] = np.log1p(out["Ni/(Al+Ti)"])
out = out.replace([np.inf, -np.inf], np.nan)
out = out.dropna(subset=["Al+Ti","Al/Ti","Ni/(Al+Ti)","log1p_Al/Ti","log1p_Ni/(Al+Ti)"])

# Unique comps
rounded = out[["Fe","Co","Ni","Cr","Al","Ti"]].round(4)
out["comp_key"] = rounded.astype(str).agg("|".join, axis=1)
unique = out.drop_duplicates("comp_key").copy()
unique_idx = unique.index
unique = unique.reset_index(drop=True)

# Add phase label counts and individual labels (from original df, matching unique indices)
for lab in PHASE_LABELS:
    if lab in df.columns:
        unique[lab] = df.loc[unique_idx, lab].fillna(0).astype(int).values
unique["n_labels"] = unique[PHASE_LABELS].sum(axis=1)

FEATURES = ["Fe","Co","Ni","Cr","Al","Ti","Al+Ti","log1p_Al/Ti","log1p_Ni/(Al+Ti)"]
X = unique[FEATURES].to_numpy(dtype=float)
Xs = StandardScaler().fit_transform(X)

reducer = umap.UMAP(n_neighbors=50, min_dist=0.05, metric="euclidean",
                    random_state=42, init="spectral", low_memory=True)
emb = reducer.fit_transform(Xs)
unique["UMAP1"] = emb[:,0]; unique["UMAP2"] = emb[:,1]
unique.to_csv(AUDIT / "Fig4_source_phase_umap_unique.csv", index=False)

# Overall label-count UMAP
fig, ax = plt.subplots(figsize=(5.8, 5.0))
sc = ax.scatter(unique["UMAP1"], unique["UMAP2"], s=5, c=unique["n_labels"],
                cmap="YlOrRd", alpha=0.75, edgecolor="none", rasterized=True)
cb = plt.colorbar(sc, ax=ax)
cb.set_label("Number of phase labels")
ax.set_xlabel("UMAP 1"); ax.set_ylabel("UMAP 2")
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
savefig(fig, "fig4_phase_umap_overall_label_count")

# Label-wise facet (2x3 grid for 9 labels)
label_summary = []
for li, lab in enumerate(PHASE_LABELS):
    n_pos = int(unique[lab].sum())
    prev = n_pos / len(unique)
    label_summary.append({"label": lab.replace("_present",""), "n": n_pos, "prevalence": prev})

    fig, axes = plt.subplots(3, 3, figsize=(10.5, 10.5))
    axes = axes.ravel()
    for ai, alab in enumerate(PHASE_LABELS):
        ax = axes[ai]
        ax.scatter(unique["UMAP1"], unique["UMAP2"], s=2, color="#D5DCE3", alpha=0.3, rasterized=True)
        pos = unique[unique[alab]==1]
        ax.scatter(pos["UMAP1"], pos["UMAP2"], s=5, color="#C44E52" if alab==lab else "#D5DCE3",
                   alpha=0.8 if alab==lab else 0.15, rasterized=True, edgecolor="none" if alab!=lab else "white",
                   linewidth=0.3 if alab==lab else 0)
        ax.set_title(alab.replace("_present",""), fontsize=8, fontweight="bold")
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_visible(False)
    fig.tight_layout()
    savefig(fig, f"fig4_phase_umap_{lab.replace('_present','')}")

# Single-label panels (individual files)
for lab in PHASE_LABELS:
    n_pos = int(unique[lab].sum())
    prev = n_pos / len(unique)
    fig, ax = plt.subplots(figsize=(5.0, 4.5))
    ax.scatter(unique["UMAP1"], unique["UMAP2"], s=3, color="#D5DCE3", alpha=0.35, rasterized=True)
    pos = unique[unique[lab]==1]
    ax.scatter(pos["UMAP1"], pos["UMAP2"], s=6, color="#C44E52", alpha=0.75, edgecolor="white", linewidth=0.3, rasterized=True)
    ax.set_title(f"{lab.replace('_present','')}  (n={n_pos}, prev={prev:.3f})", fontsize=9, fontweight="bold")
    ax.set_xlabel("UMAP 1"); ax.set_ylabel("UMAP 2")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    savefig(fig, f"fig4_phase_umap_{lab.replace('_present','')}")

pd.DataFrame(label_summary).to_csv(AUDIT / "Fig4_source_phase_umap_label_summary.csv", index=False)

# Facet grid of all labels
fig, axes = plt.subplots(3, 3, figsize=(11, 11))
axes = axes.ravel()
for ai, lab in enumerate(PHASE_LABELS):
    ax = axes[ai]
    ax.scatter(unique["UMAP1"], unique["UMAP2"], s=2, color="#D5DCE3", alpha=0.3, rasterized=True)
    pos = unique[unique[lab]==1]
    n_pos = int(unique[lab].sum()); prev = n_pos/len(unique)
    ax.scatter(pos["UMAP1"], pos["UMAP2"], s=4, color="#C44E52", alpha=0.75, edgecolor="white", linewidth=0.2, rasterized=True)
    ax.set_title(f"{lab.replace('_present','')} (n={n_pos})", fontsize=8, fontweight="bold")
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
fig.tight_layout()
savefig(fig, "fig4_phase_umap_labelwise_facets")

print("Phase-risk UMAP figures done.", flush=True)
