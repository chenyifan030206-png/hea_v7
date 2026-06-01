"""
SHAP Interpretation Protocol Audit — Parts 2,3,4,5
Seed stability + feature group mapping + context risk + intrinsic summary.
Read-only frozen models. No fit. No HPO.
"""
import joblib, os, numpy as np, pandas as pd
from collections import defaultdict
import warnings, json
warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
AUDIT_DIR = os.path.join(ROOT, "manuscript/workflow_audits/_shap_interpretation_protocol_v1")
MODEL_DIR = os.path.join(ROOT, "models/feature_optimized_mainline_v2_refreeze_completion")
FEAT_DIR = os.path.join(ROOT, "data/features")
os.makedirs(AUDIT_DIR, exist_ok=True)

TASKS = [
    ("performance_hv_high_cls", "HV-high"),
    ("performance_ys_high_cls", "YS-high"),
    ("performance_uts_high_cls", "UTS-high"),
    ("performance_elong_good_cls", "EL-good"),
]

def feature_group(name):
    low = str(name).lower()
    if low.startswith("at_") or low.startswith("at_frac_"):
        return "composition"
    if any(k in low for k in ["entropy","omega","enthalpy","thermo"]):
        return "active_thermo"
    if any(k in low for k in ["l12","b2","laves","sigma","feconicralti","al_over_ti","ni_over"]):
        return "mechanism_proxy"
    if any(k in low for k in ["processing","process","temperature","cast","anneal","route","test_","missing_flag"]):
        return "context"
    return "physical_descriptor"

INTRINSIC_GROUPS = {"composition", "physical_descriptor", "active_thermo", "mechanism_proxy"}

# ============================================================
# PART 2: SEED STABILITY AUDIT
# ============================================================
SEEDS = [0, 1, 2, 3, 4, 8, 16, 32, 42, 2026]
N_EXPLAIN = 1500

all_stability_rows = []
all_top20_freq = defaultdict(lambda: defaultdict(int))
all_context_freq = defaultdict(lambda: defaultdict(int))

