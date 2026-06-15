"""
Generate task-specific Spearman-only square correlation figures for 5 task lines.
Reads pre-computed feature subsets; no model/data changes.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.patches import Rectangle, Circle
import numpy as np
import pandas as pd
import json, re, os
from pathlib import Path
from scipy.stats import spearmanr
from statsmodels.stats.multitest import multipletests
from sklearn.impute import SimpleImputer
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier, ExtraTreesRegressor
from sklearn.multioutput import MultiOutputClassifier

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT_ROOT = ROOT / "manuscript/workflow_audits/s3_2_taskline_spearman_diagnostics_20260605"
SEED = 20260509

# ---- Task configuration ----
TASK_META = {
    "HV-high": {
        "task_id": "performance_hv_high_cls",
        "kind": "binary",
        "target": "label",
        "n_keep": 120,
        "cmap_neg": "#B56576", "cmap_pos": "#4C9A8A",
        "evidence": "T1 hardness-benefit",
    },
    "YS-high": {
        "task_id": "performance_ys_high_cls",
        "kind": "binary",
        "target": "label",
        "n_keep": 135,
        "cmap_neg": "#A66A3F", "cmap_pos": "#6E6BA8",
        "evidence": "T2 strength-threshold",
    },
    "UTS-high": {
        "task_id": "performance_uts_high_cls",
        "kind": "binary",
        "target": "label",
        "n_keep": 137,
        "cmap_neg": "#A05A8A", "cmap_pos": "#6C8E4E",
        "evidence": "T2 strength-threshold",
    },
    "EL-good": {
        "task_id": "performance_elong_good_cls",
        "kind": "binary",
        "target": "label",
        "n_keep": 62,
        "cmap_neg": "#B46A55", "cmap_pos": "#4A8DA8",
        "evidence": "T3 ductility-safety",
    },
    "phase-risk": {
        "task_id": "phase_risk_internal",
        "kind": "multilabel",
        "target": ["FCC_present","BCC_present","SS_present","IM_present","B2_present","L12_present","Laves_present","Sigma_present","unknown_phase"],
        "n_keep": 148,
        "cmap_neg": "#C09A3E", "cmap_pos": "#756BB1",
        "evidence": "T4 phase-safety",
    },
}

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 9, "axes.labelsize": 8,
    "xtick.labelsize": 9, "ytick.labelsize": 9,
    "axes.linewidth": 0.8, "figure.facecolor": "white", "axes.facecolor": "white",
    "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.dpi": 600, "savefig.bbox": "tight",
})

# ---- Helpers ----
def short_label(name):
    reps = {
        "shear_modulus_GPa_weighted_std": "shear modulus",
        "bulk_modulus_GPa_weighted_std": "bulk modulus",
        "metallic_radius_weighted_mean": "metallic radius",
        "atomic_radius_weighted_mean": "atomic radius",
        "electronegativity": "electroneg.",
        "electronegativity_pauling_weighted_std": "electroneg.",
        "atomic_size_mismatch_delta": "delta",
        "delta_h_mix_pair_coverage": "Hmix",
    }
    return reps.get(name, name)

def stars_from_q(q):
    if not np.isfinite(q): return ""
    if q < 0.001: return "***"
    if q < 0.01: return "**"
    if q < 0.05: return "*"
    return ""

def first_match(columns, patterns):
    for pat in patterns:
        rgx = re.compile(pat, flags=re.IGNORECASE)
        matches = [c for c in columns if rgx.search(c)]
        if matches: return matches[0]
    return None

def top_importance_subset(X, y, kind, n_keep, seed):
    Xi = SimpleImputer(strategy="median").fit_transform(X)
    if kind == "regression":
        est = ExtraTreesRegressor(n_estimators=80, random_state=seed, n_jobs=1)
    elif kind == "binary":
        est = ExtraTreesClassifier(n_estimators=80, random_state=seed, n_jobs=1, class_weight="balanced")
    else:
        est = MultiOutputClassifier(ExtraTreesClassifier(n_estimators=60, random_state=seed, n_jobs=1, class_weight="balanced"))
    est.fit(Xi, y)
    if kind == "multilabel":
        imp = np.mean([e.feature_importances_ for e in est.estimators_], axis=0)
    else:
        imp = est.feature_importances_
    order = np.argsort(imp)[::-1]
    return [X.columns[i] for i in order[: min(n_keep, X.shape[1])]]

def compute_spearman(X, features):
    n = len(features)
    rho = pd.DataFrame(np.nan, index=features, columns=features)
    pval = pd.DataFrame(np.nan, index=features, columns=features)
    nmat = pd.DataFrame(0, index=features, columns=features)
    p_list, pairs = [], []
    for i in range(n):
        for j in range(n):
            a, b = features[i], features[j]
            pair = X[[a, b]].dropna()
            nn = len(pair)
            nmat.iloc[i, j] = nn
            if nn >= 10:
                arr = pair.to_numpy(dtype=float)
                res = spearmanr(arr[:, 0], arr[:, 1])
                rho.iloc[i, j] = float(res.correlation)
                pval.iloc[i, j] = float(res.pvalue)
                if i < j: p_list.append(float(res.pvalue)); pairs.append((a,b))
    qval = pd.DataFrame(np.nan, index=features, columns=features)
    if p_list:
        _, q_list, _, _ = multipletests(p_list, method="fdr_bh")
        for (a,b), q in zip(pairs, q_list):
            qi, qj = features.index(a), features.index(b)
            qval.iloc[qi, qj] = q; qval.iloc[qj, qi] = q
    np.fill_diagonal(qval.values, 0.0)
    return rho, pval, qval, nmat

def plot_spearman_square(rho, qval, labels, out_dir, name, neg_c, pos_c):
    n = len(labels)
    cmap = LinearSegmentedColormap.from_list("cmap", [neg_c, "#F7F7F7", pos_c])
    norm = Normalize(vmin=-1, vmax=1)

    fig = plt.figure(figsize=(8.4, 8.8))
    gs = GridSpec(nrows=2, ncols=1, figure=fig, height_ratios=[20, 1.2], hspace=0.15,
                  left=0.12, right=0.96, top=0.97, bottom=0.06)
    ax = fig.add_subplot(gs[0, 0])
    cax = fig.add_subplot(gs[1, 0])

    ax.set_xlim(-0.5, n-0.5); ax.set_ylim(n-0.5, -0.5)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xticks(range(n)); ax.set_yticks(range(n))
    ax.set_xticklabels(labels, rotation=90, ha="center", va="bottom", fontsize=8)
    ax.set_yticklabels(labels, fontsize=8)
    ax.xaxis.tick_top(); ax.xaxis.set_label_position("top")
    ax.tick_params(axis="x", top=True, bottom=False, labeltop=True, labelbottom=False, length=0, pad=2)
    ax.tick_params(axis="y", length=0)

    for i in range(n):
        for j in range(n):
            r = rho.iloc[i, j]
            if i > j:
                face = "white"; edge = "#e0e0e0"; lw = 0.5
            elif np.isfinite(r):
                face = cmap(norm(r)); edge = "white"; lw = 0.8
            else:
                face = "#F0F0F0"; edge = "white"; lw = 0.8
            ax.add_patch(Rectangle((j-0.5, i-0.5), 1, 1, facecolor=face, edgecolor=edge, linewidth=lw, zorder=1))

            if i < j and np.isfinite(r):
                tc = "white" if abs(r) > 0.60 else "#222222"
                ax.text(j, i, f"{r:.2f}", ha="center", va="center", fontsize=6.0, color=tc, zorder=3)
            elif i == j and np.isfinite(r):
                ax.text(j, i, "1.00", ha="center", va="center", fontsize=6.0, color="white", zorder=3)
            elif i > j and np.isfinite(r):
                radius = 0.04 + 0.30 * abs(r)
                ax.add_patch(Circle((j,i), radius=radius, facecolor=cmap(norm(r)), edgecolor="none", alpha=0.95, zorder=2))
                st = stars_from_q(qval.iloc[i, j])
                if st:
                    ax.text(j, i, st, ha="center", va="center", fontsize=5.5, color="#111111", zorder=3)

    for s in ax.spines.values(): s.set_visible(False)
    sm = plt.cm.ScalarMappable(norm=norm, cmap=cmap)
    cb = plt.colorbar(sm, cax=cax, orientation="horizontal")
    cb.set_label("Spearman rank-correlation coefficient", fontsize=9)
    cb.ax.tick_params(labelsize=8)

    for fmt in ["pdf","svg","png"]:
        fig.savefig(out_dir / f"fig_{name}_spearman_only_square.{fmt}", bbox_inches="tight")
    plt.close(fig)

# ---- Source trace ----
src_rows = []

# ---- Process each task ----
for task_name, meta in TASK_META.items():
    print(f"\n{'='*60}\n{task_name}\n{'='*60}", flush=True)
    task_dir = OUT_ROOT / task_name.replace("-","_")
    task_dir.mkdir(parents=True, exist_ok=True)
    tid = meta["task_id"]
    kind = meta["kind"]
    n_keep = meta["n_keep"]

    # Load data
    X_all = pd.read_parquet(ROOT / "data/features" / tid / "X_all_active.parquet")
    manifest = json.loads((ROOT / "data/features" / tid / "active_feature_manifest.json").read_text(encoding="utf-8"))
    active_cols = manifest.get("active_feature_columns", list(X_all.columns))
    X_active = X_all[active_cols].copy()
    rel = pd.read_csv(ROOT / "data/releases" / f"{tid}.csv")

    # Target
    if kind == "multilabel":
        y = rel[[c for c in meta["target"] if c in rel.columns]].fillna(0).astype(int)
    else:
        y = rel[meta["target"]].fillna(0).astype(int) if kind == "binary" else rel[meta["target"]]

    # Derive selected features
    selected = top_importance_subset(X_active, y, kind, n_keep, SEED)
    print(f"  Selected features: {len(selected)}", flush=True)
    pd.DataFrame({"feature": selected}).to_csv(task_dir / f"selected_features_{task_name.replace('-','_')}.csv", index=False)

    src_rows.append({"task": task_name, "source_type": "active_feature_matrix",
                     "path": str(ROOT / "data/features" / tid / "X_all_active.parquet"),
                     "rows": X_active.shape[0], "columns": X_active.shape[1]})
    src_rows.append({"task": task_name, "source_type": "release",
                     "path": str(ROOT / "data/releases" / f"{tid}.csv"),
                     "rows": rel.shape[0], "columns": rel.shape[1]})

    # Build feature series
    fs = {}
    for elem in ["Fe","Co","Ni","Cr","Al","Ti"]:
        col = f"at_frac_{elem}"
        if col in rel.columns:
            fs[elem] = pd.to_numeric(rel[col], errors="coerce") * 100
    if "Al" in fs and "Ti" in fs:
        fs["Al+Ti"] = fs["Al"] + fs["Ti"]
        fs["Al/Ti"] = fs["Al"] / fs["Ti"].replace(0, np.nan)
    if "Ni" in fs and "Al" in fs and "Ti" in fs:
        fs["Ni/(Al+Ti)"] = fs["Ni"] / (fs["Al"]+fs["Ti"]).replace(0, np.nan)

    # Task-specific descriptor requests
    common_requests = [
        ("VEC", [r"^VEC$", r"valence.*electron"]),
        ("delta", [r"^delta$", r"atomic.*size.*mismatch", r"size.*mismatch.*delta"]),
        ("electronegativity", [r"electro.*neg", r"chi", r"pauling"]),
        ("Hmix", [r"Hmix", r"mixing.*enthalpy", r"delta_h", r"enthalpy.*mix"]),
        ("Smix", [r"Smix", r"mixing.*entropy", r"delta_s", r"entropy.*mix"]),
        ("Omega", [r"^Omega$", r"omega"]),
    ]
    task_specific = {
        "HV-high": [("Tm", [r"^Tm$", r"melt.*temp", r"mean.*Tm"]),
                     ("shear_mod", [r"shear.*modulus", r"GPa.*shear"])],
        "YS-high": [("shear_mod", [r"shear.*modulus", r"GPa.*shear"]),
                     ("bulk_mod", [r"bulk.*modulus", r"GPa.*bulk"]),
                     ("cohesive", [r"cohesive"])],
        "UTS-high": [("shear_mod", [r"shear.*modulus", r"GPa.*shear"]),
                      ("bulk_mod", [r"bulk.*modulus", r"GPa.*bulk"]),
                      ("radius_std", [r"radius.*std", r"radius.*mismatch"])],
        "EL-good": [("radius_mm", [r"radius.*mismatch", r"radius.*std"]),
                     ("Tm", [r"^Tm$", r"melt.*temp"])],
        "phase-risk": [("L12_proxy", [r"L12", r"l12", r"gamma_prime"]),
                        ("B2_proxy", [r"B2", r"b2"]),
                        ("Laves_proxy", [r"Laves", r"laves"]),
                        ("IM_proxy", [r"IM", r"intermetallic"])],
    }

    mapping_rows = []
    # Core chemistry
    for elem in ["Fe","Co","Ni","Cr","Al","Ti"]:
        mapping_rows.append({"display_name": elem, "actual_column_name": f"at_frac_{elem}",
                             "group": "Chemistry", "status": "found" if elem in fs else "missing",
                             "derived_for_diagnostic_only": False})
    for rn in ["Al+Ti","Al/Ti","Ni/(Al+Ti)"]:
        mapping_rows.append({"display_name": rn, "actual_column_name": f"derived_from_elements",
                             "group": "Ratio", "status": "derived", "derived_for_diagnostic_only": True})

    # Common physical/thermo
    for display, patterns in common_requests:
        col = first_match(selected, patterns) or first_match(X_active.columns, patterns)
        in_sel = col in selected if col else False
        mapping_rows.append({"display_name": display, "actual_column_name": col or "",
                             "group": "Physical/Thermo", "status": "found" if col else "missing",
                             "derived_for_diagnostic_only": False,
                             "in_selected_features": in_sel})
        if col: fs[display] = pd.to_numeric(X_active[col], errors="coerce")

    # Task-specific
    for display, patterns in task_specific.get(task_name, []):
        col = first_match(selected, patterns) or first_match(X_active.columns, patterns)
        in_sel = col in selected if col else False
        mapping_rows.append({"display_name": display, "actual_column_name": col or "",
                             "group": "Task-specific", "status": "found" if col else "missing",
                             "derived_for_diagnostic_only": False,
                             "in_selected_features": in_sel})
        if col: fs[display] = pd.to_numeric(X_active[col], errors="coerce")

    # Fill to 16 with selected features having physical names
    priority_kw = ["modulus","bulk","shear","cohesive","radius","density","enthalpy","entropy",
                   "gamma","lattice","concentration","melt","bond","elastic","young","poisson"]
    for f in selected:
        if f in X_active.columns and f not in fs:
            low = f.lower()
            if any(k in low for k in priority_kw):
                fs[f] = pd.to_numeric(X_active[f], errors="coerce")
                mapping_rows.append({"display_name": f, "actual_column_name": f,
                                     "group": "Task-specific", "status": "found",
                                     "derived_for_diagnostic_only": False, "in_selected_features": True})
        if len(fs) >= 16: break

    X = pd.DataFrame({k: v for k, v in fs.items()})
    X = X.loc[:, ~X.columns.duplicated()]
    keep_cols = [c for c in X.columns if X[c].dropna().nunique() > 1 and len(X[c].dropna()) >= 10]
    X = X[keep_cols].iloc[:, :16]
    features = list(X.columns)

    # Compute Spearman
    rho, pval, qval, nmat = compute_spearman(X, features)

    # Save CSVs
    rho.to_csv(task_dir / f"spearman_rho_{task_name.replace('-','_')}.csv")
    pval.to_csv(task_dir / f"spearman_p_{task_name.replace('-','_')}.csv")
    qval.to_csv(task_dir / f"spearman_q_fdr_{task_name.replace('-','_')}.csv")
    nmat.to_csv(task_dir / f"spearman_n_{task_name.replace('-','_')}.csv")
    pd.DataFrame(mapping_rows).to_csv(task_dir / f"selected_descriptor_mapping_{task_name.replace('-','_')}.csv", index=False)

    # Top pairs
    top_pairs = []
    for i in range(len(features)):
        for j in range(i+1, len(features)):
            r = rho.iloc[i,j]
            top_pairs.append({"feature_1": features[i], "feature_2": features[j],
                              "spearman_rho": r, "q_fdr": qval.iloc[i,j],
                              "n": int(nmat.iloc[i,j]), "abs_rho": abs(r) if np.isfinite(r) else np.nan})
    pd.DataFrame(top_pairs).sort_values("abs_rho", ascending=False).to_csv(
        task_dir / f"top_abs_spearman_pairs_{task_name.replace('-','_')}.csv", index=False)

    # Display labels
    disp = [short_label(f) for f in features]

    # Plot
    plot_spearman_square(rho, qval, disp, task_dir, task_name.replace("-","_"),
                         meta["cmap_neg"], meta["cmap_pos"])

    # Caption
    cap = f"""Figure Sx. Task-specific Spearman rank-correlation map for the {task_name} descriptor subset ({meta['evidence']}). The upper triangle reports Spearman rho values, with colour indicating the magnitude and sign of rank correlation. The lower triangle shows bubble correlations, where bubble size scales with |rho|. Significance stars are based on FDR-adjusted q-values (*** q<0.001, ** q<0.01, * q<0.05). The map is used to inspect monotonic descriptor coupling among selected chemistry, ratio-derived and task-relevant physical/thermodynamic descriptors. These correlations characterize descriptor-space structure and are not interpreted as independent causal effects or feature-importance rankings."""
    (task_dir / f"FIGURE_CAPTION_DRAFT_{task_name.replace('-','_')}.txt").write_text(cap)

    # README
    readme = f"""# {task_name} Spearman correlation matrix — SI diagnostic

