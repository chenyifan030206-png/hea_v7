"""
S4.1 single-panel figure generation — mechanism-coverage, PCA, PaCMAP, ridge,
waffle, lollipop. All use real release CSVs. No model/data changes.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
import pandas as pd
from pathlib import Path
import os, json

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
SRC_DIR = ROOT / "manuscript/workflow_audits/s4_1_dataset_coverage_fig4_20260605"
OUT_DIR = ROOT / "manuscript/latex/figures/fig4_dataset_coverage_single_panels"
AUDIT_DIR = ROOT / "manuscript/workflow_audits/s4_1_dataset_coverage_single_panels_20260606"
OUT_DIR.mkdir(parents=True, exist_ok=True)
AUDIT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 8, "axes.titlesize": 9, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.linewidth": 0.8, "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.dpi": 600, "savefig.bbox": "tight",
})

TASK_IDS = {
    "HV regression": "performance_hv_regression", "HV-high": "performance_hv_high_cls",
    "YS-high": "performance_ys_high_cls", "UTS-high": "performance_uts_high_cls",
    "EL-good": "performance_elong_good_cls", "phase-risk": "phase_risk_internal",
}
TASK_COLORS = {"HV regression":"#4C72B0","HV-high":"#5B8DB8",
               "YS-high":"#8172B3","UTS-high":"#6E6BA8",
               "EL-good":"#55A868","phase-risk":"#DD8452"}
ELEMENTS = ["Fe","Co","Ni","Cr","Al","Ti"]
THRESHOLDS = {"HV-high":586.0,"YS-high":1170.0,"UTS-high":1344.0,"EL-good":27.5}
PHASE_LABELS = ["FCC_present","BCC_present","SS_present","IM_present",
                "B2_present","L12_present","Laves_present","Sigma_present","unknown_phase"]
UMAP_FEATURES = ["Fe","Co","Ni","Cr","Al","Ti","Al+Ti","Al/Ti","Ni/(Al+Ti)"]

def save_fig(fig, name):
    for fmt in ["pdf","png","svg"]:
        fig.savefig(OUT_DIR / f"{name}.{fmt}", bbox_inches="tight")
        if fmt == "png": fig.savefig(AUDIT_DIR / f"{name}.{fmt}", bbox_inches="tight")
    plt.close(fig)

def load_features():
    """Load Fe,Co,Ni,Cr,Al,Ti,Al+Ti,Al/Ti,Ni/(Al+Ti) for all unique compositions."""
    all_comps = {}
    task_comp_sets = {}
    for tname, tid in TASK_IDS.items():
        rel = pd.read_csv(ROOT / "data/releases" / f"{tid}.csv")
        comps = {}
        for elem in ELEMENTS:
            col = f"at_frac_{elem}"
            if col in rel.columns:
                comps[elem] = pd.to_numeric(rel[col], errors="coerce") * 100
        for rn, expr in [("Al+Ti", lambda r: r["Al"]+r["Ti"]),
                          ("Al/Ti", lambda r: r["Al"]/r["Ti"].replace(0,np.nan)),
                          ("Ni/(Al+Ti)", lambda r: r["Ni"]/(r["Al"]+r["Ti"]).replace(0,np.nan))]:
            comps[rn] = expr(comps)
        Xf = pd.DataFrame(comps).dropna()
        # Unique only
        uniq = Xf.drop_duplicates()
        all_comps[tname] = uniq
        task_comp_sets[tname] = set(tuple(round(row[c],4) for c in UMAP_FEATURES) for _, row in uniq.iterrows())
    # All unique union
    all_uniq = pd.concat(all_comps.values()).drop_duplicates().reset_index(drop=True)
    return all_comps, all_uniq, task_comp_sets

def task_balanced_sample(all_comps, n_per_task=200):
    """Sample n_per_task from each task's unique comps, combine."""
    samples = []
    for tname, df in all_comps.items():
        n = min(n_per_task, len(df))
        samples.append(df.sample(n, random_state=42))
    return pd.concat(samples, ignore_index=True)