for task_id, task_label in TASKS:
    print(f"\n=== {task_label} seed stability ===")
    model_path = os.path.join(MODEL_DIR, f"{task_id}__v2_refreeze_candidate.joblib")
    bundle = joblib.load(model_path)
    pipe = bundle["pipeline"]
    features_all = bundle.get("features", [])
    X_full = pd.read_parquet(os.path.join(FEAT_DIR, task_id, "X_all_active.parquet"))
    if features_all:
        X_full = X_full[[f for f in features_all if f in X_full.columns]]
    feat_list = list(X_full.columns)
    groups = {f: feature_group(f) for f in feat_list}

    # Preprocessor
    def preprocess(X):
        if hasattr(pipe, "named_steps") and "impute" in pipe.named_steps:
            return pipe.named_steps["impute"].transform(X)
        return X.values

    model_step = None
    if hasattr(pipe, "named_steps"):
        steps = list(pipe.named_steps.keys())
        model_step = pipe.named_steps.get("model", pipe.named_steps[steps[-1]])
    else:
        model_step = pipe

    import shap as sh
    explainer = sh.TreeExplainer(model_step)

    seed_results = []
    for seed in SEEDS:
        X_exp = X_full.sample(n=min(N_EXPLAIN, len(X_full)), random_state=seed).copy()
        Xp = preprocess(X_exp)
        raw = explainer.shap_values(Xp)
        if isinstance(raw, list):
            sv = raw[1] if len(raw) > 1 else raw[0]
        elif raw.ndim == 3:
            sv = raw[:, :, 1]
        else:
            sv = raw
        mean_abs = np.abs(sv).mean(axis=0)
        top20_idx = np.argsort(mean_abs)[-20:][::-1]
        top20_list = list(top20_idx)
        top20_names = [feat_list[i] for i in top20_list]
        top20_vals = [mean_abs[i] for i in top20_list]
        top20_groups = [groups[feat_list[i]] for i in top20_list]

        # Group contribution
        group_contrib = {}
        for g in ["composition","physical_descriptor","active_thermo","mechanism_proxy","context"]:
            g_idx = [i for i, f in enumerate(feat_list) if groups[f] == g]
            if g_idx:
                group_contrib[g] = float(mean_abs[g_idx].sum())
            else:
                group_contrib[g] = 0.0

        n_context_top10 = sum(1 for g in top20_groups[:10] if g == "context")
        n_context_top20 = sum(1 for g in top20_groups if g == "context")
        context_total = sum(v for n, v, g in zip(top20_names, top20_vals, top20_groups) if g == "context")
        total_top20 = sum(top20_vals)
        context_ratio = context_total / total_top20 if total_top20 > 0 else 0

        seed_results.append({
            "seed": seed, "task": task_label,
            "top20_names": top20_names, "top20_vals": top20_vals,
            "top20_groups": top20_groups,
            "group_contrib": group_contrib,
            "n_context_top10": n_context_top10,
            "n_context_top20": n_context_top20,
            "context_ratio_top20": context_ratio,
        })

        for rank, fn in enumerate(top20_names):
            all_top20_freq[task_label][fn] += 1
            if groups[fn] == "context":
                all_context_freq[task_label][fn] += 1

    # Compute overlaps
    seed_rankings = {}
    for sr in seed_results:
        seed_rankings[sr["seed"]] = sr["top20_names"]

    ref_seed = seed_results[0]  # seed=0 as reference
    ref_top20 = set(ref_seed["top20_names"])
    ref_top10 = set(ref_seed["top20_names"][:10])

    for sr in seed_results:
        s = sr["seed"]
        s_top20 = set(sr["top20_names"])
        s_top10 = set(sr["top20_names"][:10])
        overlap10 = len(ref_top10 & s_top10) / 10.0
        overlap20 = len(ref_top20 & s_top20) / 20.0
        # Spearman on top20 ranks
        common = ref_top20 & s_top20
        if len(common) >= 5:
            ref_ranks = [list(ref_seed["top20_names"]).index(f) for f in common]
            s_ranks = [list(sr["top20_names"]).index(f) for f in common]
            from scipy.stats import spearmanr
            rho, pval = spearmanr(ref_ranks, s_ranks)
        else:
            rho, pval = np.nan, np.nan
        all_stability_rows.append({
            "task": task_label, "ref_seed": 0, "seed": s,
            "top10_overlap": overlap10, "top20_overlap": overlap20,
            "spearman_rho": rho, "spearman_p": pval,
            "n_context_top10": sr["n_context_top10"],
            "n_context_top20": sr["n_context_top20"],
            "context_ratio_top20": sr["context_ratio_top20"],
        })

    # Print summary
    print(f"  Top10 overlap (mean): {np.mean([r['top10_overlap'] for r in all_stability_rows if r['task']==task_label]):.2f}")
    print(f"  Top20 overlap (mean): {np.mean([r['top20_overlap'] for r in all_stability_rows if r['task']==task_label]):.2f}")
    print(f"  Context ratio top20 (mean): {np.mean([r['context_ratio_top20'] for r in all_stability_rows if r['task']==task_label]):.3f}")

# Write stability table
stability_df = pd.DataFrame(all_stability_rows)
stability_df.to_csv(os.path.join(AUDIT_DIR, "SHAP_SEED_STABILITY_TABLE.csv"), index=False)
print(f"\nStability table: {len(stability_df)} rows")

# ============================================================
# PART 3: FEATURE GROUP MAP
# ============================================================
group_map_rows = []
for task_id, task_label in TASKS:
    X = pd.read_parquet(os.path.join(FEAT_DIR, task_id, "X_all_active.parquet"))
    bundle = joblib.load(os.path.join(MODEL_DIR, f"{task_id}__v2_refreeze_candidate.joblib"))
    selected = bundle.get("features", [])
    if selected:
        X = X[[f for f in selected if f in X.columns]]
    for f in X.columns:
        g = feature_group(f)
        group_map_rows.append({
            "task": task_label, "feature": f, "group": g,
            "is_intrinsic": g in INTRINSIC_GROUPS,
            "is_context": g == "context"
        })
