"""
S4.1 Dataset coverage and task-role support figure — source CSVs + UMAP + figure.
Reads real project release CSVs. No model/data changes.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np
import pandas as pd
import os, json
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT_DIR = ROOT / "manuscript" / "latex" / "figures" / "fig4_dataset_coverage"
AUDIT_DIR = ROOT / "manuscript" / "workflow_audits" / "s4_1_dataset_coverage_fig4_20260605"
OUT_DIR.mkdir(parents=True, exist_ok=True)
AUDIT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 8, "axes.titlesize": 9, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.linewidth": 0.8, "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.dpi": 600, "savefig.bbox": "tight",
})

# ---- Task config ----
TASK_IDS = {
    "HV regression": "performance_hv_regression",
    "HV-high": "performance_hv_high_cls",
    "YS-high": "performance_ys_high_cls",
    "UTS-high": "performance_uts_high_cls",
    "EL-good": "performance_elong_good_cls",
    "phase-risk": "phase_risk_internal",
}
TASK_TYPES = {
    "HV regression": "regression", "HV-high": "binary", "YS-high": "binary",
    "UTS-high": "binary", "EL-good": "binary", "phase-risk": "multilabel",
}
TASK_EVIDENCE = {
    "HV regression": "T1", "HV-high": "T1",
    "YS-high": "T2", "UTS-high": "T2",
    "EL-good": "T3", "phase-risk": "T4",
}
THRESHOLDS = {
    "HV-high": 586.0, "YS-high": 1170.0, "UTS-high": 1344.0, "EL-good": 27.5,
}
PHASE_LABELS = ["FCC_present","BCC_present","SS_present","IM_present",
                "B2_present","L12_present","Laves_present","Sigma_present","unknown_phase"]
ELEMENTS = ["Fe","Co","Ni","Cr","Al","Ti"]

# ---- A. Fig4_source_task_counts.csv ----
task_rows = []
for tname, tid in TASK_IDS.items():
    rel = pd.read_csv(ROOT / "data/releases" / f"{tid}.csv")
    uniq_comp = rel[[c for c in rel.columns if c.startswith("at_frac_")]].drop_duplicates().shape[0]
    task_rows.append({
        "task_line": tname, "target_type": TASK_TYPES[tname],
        "sample_count": len(rel), "unique_composition_count": uniq_comp,
        "feature_count": {"HV regression": 50, "HV-high": 120, "YS-high": 135,
                          "UTS-high": 137, "EL-good": 62, "phase-risk": 148}[tname],
        "source_path": f"data/releases/{tid}.csv",
        "evidence_line": TASK_EVIDENCE[tname],
    })
pd.DataFrame(task_rows).to_csv(AUDIT_DIR / "Fig4_source_task_counts.csv", index=False)

# ---- B. Fig4_source_binary_label_balance.csv ----
bin_rows = []
for tname in ["HV-high","YS-high","UTS-high","EL-good"]:
    tid = TASK_IDS[tname]
    rel = pd.read_csv(ROOT / "data/releases" / f"{tid}.csv")
    y = rel["label"].fillna(0).astype(int)
    bin_rows.append({
        "task_line": tname, "threshold": THRESHOLDS.get(tname,""),
        "n_positive": int(y.sum()), "n_negative": int((1-y).sum()),
        "positive_fraction": float(y.mean()),
        "source": f"data/releases/{tid}.csv column=label",
    })
pd.DataFrame(bin_rows).to_csv(AUDIT_DIR / "Fig4_source_binary_label_balance.csv", index=False)

# ---- C. Fig4_source_property_distributions.csv ----
dist_rows = []
target_map = {"HV regression": "target_value", "YS-high": "target_value",
              "UTS-high": "target_value", "EL-good": "target_value"}
for tname, col in target_map.items():
    tid = TASK_IDS[tname]
    rel = pd.read_csv(ROOT / "data/releases" / f"{tid}.csv")
    vals = rel[col].dropna()
    dist_rows.append({
        "target": tname.split()[0], "n": len(vals),
        "min": vals.min(), "Q1": vals.quantile(0.25), "median": vals.median(),
        "Q3": vals.quantile(0.75), "max": vals.max(),
        "mean": vals.mean(), "std": vals.std(),
        "skewness": float(vals.skew()) if len(vals) > 2 else np.nan,
        "threshold": THRESHOLDS.get(tname if tname in THRESHOLDS else "", ""),
        "source": f"data/releases/{tid}.csv",
    })
pd.DataFrame(dist_rows).to_csv(AUDIT_DIR / "Fig4_source_property_distributions.csv", index=False)

# ---- D. Fig4_source_phase_label_prevalence.csv ----
rel_pr = pd.read_csv(ROOT / "data/releases/phase_risk_internal.csv")
phase_rows = []
for lab in PHASE_LABELS:
    if lab in rel_pr.columns:
        cnt = int(rel_pr[lab].fillna(0).astype(int).sum())
        prev = cnt / len(rel_pr)
        phase_rows.append({
            "phase_label": lab.replace("_present",""),
            "count": cnt, "prevalence": prev,
            "low_prevalence": prev < 0.10,
            "source": f"data/releases/phase_risk_internal.csv column={lab}",
        })
pd.DataFrame(phase_rows).to_csv(AUDIT_DIR / "Fig4_source_phase_label_prevalence.csv", index=False)

# ---- E. Fig4_source_task_availability_matrix.csv ----
avail = {}
for tname, tid in TASK_IDS.items():
    rel = pd.read_csv(ROOT / "data/releases" / f"{tid}.csv")
    comp_cols = [c for c in rel.columns if c.startswith("at_frac_")]
    avail[tname] = set()
    for _, row in rel.iterrows():
        comp = tuple(round(row[c], 4) if pd.notna(row[c]) else np.nan for c in comp_cols)
        avail[tname].add(comp)
    avail[f"{tname}_n"] = len(rel)

overlap_rows = []
tasks_ordered = list(TASK_IDS.keys())
for i, t1 in enumerate(tasks_ordered):
    row = {"task": t1, "total_samples": avail[f"{t1}_n"]}
    for j, t2 in enumerate(tasks_ordered):
        if i == j:
            row[t2] = avail[f"{t1}_n"]
        else:
            overlap = len(avail[t1] & avail[t2]) if avail[t1] and avail[t2] else 0
            row[t2] = overlap
    overlap_rows.append(row)
pd.DataFrame(overlap_rows).to_csv(AUDIT_DIR / "Fig4_source_task_availability_matrix.csv", index=False)

# ---- F. UMAP embedding ----
try:
    import umap
    HAS_UMAP = True
except ImportError:
    HAS_UMAP = False
    print("WARNING: umap not installed; skipping UMAP embedding")

if HAS_UMAP:
    all_data = []
    task_labels_umap = []
    for tname, tid in TASK_IDS.items():
        rel = pd.read_csv(ROOT / "data/releases" / f"{tid}.csv")
        fs = {}
        for elem in ELEMENTS:
            col = f"at_frac_{elem}"
            if col in rel.columns:
                fs[elem] = pd.to_numeric(rel[col], errors="coerce") * 100
        if "Al" in fs and "Ti" in fs:
            fs["Al+Ti"] = fs["Al"] + fs["Ti"]
            fs["Al/Ti"] = fs["Al"] / fs["Ti"].replace(0, np.nan)
        if "Ni" in fs:
            fs["Ni/(Al+Ti)"] = fs["Ni"] / (fs["Al"] + fs["Ti"]).replace(0, np.nan)
        Xf = pd.DataFrame(fs).dropna()
        all_data.append(Xf)
        task_labels_umap.extend([tname] * len(Xf))
    X_umap = pd.concat(all_data, ignore_index=True)
    X_std = StandardScaler().fit_transform(X_umap)
    reducer = umap.UMAP(random_state=42, n_neighbors=15, min_dist=0.1, metric="euclidean")
    embedding = reducer.fit_transform(X_std)
    umap_df = pd.DataFrame(embedding, columns=["UMAP1","UMAP2"])
    umap_df["task"] = task_labels_umap
    umap_df.to_csv(AUDIT_DIR / "Fig4_source_umap_embedding.csv", index=False)
    umap_params = "random_state=42, n_neighbors=15, min_dist=0.1, metric=euclidean"
else:
    umap_df = pd.DataFrame({"UMAP1":[],"UMAP2":[],"task":[]})
    umap_params = "umap not available"

# ---- FIGURE ----
fig = plt.figure(figsize=(10.5, 12.5))
gs = GridSpec(4, 3, figure=fig, hspace=0.45, wspace=0.35,
              left=0.06, right=0.96, top=0.96, bottom=0.04)

# Colors
TASK_COLORS = {
    "HV regression": "#4C72B0", "HV-high": "#5B8DB8",
    "YS-high": "#8172B3", "UTS-high": "#6E6BA8",
    "EL-good": "#55A868", "phase-risk": "#DD8452",
}

# (a) UMAP — 2x3 facets
if HAS_UMAP and len(umap_df) > 0:
    umap_tasks = ["HV regression","HV-high","YS-high","UTS-high","EL-good","phase-risk"]
    for idx, tname in enumerate(umap_tasks):
        ax = fig.add_subplot(gs[0, idx % 3])
        sub = umap_df[umap_df["task"]!=tname]
        ax.scatter(sub["UMAP1"], sub["UMAP2"], s=1, color="#D0D5DC", alpha=0.3, rasterized=True)
        sub2 = umap_df[umap_df["task"]==tname]
        ax.scatter(sub2["UMAP1"], sub2["UMAP2"], s=2, color=TASK_COLORS[tname], alpha=0.7, rasterized=True)
        ax.set_title(tname, fontsize=8, fontweight="bold")
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_visible(False)

# (b) Element distributions — histograms
elem_data = {}
for tname, tid in TASK_IDS.items():
    rel = pd.read_csv(ROOT / "data/releases" / f"{tid}.csv")
    elem_data[tname] = {}
    for elem in ELEMENTS:
        col = f"at_frac_{elem}"
        if col in rel.columns:
            elem_data[tname][elem] = pd.to_numeric(rel[col], errors="coerce") * 100

ax_el = fig.add_subplot(gs[1, :2])
el_colors = {"Fe":"#7B8EA0","Co":"#8BA0B5","Ni":"#6B8CA0","Cr":"#A0B0BF","Al":"#C0C8D0","Ti":"#9098A5"}
for i, elem in enumerate(ELEMENTS):
    all_vals = []
    for tname in elem_data:
        if elem in elem_data[tname]:
            all_vals.append(elem_data[tname][elem])
    if all_vals:
        combined = pd.concat(all_vals)
        ax_el.hist(combined.dropna(), bins=30, alpha=0.55, color=el_colors[elem], label=elem)
ax_el.set_xlabel("Atomic fraction (at.%)"); ax_el.set_ylabel("Count")
ax_el.legend(fontsize=6, ncol=6, frameon=False, loc="upper right")
ax_el.set_title("Elemental composition distributions", fontweight="bold")

# (c) Target-value distributions
target_names = {"HV regression": ("HV", "HV"), "YS-high": ("YS (MPa)", "MPa"),
                "UTS-high": ("UTS (MPa)", "MPa"), "EL-good": ("EL (%)", "%")}
for idx, (tname, (label, unit)) in enumerate(target_names.items()):
    ax = fig.add_subplot(gs[2, idx % 4] if idx < 4 else gs[2, 3])
    tid = TASK_IDS[tname]
    rel = pd.read_csv(ROOT / "data/releases" / f"{tid}.csv")
    vals = rel["target_value"].dropna() if "target_value" in rel.columns else rel["label"].dropna()
    ax.hist(vals, bins=25, color=TASK_COLORS[tname], alpha=0.7, edgecolor="white", linewidth=0.3)
    if tname in THRESHOLDS:
        ax.axvline(THRESHOLDS[tname], color="#C44E52", lw=1.2, ls="--")
    ax.set_xlabel(f"{label} ({unit})" if unit else label)
    ax.set_ylabel("Count")
    ax.set_title(tname, fontweight="bold")

# (d) Binary label balance
ax_bl = fig.add_subplot(gs[1, 2])
bin_tasks = ["HV-high","YS-high","UTS-high","EL-good"]
bar_colors_pos = ["#5B8DB8","#8172B3","#6E6BA8","#55A868"]
bar_colors_neg = ["#C8D5E8","#D5CFE8","#D0CFE5","#C8E0CE"]
x_pos = np.arange(len(bin_tasks))
for i, tname in enumerate(bin_tasks):
    tid = TASK_IDS[tname]
    rel = pd.read_csv(ROOT / "data/releases" / f"{tid}.csv")
    y = rel["label"].fillna(0).astype(int)
    n_pos, n_neg = int(y.sum()), int((1-y).sum())
    ax_bl.bar(i, n_neg, color=bar_colors_neg[i], label="negative" if i==0 else "")
    ax_bl.bar(i, n_pos, bottom=n_neg, color=bar_colors_pos[i], label="positive" if i==0 else "")
    ax_bl.text(i, n_neg/2, f"{n_neg}", ha="center", fontsize=7)
    ax_bl.text(i, n_neg + n_pos/2, f"{n_pos}", ha="center", fontsize=7)
ax_bl.set_xticks(x_pos); ax_bl.set_xticklabels(bin_tasks, fontsize=7)
ax_bl.set_ylabel("Count"); ax_bl.set_title("Binary label balance", fontweight="bold")
ax_bl.legend(fontsize=6, frameon=False)

# (e) Phase label prevalence
ax_ph = fig.add_subplot(gs[3, :2])
ph_df = pd.DataFrame(phase_rows).sort_values("prevalence", ascending=True)
colors_ph = ["#BDBDBD" if lp else "#DD8452" for lp in ph_df["low_prevalence"]]
ax_ph.barh(ph_df["phase_label"], ph_df["prevalence"], color=colors_ph, edgecolor="white")
for yi, (_, row) in enumerate(ph_df.iterrows()):
    ax_ph.text(row["prevalence"]+0.008, yi, f'{row["prevalence"]:.3f}', va="center", fontsize=6)
ax_ph.set_xlabel("Prevalence"); ax_ph.set_title("Phase label prevalence", fontweight="bold")

# (f) Task-to-evidence mapping
ax_ev = fig.add_subplot(gs[3, 2])
ax_ev.axis("off")
ev_lines = {
    "T1 hardness-benefit": ["HV regression", "HV-high"],
    "T2 strength-threshold": ["YS-high", "UTS-high"],
    "T3 ductility-safety": ["EL-good"],
    "T4 phase-compatibility": ["phase-risk"],
    "T5 boundary evidence": ["(applicability-domain)"],
}
ev_colors = {"T1":"#4C72B0","T2":"#8172B3","T3":"#55A868","T4":"#DD8452","T5":"#999999"}
y = 5
for ev_label, tasks in ev_lines.items():
    t_key = ev_label.split()[0]
    ax_ev.text(0.05, y, ev_label, fontsize=9, fontweight="bold", color=ev_colors[t_key], va="center")
    ax_ev.text(0.05, y-0.35, "  ← ".join(tasks), fontsize=7, color="#555555", va="center")
    y -= 1.0
ax_ev.set_title("Task-to-evidence mapping", fontweight="bold")

for fmt in ["pdf","png","svg"]:
    fig.savefig(OUT_DIR / f"fig4_dataset_coverage_task_role.{fmt}", bbox_inches="tight")
    fig.savefig(AUDIT_DIR / f"fig4_dataset_coverage_task_role.{fmt}", bbox_inches="tight")
plt.close(fig)

# ---- SOURCE_TRACE_MAP ----
with open(AUDIT_DIR / "SOURCE_TRACE_MAP.md", "w") as f:
    f.write("# Source Trace Map\n\n")
    for src in ["data/releases/performance_hv_regression.csv","data/releases/performance_hv_high_cls.csv",
                "data/releases/performance_ys_high_cls.csv","data/releases/performance_uts_high_cls.csv",
                "data/releases/performance_elong_good_cls.csv","data/releases/phase_risk_internal.csv",
                "manuscript/workflow_audits/_ml_gap_closure_execution_v1/02_TASK_STATISTICS_FINAL_TABLE.csv"]:
        f.write(f"- `{src}`\n")

# ---- FIG4_DATA_SUMMARY ----
with open(AUDIT_DIR / "FIG4_DATA_SUMMARY.md", "w") as f:
    f.write("# Fig.4 Dataset Coverage Data Summary\n\n")
    f.write("## Panel (a): UMAP projection\n")
    f.write(f"Features: Fe, Co, Ni, Cr, Al, Ti, Al+Ti, Al/Ti, Ni/(Al+Ti)\n")
    f.write(f"UMAP params: {umap_params}\n")
    f.write("Note: UMAP is qualitative; point distance is not a quantitative composition metric.\n\n")
    f.write(f"## Task counts\n")
    for row in task_rows:
        f.write(f"- {row['task_line']}: {row['sample_count']} samples, {row['unique_composition_count']} unique comps, {row['feature_count']} features\n")
    f.write(f"\n## Phase label prevalence\n")
    for row in phase_rows:
        f.write(f"- {row['phase_label']}: {row['count']} ({row['prevalence']:.4f}){' LOW' if row['low_prevalence'] else ''}\n")
    f.write("\n## Claim boundaries\n")
    f.write("- This figure describes dataset coverage and task-role support only.\n")
    f.write("- No model performance, candidate discovery, or experimental conclusion is claimed.\n")
    f.write("- Phase labels with prevalence < 0.10 are flagged as low-prevalence.\n")

# ---- README ----
with open(AUDIT_DIR / "README.md", "w") as f:
    f.write("# S4.1 Dataset Coverage Fig.4 Audit\n\n")
    f.write("Prepared source CSVs and figure assets for Section 4.1 dataset coverage and task-role support.\n")
    f.write("No model, candidate, T1-T5, Pareto, profile, or VC artifacts modified.\n")

print(f"Done. Outputs in {AUDIT_DIR}", flush=True)
print(f"Figure in {OUT_DIR}", flush=True)
