"""
UMAP coverage figure for S4.1 dataset coverage.
Isolated venv: .venv_hea_umap_py310 (numpy 1.26.4, numba 0.59.1, umap-learn 0.5.5)
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
import umap.umap_ as umap

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig4_dataset_coverage_single_panels"
AUDIT = ROOT / "manuscript/workflow_audits/s4_1_umap_repair_20260606"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 8, "axes.titlesize": 10, "axes.labelsize": 8,
    "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.linewidth": 0.8, "figure.facecolor": "white", "axes.facecolor": "white",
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
FEATURES_BASE = ["Fe","Co","Ni","Cr","Al","Ti"]
TASK_COLORS = {
    "HV regression": "#4C72B0", "HV-high": "#5B8DB8",
    "YS-high": "#8172B3", "UTS-high": "#6E6BA8",
    "EL-good": "#55A868", "phase-risk": "#DD8452",
}

def load_task(task, path):
    df = pd.read_csv(ROOT / path)
    out = pd.DataFrame()
    for el in FEATURES_BASE:
        col = f"at_frac_{el}"
        if col in df.columns:
            out[el] = pd.to_numeric(df[col], errors="coerce") * 100
    out["task"] = task
    out = out.dropna(subset=FEATURES_BASE)
    out = out[(out[FEATURES_BASE] >= 0).all(axis=1)]
    out["Al+Ti"] = out["Al"] + out["Ti"]
    out["Al/Ti"] = np.where(out["Ti"] > 0, out["Al"] / out["Ti"], np.nan)
    out["Ni/(Al+Ti)"] = np.where(out["Al+Ti"] > 0, out["Ni"] / out["Al+Ti"], np.nan)
    out = out.replace([np.inf, -np.inf], np.nan)
    out = out.dropna(subset=["Al+Ti","Al/Ti","Ni/(Al+Ti)"])
    return out

all_task = []
for task, path in TASK_FILES.items():
    all_task.append(load_task(task, path))
records = pd.concat(all_task, ignore_index=True)
FEATURES = FEATURES_BASE + ["Al+Ti","Al/Ti","Ni/(Al+Ti)"]

# Unique compositions with task membership
rounded = records.copy()
for c in FEATURES_BASE:
    rounded[c] = rounded[c].round(4)
records["comp_key"] = rounded[FEATURES_BASE].astype(str).agg("|".join, axis=1)
task_membership = records.groupby("comp_key")["task"].apply(lambda x: sorted(set(x))).reset_index()
unique = records.drop_duplicates("comp_key").copy()
unique = unique.merge(task_membership, on="comp_key", suffixes=("","_all"))
unique["task_membership"] = unique["task_all"].apply(lambda xs: ";".join(xs))

# Task-balanced: up to 200 unique compositions per task
balanced_list = []
rng = np.random.default_rng(42)
for task in TASK_FILES:
    sub = records[records["task"]==task].drop_duplicates("comp_key").copy()
    n = min(200, len(sub))
    idx = rng.choice(sub.index.to_numpy(), size=n, replace=False)
    balanced_list.append(sub.loc[idx])
balanced = pd.concat(balanced_list, ignore_index=True)

# UMAP
def run_embedding(df, label):
    X = df[FEATURES].to_numpy(dtype=float)
    Xs = StandardScaler().fit_transform(X)
    reducer = umap.UMAP(n_neighbors=15, min_dist=0.1, metric="euclidean",
                        random_state=42, transform_seed=42, n_components=2,
                        init="spectral", low_memory=True)
    emb = reducer.fit_transform(Xs)
    out = df.copy()
    out["UMAP1"] = emb[:,0]; out["UMAP2"] = emb[:,1]
    out.to_csv(AUDIT / f"Fig4_source_umap_{label}.csv", index=False)
    return out

unique_emb = run_embedding(unique, "unique")
balanced_emb = run_embedding(balanced, "task_balanced")

# Facet plots
def plot_facets(df, label, background_df=None):
    tasks = list(TASK_FILES.keys())
    fig, axes = plt.subplots(2, 3, figsize=(10.5, 7.2))
    axes = axes.ravel()
    bg = background_df if background_df is not None else df
    for ax, task in zip(axes, tasks):
        ax.scatter(bg["UMAP1"], bg["UMAP2"], s=7, c="#D5DCE3", alpha=0.35, linewidths=0)
        if label == "unique":
            mask = df["task_membership"].str.contains(task, regex=False)
            sub = df[mask]
        else:
            sub = df[df["task"]==task]
        ax.scatter(sub["UMAP1"], sub["UMAP2"], s=10, c=TASK_COLORS[task], alpha=0.72, linewidths=0)
        ax.set_title(task, fontsize=10, fontweight="bold")
        ax.set_xlabel("UMAP 1"); ax.set_ylabel("UMAP 2")
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    fig.tight_layout()
    for ext in ["pdf","svg","png"]:
        fig.savefig(OUT / f"fig4_umap_coverage_{label}.{ext}", dpi=600, bbox_inches="tight")
    plt.close(fig)

plot_facets(unique_emb, "unique")
plot_facets(balanced_emb, "task_balanced", background_df=unique_emb)

# Overlay single panel
fig, ax = plt.subplots(figsize=(6.2, 5.2))
ax.scatter(unique_emb["UMAP1"], unique_emb["UMAP2"], s=7, c="#D5DCE3", alpha=0.3, linewidths=0)
for task in TASK_FILES:
    mask = unique_emb["task_membership"].str.contains(task, regex=False)
    ax.scatter(unique_emb[["UMAP1","UMAP2"]].loc[mask]["UMAP1"],
               unique_emb[["UMAP1","UMAP2"]].loc[mask]["UMAP2"],
               s=10, c=TASK_COLORS[task], alpha=0.65, label=task, linewidths=0)
ax.set_xlabel("UMAP 1"); ax.set_ylabel("UMAP 2")
ax.legend(frameon=False, fontsize=8, loc="best")
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
for ext in ["pdf","svg","png"]:
    fig.savefig(OUT / f"fig4_umap_coverage_overlay_unique.{ext}", dpi=600, bbox_inches="tight")
plt.close(fig)

with open(AUDIT / "UMAP_RUN_SUMMARY.md", "w") as f:
    f.write("# UMAP run summary\n\n")
    f.write("Environment: isolated venv .venv_hea_umap_py310\n")
    f.write("- numpy 1.26.4, scipy 1.11.4, sklearn 1.3.2, numba 0.59.1, llvmlite 0.42.0, pynndescent 0.5.13, umap-learn 0.5.5\n\n")
    f.write("Input: Fe, Co, Ni, Cr, Al, Ti (at.%), Al+Ti, Al/Ti, Ni/(Al+Ti)\n")
    f.write("UMAP: n_neighbors=15, min_dist=0.1, metric=euclidean, random_state=42, init=spectral, low_memory=True\n")
    f.write(f"Unique compositions: {len(unique_emb)}\n")
    f.write(f"Task-balanced records: {len(balanced_emb)}\n")
    f.write("\nUMAP is qualitative coverage visualization, not quantitative composition distance.\n")
    f.write("No model, candidate, T1-T5, Pareto, profile, or VC artifacts modified.\n")

print("UMAP figures generated successfully.", flush=True)