group_map_df = pd.DataFrame(group_map_rows).drop_duplicates(subset=["task","feature"])
group_map_df.to_csv(os.path.join(AUDIT_DIR, "SHAP_FEATURE_GROUP_MAP.csv"), index=False)
print(f"Feature group map: {len(group_map_df)} rows")

# ============================================================
# PART 4: CONTEXT RISK AUDIT (per task)
# ============================================================
context_risk_rows = []
for task_id, task_label in TASKS:
    tdf = stability_df[stability_df["task"] == task_label]
    avg_ctx_top10 = tdf["n_context_top10"].mean()
    avg_ctx_top20 = tdf["n_context_top20"].mean()
    avg_ctx_ratio = tdf["context_ratio_top20"].mean()
    ctx_top3_any = any(r["n_context_top10"] >= 3 for _, r in tdf.iterrows())

    # Top context features
    ctx_freq = all_context_freq.get(task_label, {})
    top_ctx = sorted(ctx_freq.items(), key=lambda x: x[1], reverse=True)[:5]

    # Recommendation
    if avg_ctx_top10 >= 2 or ctx_top3_any:
        full_plot = "do not use"
        si_only = "SI only with explicit context separation"
        main_text = "do not use full-feature SHAP in main text"
    elif avg_ctx_top10 >= 1:
        full_plot = "SI only"
        si_only = "SI with context flagging"
        main_text = "do not use unless context features are excluded or visually separated"
    else:
        full_plot = "safe for SI"
        si_only = "SI"
        main_text = "intrinsic-only SHAP may be considered for main text"

    context_risk_rows.append({
        "task": task_label,
        "avg_context_top10": round(avg_ctx_top10, 2),
        "avg_context_top20": round(avg_ctx_top20, 2),
        "avg_context_ratio_top20": round(avg_ctx_ratio, 3),
        "context_dominates_top3": ctx_top3_any,
        "top_context_features": "; ".join([f"{f}({n}x)" for f, n in top_ctx]),
        "full_feature_SHAP_main_text": main_text,
        "full_feature_SHAP_SI": si_only,
        "diagnostic_only": "yes" if avg_ctx_top10 >= 3 else "no",
    })

context_risk_df = pd.DataFrame(context_risk_rows)
context_risk_df.to_csv(os.path.join(AUDIT_DIR, "SHAP_CONTEXT_RISK_AUDIT.csv"), index=False)
print(f"Context risk audit: {len(context_risk_df)} tasks")

# ============================================================
# PART 5: INTRINSIC DESCRIPTOR SHAP SUMMARY
# ============================================================
intrinsic_rows = []
for task_id, task_label in TASKS:
    model_path = os.path.join(MODEL_DIR, f"{task_id}__v2_refreeze_candidate.joblib")
    bundle = joblib.load(model_path)
    pipe = bundle["pipeline"]
    features_all = bundle.get("features", [])
    X_full = pd.read_parquet(os.path.join(FEAT_DIR, task_id, "X_all_active.parquet"))
    if features_all:
        X_full = X_full[[f for f in features_all if f in X_full.columns]]
    feat_list = list(X_full.columns)
    groups = {f: feature_group(f) for f in feat_list}

    def preprocess(X):
        if hasattr(pipe, "named_steps") and "impute" in pipe.named_steps:
            return pipe.named_steps["impute"].transform(X)
        return X.values
    model_step = None
    if hasattr(pipe, "named_steps"):
        steps = list(pipe.named_steps.keys())
        model_step = pipe.named_steps.get("model", pipe.named_steps[steps[-1]])
    else:
        model_step = pipe

    import shap as sh2
    explainer = sh2.TreeExplainer(model_step)
    # Use seed=42 for stable reference
    X_exp = X_full.sample(n=min(N_EXPLAIN, len(X_full)), random_state=42).copy()
    Xp = preprocess(X_exp)
    raw = explainer.shap_values(Xp)
    if isinstance(raw, list):
        sv = raw[1] if len(raw) > 1 else raw[0]
    elif raw.ndim == 3:
        sv = raw[:, :, 1]
    else:
        sv = raw
    mean_abs = np.abs(sv).mean(axis=0)

    for i, f in enumerate(feat_list):
        g = groups[f]
        intrinsic_rows.append({
            "task": task_label,
            "feature": f,
            "group": g,
            "is_intrinsic": g in INTRINSIC_GROUPS,
            "mean_abs_SHAP": round(float(mean_abs[i]), 6),
            "intrinsic_rank": None,  # filled below
        })