all_comps, all_uniq, task_comp_sets = load_features()
balanced = task_balanced_sample(all_comps, 200)

# ================================================================
# FIG 4A: Mechanism-coordinate coverage maps
# ================================================================
print("--- 4A: mechanism-coverage ---", flush=True)

for xvar, yvar, name in [("Al+Ti","Ni/(Al+Ti)","AlTi_NiRatio"),
                           ("Al/Ti","Al+Ti","AlTiRatio_AlTi")]:
    for version, data, label in [("unique", all_uniq, "unique"), ("balanced", balanced, "task-balanced")]:
        # Facet version
        fig, axes = plt.subplots(2, 3, figsize=(10.5, 7))
        axes = axes.flatten()
        tasks = list(TASK_IDS.keys())
        for idx, tname in enumerate(tasks):
            ax = axes[idx]
            # Background: all data in grey
            ax.scatter(data[xvar], data[yvar], s=0.5, color="#D0D5DC", alpha=0.4, rasterized=True)
            # Task overlay
            df = all_comps[tname]
            ax.scatter(df[xvar], df[yvar], s=1.5, color=TASK_COLORS[tname], alpha=0.7, rasterized=True)
            ax.set_xlabel(xvar); ax.set_ylabel(yvar)
            ax.set_title(tname, fontsize=8, fontweight="bold")
            ax.spines[["top","right"]].set_visible(False)
        fig.suptitle(f"Mechanism-coordinate coverage ({label})", fontweight="bold", y=1.01)
        save_fig(fig, f"fig4a_mechanism_coverage_{name}_{version}")

print("  4A done", flush=True)

# ================================================================
# FIG 4B: PCA coverage
# ================================================================
print("--- 4B: PCA ---", flush=True)
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

scaler = StandardScaler()
X_all_std = scaler.fit_transform(all_uniq[UMAP_FEATURES])
pca = PCA(n_components=2, random_state=42)
pca_emb = pca.fit_transform(X_all_std)
ev1, ev2 = pca.explained_variance_ratio_

# Add PCA coords to dataframes
all_uniq_pca = all_uniq.copy()
all_uniq_pca["PC1"] = pca_emb[:,0]; all_uniq_pca["PC2"] = pca_emb[:,1]
for tname in all_comps:
    Xt = scaler.transform(all_comps[tname][UMAP_FEATURES])
    et = pca.transform(Xt)
    all_comps[tname] = all_comps[tname].copy()
    all_comps[tname]["PC1"] = et[:,0]; all_comps[tname]["PC2"] = et[:,1]

for version, data in [("unique", all_uniq_pca)]:
    fig, axes = plt.subplots(2, 3, figsize=(10.5, 7))
    axes = axes.flatten()
    for idx, tname in enumerate(list(TASK_IDS.keys())):
        ax = axes[idx]
        ax.scatter(data["PC1"], data["PC2"], s=0.5, color="#D0D5DC", alpha=0.4, rasterized=True)
        df = all_comps[tname]
        ax.scatter(df["PC1"], df["PC2"], s=1.5, color=TASK_COLORS[tname], alpha=0.7, rasterized=True)
        ax.set_xlabel(f"PC1 ({ev1:.1%})"); ax.set_ylabel(f"PC2 ({ev2:.1%})")
        ax.set_title(tname, fontsize=8, fontweight="bold")
        ax.spines[["top","right"]].set_visible(False)
    fig.suptitle("PCA coverage (unique compositions)", fontweight="bold", y=1.01)
    save_fig(fig, f"fig4b_pca_coverage_{version}")

