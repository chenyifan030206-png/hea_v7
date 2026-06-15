"""UMAP v2 panels — run in .venv_hea_umap_py310"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
import umap.umap_ as umap

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig4_dataset_coverage_single_panels_v2"
AUDIT = ROOT / "manuscript/workflow_audits/s4_1_dataset_coverage_fig4_v2"

plt.rcParams.update({
    "font.family": "Times New Roman", "mathtext.fontset": "stix",
    "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none",
    "font.size": 9, "axes.labelsize": 9,
    "axes.linewidth": 1.0, "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.dpi": 600, "savefig.bbox": "tight",
})

TASK_FILES = {
    "HV regression": "data/releases/performance_hv_regression.csv",
    "HV-high": "data/releases/performance_hv_high_cls.csv",
    "YS-high": "data/releases/performance_ys_high_cls.csv",
    "UTS-high": "data/releases/performance_uts_high_cls.csv",
    "EL-good": "data/releases/performance_elong_good_cls.csv",
    "phase-risk": "data/releases/phase_risk_internal.csv",
}
TCOL = {"HV regression":"#4C72B0","HV-high":"#7FB3D5","YS-high":"#8172B2",
        "UTS-high":"#6F6AAE","EL-good":"#55A868","phase-risk":"#DD8452"}
ELEMENTS = ["Fe","Co","Ni","Cr","Al","Ti"]
FEATURES = ELEMENTS + ["Al+Ti","log1p_Al/Ti","log1p_Ni/(Al+Ti)"]

def savefig(fig, name):
    for ext in ["pdf","svg","png"]:
        fig.savefig(OUT / f"{name}.{ext}", dpi=600, bbox_inches="tight")
    plt.close(fig)

# Load data
all_data = []
for task, path in TASK_FILES.items():
    df = pd.read_csv(ROOT / path)
    out = pd.DataFrame()
    for el in ELEMENTS:
        col = f"at_frac_{el}"
        if col in df.columns: out[el] = pd.to_numeric(df[col], errors="coerce") * 100
    out["task"] = task
    out = out.dropna(subset=ELEMENTS)
    out = out[(out[ELEMENTS]>=0).all(axis=1)]
    out["Al+Ti"] = out["Al"]+out["Ti"]
    out["Al/Ti"] = np.where(out["Ti"]>0, out["Al"]/out["Ti"], np.nan)
    out["Ni/(Al+Ti)"] = np.where(out["Al+Ti"]>0, out["Ni"]/out["Al+Ti"], np.nan)
    out["log1p_Al/Ti"] = np.log1p(out["Al/Ti"])
    out["log1p_Ni/(Al+Ti)"] = np.log1p(out["Ni/(Al+Ti)"])
    out = out.replace([np.inf, -np.inf], np.nan)
    out = out.dropna(subset=FEATURES)
    all_data.append(out)
df_all = pd.concat(all_data, ignore_index=True)
round_df = df_all[ELEMENTS].round(4)
df_all["comp_key"] = round_df.astype(str).agg("|".join, axis=1)
membership = df_all.groupby("comp_key")["task"].apply(lambda s: sorted(set(s))).reset_index()
unique_df = df_all.drop_duplicates("comp_key").copy()
unique_df = unique_df.merge(membership, on="comp_key", suffixes=("","_all"))
unique_df["task_membership"] = unique_df["task_all"].apply(lambda xs: ";".join(xs))

# UMAP
X = unique_df[FEATURES].to_numpy(dtype=float)
Xs = StandardScaler().fit_transform(X)
reducer = umap.UMAP(n_neighbors=30, min_dist=0.08, metric="euclidean", random_state=42,
                    init="spectral", low_memory=True)
emb = reducer.fit_transform(Xs)
unique_df["UMAP1"] = emb[:,0]; unique_df["UMAP2"] = emb[:,1]

# Task membership overlay
fig, ax = plt.subplots(figsize=(5.8, 5.2))
ax.scatter(unique_df["UMAP1"], unique_df["UMAP2"], s=5, c="#D8DEE6", alpha=0.5, linewidths=0, rasterized=True)
for task, clr in TCOL.items():
    mask = unique_df["task_membership"].str.contains(task, regex=False)
    sub = unique_df[mask]
    ax.scatter(sub["UMAP1"], sub["UMAP2"], s=8, c=clr, alpha=0.65, linewidths=0, rasterized=True, label=task)
ax.legend(frameon=False, fontsize=7.5, loc="lower left")
ax.set_xlabel("UMAP 1"); ax.set_ylabel("UMAP 2")
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
savefig(fig, "fig4_umap_task_membership_v2")

# Al+Ti color
fig, ax = plt.subplots(figsize=(5.8, 5.2))
sc = ax.scatter(unique_df["UMAP1"], unique_df["UMAP2"], s=5, c=unique_df["Al+Ti"],
                cmap="YlOrRd", alpha=0.7, linewidths=0, rasterized=True)
cb = plt.colorbar(sc, ax=ax); cb.set_label("Al+Ti (at.%)", fontsize=8)
ax.set_xlabel("UMAP 1"); ax.set_ylabel("UMAP 2")
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
savefig(fig, "fig4_umap_AlTi_sum_v2")

# Ni/(Al+Ti) color
fig, ax = plt.subplots(figsize=(5.8, 5.2))
sc = ax.scatter(unique_df["UMAP1"], unique_df["UMAP2"], s=5, c=unique_df["log1p_Ni/(Al+Ti)"],
                cmap="viridis", alpha=0.7, linewidths=0, rasterized=True)
cb = plt.colorbar(sc, ax=ax); cb.set_label("log(1+Ni/(Al+Ti))", fontsize=8)
ax.set_xlabel("UMAP 1"); ax.set_ylabel("UMAP 2")
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
savefig(fig, "fig4_umap_Ni_AlTi_ratio_v2")

# Save
unique_df.to_csv(AUDIT / "Fig4_source_umap_v2.csv", index=False)
print("UMAP v2 done.", flush=True)