intrinsic_df = pd.DataFrame(intrinsic_rows)
# Compute intrinsic-only rank
for task_label in [t[1] for t in TASKS]:
    mask = (intrinsic_df["task"] == task_label) & (intrinsic_df["is_intrinsic"])
    vals = intrinsic_df.loc[mask, "mean_abs_SHAP"].values
    ranks = np.argsort(np.argsort(-vals)) + 1
    intrinsic_df.loc[mask, "intrinsic_rank"] = ranks
intrinsic_df.to_csv(os.path.join(AUDIT_DIR, "SHAP_INTRINSIC_DESCRIPTOR_SUMMARY.csv"), index=False)
print(f"Intrinsic summary: {len(intrinsic_df)} rows")

# ============================================================
# PART 6: FEATURE LABEL MAP
# ============================================================
# Build from all features across all tasks
all_features = set()
for task_id, task_label in TASKS:
    X = pd.read_parquet(os.path.join(FEAT_DIR, task_id, "X_all_active.parquet"))
    bundle = joblib.load(os.path.join(MODEL_DIR, f"{task_id}__v2_refreeze_candidate.joblib"))
    selected = bundle.get("features", [])
    if selected:
        X = X[[f for f in selected if f in X.columns]]
    all_features.update(X.columns)

label_rows = []
for f in sorted(all_features):
    g = feature_group(f)
    # Generate safe label
    raw = str(f)
    # Composition
    if raw.startswith("at_") and g == "composition":
        el = raw.replace("at_", "")
        short = el
        safe = f"{el} content (at.%)"
        unsafe = f"{el} directly controls phase formation"
    elif raw == "VEC":
        short, safe, unsafe = "VEC", "Valence electron concentration", "VEC determines phase stability"
    elif raw == "atomic_size_mismatch_delta":
        short, safe, unsafe = "delta", "Atomic-size mismatch delta", "delta directly controls solid-solution strengthening"
    elif raw == "ideal_configurational_entropy_R_units":
        short, safe, unsafe = "S_conf", "Configurational entropy", "S_conf stabilizes single-phase solid solution"
    elif raw == "mixing_enthalpy_kJ_per_mol" or "mixing_enthalpy" in raw:
        short, safe, unsafe = "delta_H_mix", "Mixing enthalpy", "delta_H_mix determines phase selection"
    elif "omega" in raw.lower():
        short, safe, unsafe = "Omega", "Omega parameter", "Omega predicts single-phase stability"
    elif raw == "FCC_stabilizer_sum":
        short, safe, unsafe = "FCC_stab", "FCC-stabilizer proxy sum", "FCC_stab predicts FCC phase fraction"
    elif raw == "BCC_B2_stabilizer_sum":
        short, safe, unsafe = "BCC/B2_stab", "BCC/B2-stabilizer proxy sum", "BCC/B2_stab directly controls B2 formation"
    elif raw == "Al_plus_Ti":
        short, safe, unsafe = "Al+Ti", "Al+Ti content (at.%)", "Al+Ti directly controls L1_2 precipitation"
    elif raw == "Al_over_Ti":
        short, safe, unsafe = "Al/Ti", "Al/Ti ratio", "Al/Ti ratio alone determines L1_2 window"
    elif raw == "Ni_over_AlTi":
        short, safe, unsafe = "Ni/(Al+Ti)", "Ni/(Al+Ti) ratio", "Ni/(Al+Ti) ratio guarantees gamma-prime formation"
    elif raw == "FeCoNiCr_sum" or raw == "FeCoNi_sum":
        short, safe, unsafe = "FeCoNiCr_sum", "Fe+Co+Ni+Cr sum", "Base element sum controls phase stability"
    elif raw == "test_temperature_C":
        short, safe, unsafe = "T_test", "Test temperature (C)", "T_test is an alloy design variable"
    elif raw == "is_high_temperature_test":
        short, safe, unsafe = "High-T flag", "High-temperature test indicator", "High-T flag is an intrinsic alloy property"
    elif raw == "is_room_temperature_test":
        short, safe, unsafe = "RT flag", "Room-temperature test indicator", "RT flag determines strengthening mechanism"
    elif raw == "test_temperature_missing_flag":
        short, safe, unsafe = "T_missing", "Temperature data missing flag", "Missing T data indicates alloy behavior"
    elif "proc_cast" in raw.lower() or "proc_anneal" in raw.lower() or "proc_route" in raw.lower():
        short, safe, unsafe = raw.replace("proc_",""), f"Processing route: {raw}", f"{raw} is an alloy composition variable"
    elif "melting_point" in raw.lower():
        short, safe, unsafe = "T_melt", "Melting point descriptor", "T_melt directly controls solidification behavior"
    elif "shear_modulus" in raw.lower():
        short, safe, unsafe = "G", "Shear modulus descriptor", "G directly controls dislocation behavior"
    elif "bulk_modulus" in raw.lower():
        short, safe, unsafe = "K", "Bulk modulus descriptor", "K predicts phase stability"
    elif "valence_electrons" in raw.lower():
        short, safe, unsafe = "VEC_weighted", "Valence electron weighted stat", "VEC statistics directly predict phase boundaries"
    elif "metallic_radius" in raw.lower():
        short, safe, unsafe = "r_met", "Metallic radius descriptor", "r_met controls lattice parameter"
    elif "atomic_radius" in raw.lower():
        short, safe, unsafe = "r_at", "Atomic radius descriptor", "r_at mismatch alone controls strengthening"
    elif "electronegativity" in raw.lower():
        short, safe, unsafe = "chi", "Electronegativity descriptor", "Electronegativity difference controls ordering"
    elif "refractory" in raw.lower():
        short, safe, unsafe = "Refractory", "Refractory element fraction", "Refractory content directly controls high-T strength"
    elif "light_element" in raw.lower():
        short, safe, unsafe = "Light_el", "Light element fraction", "Light element content controls density"
    elif "density" in raw.lower():
        short, safe, unsafe = "rho", "Density descriptor", "Density directly controls specific strength"
    elif g == "context":
        short, safe, unsafe = raw[:25], f"Context: {raw}", f"{raw} is a physical mechanism variable"
    else:
        short = raw[:25]
        safe = raw
        unsafe = f"{raw} directly proves a strengthening mechanism"

    label_rows.append({
        "raw_feature_name": raw,
        "feature_group": g,
        "manuscript_label": safe[:60],
        "short_label": short[:25],
        "definition": safe[:80],
        "safe_interpretation": f"Model sensitivity to {safe[:50]}",
        "unsafe_interpretation": unsafe,
    })