# Task-balanced PCA
X_bal_std = scaler.transform(balanced[UMAP_FEATURES])
bal_pca = pca.transform(X_bal_std)
balanced_pca = balanced.copy(); balanced_pca["PC1"] = bal_pca[:,0]; balanced_pca["PC2"] = bal_pca[:,1]
fig, axes = plt.subplots(2, 3, figsize=(10.5, 7))
axes = axes.flatten()
for idx, tname in enumerate(list(TASK_IDS.keys())):
    ax = axes[idx]
    ax.scatter(balanced_pca["PC1"], balanced_pca["PC2"], s=0.5, color="#D0D5DC", alpha=0.4, rasterized=True)
    df = all_comps[tname]
    Xt_s = scaler.transform(df[UMAP_FEATURES]); et_s = pca.transform(Xt_s)
    ax.scatter(et_s[:,0], et_s[:,1], s=1.5, color=TASK_COLORS[tname], alpha=0.7, rasterized=True)
    ax.set_xlabel(f"PC1 ({ev1:.1%})"); ax.set_ylabel(f"PC2 ({ev2:.1%})")
    ax.set_title(tname, fontsize=8, fontweight="bold")
    ax.spines[["top","right"]].set_visible(False)
fig.suptitle("PCA coverage (task-balanced, 200 per task)", fontweight="bold", y=1.01)
save_fig(fig, "fig4b_pca_coverage_task_balanced")
print("  4B done", flush=True)

# ================================================================
# FIG 4C: PaCMAP coverage
# ================================================================
print("--- 4C: PaCMAP ---", flush=True)
import pacmap
reducer_pm = pacmap.PaCMAP(random_state=42)
pm_emb = reducer_pm.fit_transform(X_all_std)
# PaCMAP: global embedding with task-colored overlay (single panel, not facet)
# Facet version requires per-task transform which PaCMAP doesn't support cleanly
all_uniq_pm = all_uniq.copy(); all_uniq_pm["PM1"] = pm_emb[:,0]; all_uniq_pm["PM2"] = pm_emb[:,1]
all_uniq_pm["task"] = None
# Assign task labels via exact composition match
for tname, df in all_comps.items():
    mask = all_uniq_pm.apply(lambda r: tuple(round(r[f],4) for f in UMAP_FEATURES) in task_comp_sets[tname], axis=1)
    all_uniq_pm.loc[mask, "task"] = tname

fig, ax = plt.subplots(figsize=(6.5, 5.5))
for tname in TASK_IDS:
    sub = all_uniq_pm[all_uniq_pm["task"] == tname]
    ax.scatter(sub["PM1"], sub["PM2"], s=2, color=TASK_COLORS[tname], alpha=0.6, label=tname, rasterized=True)
ax.set_xlabel("PaCMAP 1"); ax.set_ylabel("PaCMAP 2")
ax.set_title("PaCMAP coverage (unique compositions, all tasks)", fontweight="bold")
ax.legend(fontsize=6, frameon=False, markerscale=2, ncol=2)
ax.spines[["top","right"]].set_visible(False)
save_fig(fig, "fig4c_pacmap_coverage_unique")
print("  4C done", flush=True)

# ================================================================
# FIG 4E: Ridge target distributions
# ================================================================
print("--- 4E: Ridge target distributions ---", flush=True)

target_data = []
for tname in ["HV regression","YS-high","UTS-high","EL-good"]:
    rel = pd.read_csv(ROOT / "data/releases" / f"{TASK_IDS[tname]}.csv")
    vals = rel["target_value"].dropna()
    lbl = "HV" if "HV" in tname else ("YS (MPa)" if "YS" in tname else ("UTS (MPa)" if "UTS" in tname else "EL (%)"))
    target_data.append({"task": tname, "label": lbl, "values": vals, "threshold": THRESHOLDS.get(tname)})

