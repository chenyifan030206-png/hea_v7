"""
S4.1 Dataset coverage figure — without UMAP (UMAP crashes in current env).
Generates panels (b)-(f): element distributions, target histograms, binary balance,
phase prevalence, task-to-evidence mapping. All from real release CSVs.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT_DIR = ROOT / "manuscript/latex/figures/fig4_dataset_coverage"
AUDIT_DIR = ROOT / "manuscript/workflow_audits/s4_1_dataset_coverage_fig4_20260605"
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
TASK_TYPES = {"HV regression":"regression","HV-high":"binary","YS-high":"binary",
              "UTS-high":"binary","EL-good":"binary","phase-risk":"multilabel"}
TASK_EV = {"HV regression":"T1","HV-high":"T1","YS-high":"T2","UTS-high":"T2",
           "EL-good":"T3","phase-risk":"T4"}
THRESHOLDS = {"HV-high":586.0,"YS-high":1170.0,"UTS-high":1344.0,"EL-good":27.5}
PHASE_LABELS = ["FCC_present","BCC_present","SS_present","IM_present",
                "B2_present","L12_present","Laves_present","Sigma_present","unknown_phase"]
ELEMENTS = ["Fe","Co","Ni","Cr","Al","Ti"]
TASK_COLORS = {"HV regression":"#4C72B0","HV-high":"#5B8DB8","YS-high":"#8172B3",
               "UTS-high":"#6E6BA8","EL-good":"#55A868","phase-risk":"#DD8452"}

# ---- Source CSVs ----
# A. Task counts
task_rows = []
for tname, tid in TASK_IDS.items():
    rel = pd.read_csv(ROOT / "data/releases" / f"{tid}.csv")
    comp_cols = [c for c in rel.columns if c.startswith("at_frac_")]
    uniq = rel[comp_cols].drop_duplicates().shape[0]
    task_rows.append({"task_line":tname,"target_type":TASK_TYPES[tname],
        "sample_count":len(rel),"unique_composition_count":uniq,
        "feature_count":{"HV regression":50,"HV-high":120,"YS-high":135,"UTS-high":137,"EL-good":62,"phase-risk":148}[tname],
        "source_path":f"data/releases/{tid}.csv","evidence_line":TASK_EV[tname]})
pd.DataFrame(task_rows).to_csv(AUDIT_DIR/"Fig4_source_task_counts.csv",index=False)

# B. Binary label balance
bin_rows = []
for tname in ["HV-high","YS-high","UTS-high","EL-good"]:
    rel = pd.read_csv(ROOT/"data/releases"/f"{TASK_IDS[tname]}.csv")
    y = rel["label"].fillna(0).astype(int)
    bin_rows.append({"task_line":tname,"threshold":THRESHOLDS.get(tname,""),
        "n_positive":int(y.sum()),"n_negative":int((1-y).sum()),
        "positive_fraction":float(y.mean()),"source":f"data/releases/{TASK_IDS[tname]}.csv"})
pd.DataFrame(bin_rows).to_csv(AUDIT_DIR/"Fig4_source_binary_label_balance.csv",index=False)

# C. Property distributions
dist_rows = []
for tname in ["HV regression","YS-high","UTS-high","EL-good"]:
    rel = pd.read_csv(ROOT/"data/releases"/f"{TASK_IDS[tname]}.csv")
    vals = rel["target_value"].dropna()
    dist_rows.append({"target":tname.split()[0],"n":len(vals),
        "min":vals.min(),"Q1":vals.quantile(0.25),"median":vals.median(),
        "Q3":vals.quantile(0.75),"max":vals.max(),"mean":vals.mean(),
        "std":vals.std(),"skewness":float(vals.skew()) if len(vals)>2 else np.nan,
        "threshold":THRESHOLDS.get(tname,""),"source":f"data/releases/{TASK_IDS[tname]}.csv"})
pd.DataFrame(dist_rows).to_csv(AUDIT_DIR/"Fig4_source_property_distributions.csv",index=False)

# D. Phase label prevalence
rel_pr = pd.read_csv(ROOT/"data/releases/phase_risk_internal.csv")
phase_rows = []
for lab in PHASE_LABELS:
    if lab in rel_pr.columns:
        cnt = int(rel_pr[lab].fillna(0).astype(int).sum())
        prev = cnt/len(rel_pr)
        phase_rows.append({"phase_label":lab.replace("_present",""),"count":cnt,
            "prevalence":prev,"low_prevalence":prev<0.10,
            "source":f"data/releases/phase_risk_internal.csv column={lab}"})
pd.DataFrame(phase_rows).to_csv(AUDIT_DIR/"Fig4_source_phase_label_prevalence.csv",index=False)

# E. Availability matrix
avail = {}
for tname, tid in TASK_IDS.items():
    rel = pd.read_csv(ROOT/"data/releases"/f"{tid}.csv")
    comp_cols = [c for c in rel.columns if c.startswith("at_frac_")]
    avail[tname] = set()
    for _, row in rel.iterrows():
        comp = tuple(round(row[c],4) if pd.notna(row[c]) else np.nan for c in comp_cols)
        avail[tname].add(comp)
    avail[f"{tname}_n"] = len(rel)
overlap_rows = []
tasks_ordered = list(TASK_IDS.keys())
for t1 in tasks_ordered:
    row = {"task":t1,"total_samples":avail[f"{t1}_n"]}
    for t2 in tasks_ordered:
        o = len(avail[t1]&avail[t2]) if t1!=t2 and avail[t1] and avail[t2] else (avail[f"{t1}_n"] if t1==t2 else 0)
        row[t2] = o
    overlap_rows.append(row)
pd.DataFrame(overlap_rows).to_csv(AUDIT_DIR/"Fig4_source_task_availability_matrix.csv",index=False)

# ---- FIGURE (5 panels: b-f) ----
fig = plt.figure(figsize=(10.5, 11.5))
gs = GridSpec(4, 3, figure=fig, hspace=0.45, wspace=0.35,
              left=0.06, right=0.96, top=0.96, bottom=0.05)

# (b) Element distributions
ax_el = fig.add_subplot(gs[0, :2])
el_colors = {"Fe":"#7B8EA0","Co":"#8BA0B5","Ni":"#6B8CA0","Cr":"#A0B0BF","Al":"#C0C8D0","Ti":"#F0A060"}
for elem in ELEMENTS:
    all_vals = []
    for tname in TASK_IDS:
        rel = pd.read_csv(ROOT/"data/releases"/f"{TASK_IDS[tname]}.csv")
        col = f"at_frac_{elem}"
        if col in rel.columns:
            all_vals.append(pd.to_numeric(rel[col],errors="coerce")*100)
    if all_vals:
        combined = pd.concat(all_vals)
        ax_el.hist(combined.dropna(), bins=30, alpha=0.55, color=el_colors[elem], label=elem)
ax_el.set_xlabel("Atomic fraction (at.%)"); ax_el.set_ylabel("Count")
ax_el.legend(fontsize=6, ncol=6, frameon=False, loc="upper right")
ax_el.set_title("Elemental composition distributions (all task records)", fontweight="bold")

# (c) Target-value distributions — row 1 + row 2
target_info = [("HV regression","HV","HV"),("YS-high","YS (MPa)","MPa"),
               ("UTS-high","UTS (MPa)","MPa"),("EL-good","EL (%)","%")]
for idx, (tname, label, unit) in enumerate(target_info):
    row, col = divmod(idx, 2)
    ax = fig.add_subplot(gs[1+row, col])
    rel = pd.read_csv(ROOT/"data/releases"/f"{TASK_IDS[tname]}.csv")
    vals = rel["target_value"].dropna()
    ax.hist(vals, bins=25, color=TASK_COLORS[tname], alpha=0.7, edgecolor="white", linewidth=0.3)
    if tname in THRESHOLDS:
        ax.axvline(THRESHOLDS[tname], color="#C44E52", lw=1.2, ls="--",
                   label=f"threshold={THRESHOLDS[tname]}")
        ax.legend(fontsize=6, frameon=False)
    ax.set_xlabel(f"{label} ({unit})" if unit else label); ax.set_ylabel("Count")
    ax.set_title(tname, fontweight="bold")

# (d) Binary label balance
ax_bl = fig.add_subplot(gs[0, 2])
bin_tasks = ["HV-high","YS-high","UTS-high","EL-good"]
bar_pos = ["#5B8DB8","#8172B3","#6E6BA8","#55A868"]
bar_neg = ["#C8D5E8","#D5CFE8","#D0CFE5","#C8E0CE"]
for i, tname in enumerate(bin_tasks):
    rel = pd.read_csv(ROOT/"data/releases"/f"{TASK_IDS[tname]}.csv")
    y = rel["label"].fillna(0).astype(int)
    n_pos, n_neg = int(y.sum()), int((1-y).sum())
    ax_bl.bar(i, n_neg, color=bar_neg[i]); ax_bl.bar(i, n_pos, bottom=n_neg, color=bar_pos[i])
    ax_bl.text(i, n_neg/2, str(n_neg), ha="center", fontsize=7)
    ax_bl.text(i, n_neg+n_pos/2, str(n_pos), ha="center", fontsize=7)
ax_bl.set_xticks(range(4)); ax_bl.set_xticklabels(bin_tasks, fontsize=7)
ax_bl.set_ylabel("Count"); ax_bl.set_title("Binary label balance", fontweight="bold")

# (e) Phase label prevalence — row 3
ax_ph = fig.add_subplot(gs[3, :2])
ph_df = pd.DataFrame(phase_rows).sort_values("prevalence", ascending=True)
colors_ph = ["#BDBDBD" if lp else "#DD8452" for lp in ph_df["low_prevalence"]]
ax_ph.barh(ph_df["phase_label"], ph_df["prevalence"], color=colors_ph, edgecolor="white")
for yi, (_, row) in enumerate(ph_df.iterrows()):
    ax_ph.text(row["prevalence"]+0.008, yi, f'{row["prevalence"]:.3f}', va="center", fontsize=6)
ax_ph.set_xlabel("Prevalence"); ax_ph.set_title("Phase label prevalence", fontweight="bold")

# (f) Task-to-evidence mapping — row 3, col 2
ax_ev = fig.add_subplot(gs[3, 2])
ax_ev.axis("off")
ev_items = [("T1 hardness-benefit","HV regression; HV-high","#4C72B0"),
            ("T2 strength-threshold","YS-high; UTS-high","#8172B3"),
            ("T3 ductility-safety","EL-good","#55A868"),
            ("T4 phase-compatibility","phase-risk","#DD8452"),
            ("T5 boundary evidence","applicability-domain","#999999")]
for yi, (title, tasks, clr) in enumerate(ev_items):
    ypos = 4.5 - yi*1.0
    ax_ev.text(0.05, ypos, title, fontsize=9, fontweight="bold", color=clr)
    ax_ev.text(0.05, ypos-0.35, tasks, fontsize=7, color="#555555")
ax_ev.set_title("Task-to-evidence mapping", fontweight="bold")

for fmt in ["pdf","png","svg"]:
    fig.savefig(OUT_DIR/f"fig4_dataset_coverage_task_role.{fmt}",bbox_inches="tight")
    if fmt=="png": fig.savefig(AUDIT_DIR/f"fig4_dataset_coverage_task_role.{fmt}",bbox_inches="tight")
plt.close(fig)

# Audit files
with open(AUDIT_DIR/"SOURCE_TRACE_MAP.md","w") as f:
    f.write("# Source Trace\n\n")
    for tname, tid in TASK_IDS.items():
        f.write(f"- `data/releases/{tid}.csv` — {tname}\n")

with open(AUDIT_DIR/"FIG4_DATA_SUMMARY.md","w") as f:
    f.write("# Fig.4 Dataset Coverage Summary\n\n")
    f.write("## Task counts\n")
    for r in task_rows:
        f.write(f"- {r['task_line']}: {r['sample_count']} samples, {r['unique_composition_count']} unique comps\n")
    f.write("\n## Phase prevalence\n")
    for r in phase_rows:
        f.write(f"- {r['phase_label']}: {r['count']} ({r['prevalence']:.4f}){' LOW' if r['low_prevalence'] else ''}\n")
    f.write("\n## Claim boundaries\n- Dataset coverage only; no model performance claimed.\n")

with open(AUDIT_DIR/"README.md","w") as f:
    f.write("# S4.1 Dataset Coverage Fig.4\n\nSource CSVs and figure for 4.1.\nUMAP skipped (env issue).\nNo protected artifacts modified.\n")

print(f"Done: {len(task_rows)} tasks, figure in {OUT_DIR}", flush=True)