label_df = pd.DataFrame(label_rows)
label_df.to_csv(os.path.join(AUDIT_DIR, "MANUSCRIPT_FEATURE_LABEL_MAP.csv"), index=False)
print(f"Feature label map: {len(label_df)} features")

# ============================================================
# TOP20 FREQUENCY TABLE
# ============================================================
freq_rows = []
for task_label in [t[1] for t in TASKS]:
    freq = all_top20_freq.get(task_label, {})
    for f, n in sorted(freq.items(), key=lambda x: x[1], reverse=True):
        g = feature_group(f)
        freq_rows.append({
            "task": task_label, "feature": f, "group": g,
            "appearances_in_10_seeds": n,
            "is_context": g == "context",
        })
freq_df = pd.DataFrame(freq_rows)
freq_df.to_csv(os.path.join(AUDIT_DIR, "SHAP_TOP20_FREQUENCY_ACROSS_SEEDS.csv"), index=False)

# Summary
print("\n=== AUDIT COMPLETE ===")
for task_label in [t[1] for t in TASKS]:
    cr = context_risk_df[context_risk_df["task"]==task_label].iloc[0]
    print(f"{task_label}: ctx_top10={cr['avg_context_top10']:.1f}, ctx_ratio={cr['avg_context_ratio_top20']:.3f}, top3_dominated={cr['context_dominates_top3']}")