fig, axes = plt.subplots(4, 1, figsize=(5.5, 6.5), sharex=False)
colors_ridge = ["#4C72B0","#8172B3","#6E6BA8","#55A868"]
for i, td in enumerate(target_data):
    ax = axes[i]
    vals = td["values"].to_numpy()
    # violin + jitter strip
    parts = ax.violinplot(vals, positions=[1], showmeans=False, showmedians=True,
                          widths=0.7)
    for pc in parts["bodies"]:
        pc.set_facecolor(colors_ridge[i]); pc.set_alpha(0.5)
    # jitter
    jitter = np.random.default_rng(42).uniform(-0.15, 0.15, len(vals))
    ax.scatter(np.ones(len(vals))+jitter, vals, s=3, color=colors_ridge[i], alpha=0.4)
    if td["threshold"]:
        ax.axhline(td["threshold"], color="#C44E52", lw=1.0, ls="--")
    ax.set_ylabel(td["label"])
    ax.set_title(f"{td['task']} (n={len(vals)})", fontsize=8, fontweight="bold", loc="left")
    ax.set_xticks([])
    ax.spines[["top","right","bottom"]].set_visible(False)
fig.suptitle("Target value distributions", fontweight="bold", y=1.01)
fig.tight_layout()
save_fig(fig, "fig4e_target_distribution_ridge")
print("  4E done", flush=True)

# ================================================================
# FIG 4F: Diverging stacked bar for binary label balance
# ================================================================
print("--- 4F: Binary label balance ---", flush=True)
bin_tasks = ["HV-high","YS-high","UTS-high","EL-good"]
bin_data = []
for tname in bin_tasks:
    rel = pd.read_csv(ROOT / "data/releases" / f"{TASK_IDS[tname]}.csv")
    y = rel["label"].fillna(0).astype(int)
    bin_data.append({"task": tname, "n_pos": int(y.sum()), "n_neg": int((1-y).sum()),
                     "pct_pos": y.mean()})

fig, ax = plt.subplots(figsize=(4.5, 2.2))
for i, bd in enumerate(bin_data):
    total = bd["n_pos"] + bd["n_neg"]
    pct_p = bd["n_pos"] / total
    pct_n = 1 - pct_p
    ax.barh(i, pct_n, color="#C8D5E8")
    ax.barh(i, pct_p, left=pct_n, color=colors_ridge[i])
    ax.text(pct_n/2, i, f'{bd["n_neg"]}', ha="center", va="center", fontsize=7)
    ax.text(pct_n + pct_p/2, i, f'{bd["n_pos"]}', ha="center", va="center", fontsize=7)
    ax.text(0.5, i-0.35, f'{pct_p:.0%} positive', ha="center", fontsize=6, color="#555555")
ax.set_yticks(range(4)); ax.set_yticklabels(bin_tasks)
ax.set_xlim(0,1); ax.set_xlabel("Fraction")
ax.set_title("Binary label balance", fontweight="bold")
ax.spines[["top","right"]].set_visible(False)
save_fig(fig, "fig4f_binary_label_balance_diverging")
print("  4F done", flush=True)

# ================================================================
# FIG 4G: Phase label prevalence lollipop
# ================================================================
print("--- 4G: Phase label prevalence ---", flush=True)
rel_pr = pd.read_csv(ROOT / "data/releases/phase_risk_internal.csv")
ph_rows = []
for lab in PHASE_LABELS:
    if lab in rel_pr.columns:
        cnt = int(rel_pr[lab].fillna(0).astype(int).sum())
        prev = cnt / len(rel_pr)
        ph_rows.append({"label": lab.replace("_present",""), "count": cnt, "prevalence": prev,
                        "low": prev < 0.10})
ph_df = pd.DataFrame(ph_rows).sort_values("prevalence", ascending=True)

fig, ax = plt.subplots(figsize=(4.5, 3.0))
for i, (_, row) in enumerate(ph_df.iterrows()):
    clr = "#BDBDBD" if row["low"] else ("#C09A3E" if row["label"] in ["SS","FCC","BCC","IM"] else "#8172B3")
    ax.plot([0, row["prevalence"]], [i, i], color="#C8CDD3", lw=1.5, zorder=1)
    ax.scatter(row["prevalence"], i, s=60, color=clr, edgecolor="white", linewidth=0.6, zorder=2)
    ax.text(row["prevalence"]+0.01, i, f'{row["prevalence"]:.3f} (n={row["count"]})', va="center", fontsize=6.5)