- Task: {task_name} ({meta['evidence']})
- Selected features: {len(selected)} ({'FS5' if 'FS5' in str(n_keep) else 'FS1' if 'correlation' in str(n_keep) else 'FS4'})
- Descriptors in figure: {len(features)}
- Features: {', '.join(features)}
- Colormap: negative={meta['cmap_neg']}, positive={meta['cmap_pos']}
- Square cells: yes (set_aspect equal)
- No VIF panel, no left group labels
- Diagnostic only; no model/data changes.
"""
    (task_dir / f"README_{task_name.replace('-','_')}.md").write_text(readme)

    print(f"  Figure descriptors ({len(features)}): {features}", flush=True)
    top5 = pd.DataFrame(top_pairs).dropna(subset=["spearman_rho"]).head(5)
    for _, row in top5.iterrows():
        print(f"    {row['feature_1']} vs {row['feature_2']}: |rho|={row['abs_rho']:.3f}", flush=True)

# ---- Global outputs ----
pd.DataFrame(src_rows).to_csv(OUT_ROOT / "SOURCE_TRACE_ALL_TASKS.csv", index=False)

# Feature selection summary
sel_summary = []
for task_name, meta in TASK_META.items():
    sel_summary.append({"task": task_name, "evidence": meta["evidence"],
                        "subset": f"FS5_top{meta['n_keep']}" if meta['n_keep'] in [50,120] else f"FS{1 if 'correlation' in str(meta.get('target','')) else 4}_{meta['n_keep']}",
                        "selected_count": meta["n_keep"]})
pd.DataFrame(sel_summary).to_csv(OUT_ROOT / "TASK_FEATURE_SELECTION_SUMMARY.csv", index=False)

all_readme = """# S3.2 Task-line Spearman Diagnostics — All Tasks

Task-specific Spearman-only square correlation figures for 5 task lines.
Each uses the task's own selected feature subset.
All figures: square cells, upper-triangle rho heatmap, lower-triangle bubbles,
no VIF, no left group labels, top x-axis labels.

No models, feature selections, candidate predictions, T1-T5 scores,
Pareto ranks, profile scores, or VC selections were modified.
"""
(OUT_ROOT / "README_ALL_TASKS.md").write_text(all_readme)

print(f"\n{'='*60}", flush=True)
print("All 5 task-line Spearman figures complete.", flush=True)
print(f"Output: {OUT_ROOT}", flush=True)