ax.set_yticks(range(len(ph_df))); ax.set_yticklabels(ph_df["label"])
ax.set_xlabel("Prevalence"); ax.set_xlim(0, max(ph_df["prevalence"])*1.25)
ax.set_title("Phase label prevalence", fontweight="bold")
ax.spines[["top","right"]].set_visible(False)
save_fig(fig, "fig4g_phase_label_prevalence_lollipop")
print("  4G done", flush=True)

# ================================================================
# Environment log
# ================================================================
with open(AUDIT_DIR / "ENVIRONMENT_LOG.txt", "w") as f:
    import sys
    f.write(f"python {sys.version}\n")
    f.write("umap: installed 0.5.12 but crashes at runtime (exit code 127, likely numba JIT conflict)\n")
    f.write("pacmap: 0.9.1, working\n")
    f.write("pca: sklearn, working\n")
    f.write("UMAP FAILED — replaced by PaCMAP and PCA\n")

# ================================================================
# Comparison summary
# ================================================================
with open(AUDIT_DIR / "FIG4_SINGLE_PANEL_COMPARISON.md", "w") as f:
    f.write("# Fig.4 Single Panel Comparison\n\n")
    f.write("## Generated panels\n\n")
    f.write("1. **Mechanism-coverage** (4A): Al+Ti vs Ni/(Al+Ti) and Al/Ti vs Al+Ti — unique + task-balanced versions, 2x3 facet\n")
    f.write("   - Pros: directly interpretable chemistry; maps to precipitation-window narrative\n")
    f.write("   - Cons: 2D projection only; may miss multi-element interactions\n")
    f.write("   - **Recommended for main Fig.4 panel**\n\n")
    f.write("2. **PCA coverage** (4B): PC1/PC2 from 9 chemistry features — unique + task-balanced versions\n")
    f.write("   - Pros: captures linear variance structure; stable; explained variance annotated\n")
    f.write("   - Cons: linear projection; may not separate clusters well\n")
    f.write("   - **Recommended as SI or backup**\n\n")
    f.write("3. **PaCMAP coverage** (4C): nonlinear embedding — unique only\n")
    f.write("   - Pros: better cluster separation than PCA; stable with random_state\n")
    f.write("   - Cons: less interpretable axes; may be unstable across runs\n")
    f.write("   - **Recommended as SI alternative to UMAP**\n\n")
    f.write("4. **Ridge target distributions** (4E): violin + jitter for HV/YS/UTS/EL\n")
    f.write("   - Pros: shows full distribution shape; threshold lines visible\n")
    f.write("   - **Recommended for main Fig.4**\n\n")
    f.write("5. **Diverging binary balance** (4F): stacked horizontal bars\n")
    f.write("   - Pros: compact; shows imbalance clearly\n")
    f.write("   - **Recommended for main Fig.4 or SI**\n\n")
    f.write("6. **Phase prevalence lollipop** (4G): dot chart with counts\n")
    f.write("   - Pros: shows prevalence ranking; highlights low-prevalence labels\n")
    f.write("   - **Recommended for main Fig.4**\n\n")
    f.write("## Data bias note\n")
    f.write("Phase-risk has 4957 samples vs 530-1067 for other tasks. All coverage maps use unique compositions or task-balanced sampling to avoid phase-risk dominating the visualization.\n\n")
    f.write("## Recommended Fig.4 composition\n")
    f.write("(a) Mechanism-coverage Al+Ti vs Ni/(Al+Ti) unique — 2x3 facet\n")
    f.write("(b) Ridge target distributions\n")
    f.write("(c) Diverging binary label balance\n")
    f.write("(d) Phase label prevalence lollipop\n")
    f.write("PCA/PaCMAP → SI\n")

print(f"\nAll done. {AUDIT_DIR}", flush=True)
