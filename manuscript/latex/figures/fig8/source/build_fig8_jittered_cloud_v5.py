"""Fig.8 jittered candidate cloud v5 — Al/Ti design coordinates with visual jitter.
   Shows all 75,885 candidates as individual points + density shadow.
   Uses isolated venv .venv_hea_umap_py310 (numpy, scipy, matplotlib, pandas)."""
import os, sys, warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from scipy.ndimage import gaussian_filter

warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
OUTDIR = os.path.join(ROOT, "manuscript", "latex", "figures", "fig8")
os.makedirs(OUTDIR, exist_ok=True)

FULL_CAND_PATH = os.path.join(ROOT, "reports", "derived_rep_cand_v1", "11_REP_CAND_FULL_RANKING.csv")
VC_ROLE_PATH = os.path.join(ROOT, "manuscript", "workflow_audits",
    "s4_4_validation_composition_lineage_audit_20260610", "S4_4_7VC_ROLE_TABLE.csv")

# ── helpers ──
def clean_ood(x):
    if pd.isna(x): return "unknown"
    s = str(x).strip().lower().replace("-","_").replace(" ","_")
    if s in ("near","near_domain","in_domain","supported"): return "near_domain"
    if s in ("out","out_domain","out_of_domain","ood"): return "out_of_domain"
    if s in ("extreme","extreme_ood"): return "extreme_ood"
    return s

def clean_profile(x):
    if pd.isna(x): return "unknown"
    s = str(x).strip().lower().replace("-","_").replace(" ","_")
    m = {"phase_safe":"phase_safe","high_strength":"high_strength",
         "ductility_safe":"ductility_safe","balanced_strong_tough":"balanced_strong_tough",
         "exploration_boundary":"exploration_boundary"}
    return m.get(s, s)

def role_abbrev(x):
    return {"phase_safe":"PS","high_strength":"HS","ductility_safe":"DS",
            "balanced_strong_tough":"BST","exploration_boundary":"EB"}.get(clean_profile(x), clean_profile(x))

def ad_abbrev(x):
    return {"near_domain":"ND","out_of_domain":"OOD","extreme_ood":"eOOD"}.get(clean_ood(x), clean_ood(x))

def add_density_shadow(ax, x, y, nx=360, ny=280, sigma=1.2):
    x, y = np.asarray(x,float), np.asarray(y,float)
    fin = np.isfinite(x) & np.isfinite(y)
    x, y = x[fin], y[fin]
    counts, xe, ye = np.histogram2d(x, y, bins=[nx,ny])
    counts = gaussian_filter(counts.T, sigma=sigma)
    d = np.log1p(counts)
    if np.nanmax(d) > 0: d = d/np.nanmax(d)
    pos = counts[counts>0]
    alpha = np.zeros_like(counts)
    if len(pos):
        lo, hi = np.percentile(pos, 5), np.percentile(pos, 99)
        alpha = np.clip((counts-lo)/(hi-lo+1e-9), 0, 1)**0.6
    ax.imshow(d, extent=[xe[0],xe[-1],ye[0],ye[-1]], origin="lower",
              cmap="Greys", alpha=np.clip(alpha*0.22,0,0.22),
              interpolation="bilinear", aspect="auto", zorder=0)

def style_axis(ax, panel):
    ax.text(0.018, 0.982, panel, transform=ax.transAxes, ha="left", va="top",
            fontsize=11, fontweight="bold")
    ax.set_xlabel(r"$A_{\rm AT}$ (at.%)", fontsize=8)
    ax.set_ylabel(r"$R_{\rm Ni}$", fontsize=8)
    ax.tick_params(labelsize=7, length=3)
    for s in ax.spines.values(): s.set_linewidth(0.8); s.set_color("#333333")

def add_vc(ax, vc):
    profile_colors = {"phase_safe":"#4DA66A","high_strength":"#C44E52",
                      "ductility_safe":"#4C72B0","balanced_strong_tough":"#8064A2",
                      "exploration_boundary":"#E58A2A"}
    offsets = {"VC-1":(7,9),"VC-5":(7,-10),"VC-2":(-22,8),"VC-3":(-24,6),
               "VC-4":(7,-10),"VC-6":(7,8),"VC-S1":(-26,-8)}
    marker_offset = {"VC-1":(-0.035,0.015),"VC-5":(0.035,-0.015),
                     "VC-2":(0.02,0.01),"VC-S1":(-0.02,-0.01)}
    for _, r in vc.iterrows():
        face = profile_colors.get(clean_profile(r["profile"]), "#999999")
        ood = clean_ood(r["ood_status"])
        edge = "black" if ood=="near_domain" else "#C44E52"
        lw = 1.8 if ood=="near_domain" else 2.2
        jx, jy = marker_offset.get(r["vc_id"], (0.0,0.0))
        ax.scatter(r["x_plot"]+jx, r["y_plot"]+jy, s=75, marker="D",
                   facecolor=face, edgecolor=edge, linewidth=lw, zorder=20)
        dx, dy = offsets.get(r["vc_id"], (6,6))
        ax.annotate(r["vc_id"], xy=(r["x_plot"]+jx,r["y_plot"]+jy),
                    xytext=(dx,dy), textcoords="offset points", fontsize=6.8,
                    ha="left", va="center",
                    arrowprops=dict(arrowstyle="-",lw=0.45,color="#555555"),
                    bbox=dict(boxstyle="round,pad=0.08",fc="white",ec="none",alpha=0.70),
                    zorder=25)

def save(fig, name):
    fig.savefig(os.path.join(OUTDIR, name+".pdf"), dpi=600)
    fig.savefig(os.path.join(OUTDIR, name+".png"), dpi=450)

plt.rcParams.update({"font.family":"serif","font.size":7,"pdf.fonttype":42,
                     "ps.fonttype":42,"axes.linewidth":0.7,"figure.facecolor":"white"})

# ═══ Load data ═══
df = pd.read_csv(FULL_CAND_PATH)
vc_roles = pd.read_csv(VC_ROLE_PATH)
print(f"Loaded: {len(df)} candidates, {len(vc_roles)} VC roles")

# Fixed column mapping
cand_col = "candidate_id_or_row"
fe, co, ni, cr, al, ti = "Fe","Co","Ni","Cr","Al","Ti"
rank_col = "pareto_front_rank"
ood_col = "OOD_warning"
profile_col = "best_profile"
t1_col = "O1_hardness_benefit"; t2_col = "O2_strength_threshold"
t3_col = "O3_ductility_safety"; t4_col = "O4_phase_safety"
t5_col = "O5_applicability_boundary"

df[ood_col] = df[ood_col].map(clean_ood)
df[profile_col] = df[profile_col].map(clean_profile)

# Design coordinates
df["A_AT"] = df[al].astype(float) + df[ti].astype(float)
df["R_Ni"] = df[ni].astype(float) / df["A_AT"]
df["S_1_4"] = df[[t1_col,t2_col,t3_col,t4_col]].astype(float).mean(axis=1)

# Remove invalid
df = df[np.isfinite(df["A_AT"]) & np.isfinite(df["R_Ni"])].copy()
n = len(df)
print(f"Valid candidates: {n}")

# Deterministic visual jitter
rng = np.random.default_rng(42)
df["x_plot"] = df["A_AT"] + rng.uniform(-0.42, 0.42, size=n)
df["y_plot"] = df["R_Ni"] + rng.uniform(-0.105, 0.105, size=n)

# ── Build VC dataframe ──
vc_map = {
    "VC-1":  {"cid":"CAND_46825","profile":"phase_safe"},
    "VC-2":  {"cid":"CAND_00002","profile":"high_strength"},
    "VC-3":  {"cid":"CAND_25895","profile":"ductility_safe"},
    "VC-4":  {"cid":"CAND_28842","profile":"ductility_safe"},
    "VC-5":  {"cid":"CAND_41073","profile":"phase_safe"},
    "VC-6":  {"cid":"CAND_13154","profile":"ductility_safe"},
    "VC-S1": {"cid":"CAND_06516","profile":"high_strength"},
}
vc_order = ["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"]

vc_rows = []
for vc_id, vinfo in vc_map.items():
    row = df[df[cand_col]==vinfo["cid"]]
    if len(row)==0: raise RuntimeError(f"{vc_id} ({vinfo['cid']}) NOT FOUND!")
    r = row.iloc[0]
    vc_rows.append({"vc_id":vc_id,"candidate_id":vinfo["cid"],
        "x_plot":r["x_plot"],"y_plot":r["y_plot"],
        "A_AT":r["A_AT"],"R_Ni":r["R_Ni"],
        "profile":vinfo["profile"],"ood_status":r[ood_col],
        "pareto_rank":int(r[rank_col]),
        "T1":r[t1_col],"T2":r[t2_col],"T3":r[t3_col],"T4":r[t4_col],"T5":r[t5_col]})
vc = pd.DataFrame(vc_rows)
vc["vc_id"] = pd.Categorical(vc["vc_id"], categories=vc_order, ordered=True)
vc = vc.sort_values("vc_id")
print(f"VCs built: {len(vc)}")

# Shared limits
x_all = pd.concat([df["x_plot"], vc["x_plot"]])
y_all = pd.concat([df["y_plot"], vc["y_plot"]])
xpad = 0.03*(x_all.max()-x_all.min()); ypad = 0.05*(y_all.max()-y_all.min())
lims = (x_all.min()-xpad, x_all.max()+xpad, y_all.min()-ypad, y_all.max()+ypad)

# ═══ Fig8a: response point cloud ═══
print("Drawing Fig8a...")
fig, ax = plt.subplots(figsize=(4.6,3.35), constrained_layout=True)
add_density_shadow(ax, df["x_plot"], df["y_plot"])
sc = ax.scatter(df["x_plot"], df["y_plot"], c=df["S_1_4"], cmap="viridis",
                vmin=0, vmax=1, s=1.8, alpha=0.30, linewidths=0,
                rasterized=True, zorder=3)
add_vc(ax, vc)
style_axis(ax, "(a)")
ax.set_xlim(lims[0],lims[1]); ax.set_ylim(lims[2],lims[3])
cb = fig.colorbar(sc, ax=ax, fraction=0.035, pad=0.012)
cb.set_label(r"$S_{1-4}$", fontsize=8); cb.ax.tick_params(labelsize=7)
save(fig, "fig8a_jitter_response_cloud_v5")
plt.close(fig)

# ═══ Fig8b: T5 point cloud ═══
print("Drawing Fig8b...")
fig, ax = plt.subplots(figsize=(4.6,3.35), constrained_layout=True)
add_density_shadow(ax, df["x_plot"], df["y_plot"])
sc = ax.scatter(df["x_plot"], df["y_plot"], c=df[t5_col].astype(float),
                cmap="cividis", vmin=0, vmax=1, s=1.8, alpha=0.30,
                linewidths=0, rasterized=True, zorder=3)
add_vc(ax, vc)
style_axis(ax, "(b)")
ax.set_xlim(lims[0],lims[1]); ax.set_ylim(lims[2],lims[3])
cb = fig.colorbar(sc, ax=ax, fraction=0.035, pad=0.012)
cb.set_label(r"$T_5$", fontsize=8); cb.ax.tick_params(labelsize=7)
handles_b = [
    Line2D([0],[0],marker="D",linestyle="None",markerfacecolor="#eeeeee",
           markeredgecolor="black",markersize=6,label="ND VC"),
    Line2D([0],[0],marker="D",linestyle="None",markerfacecolor="#eeeeee",
           markeredgecolor="#C44E52",markersize=6,label="OOD VC"),
]
ax.legend(handles=handles_b, loc="upper right", frameon=True, framealpha=0.92, fontsize=6.5)
save(fig, "fig8b_jitter_t5_cloud_v5")
plt.close(fig)

# ═══ Fig8c: Pareto map ═══
print("Drawing Fig8c...")
fig, ax = plt.subplots(figsize=(4.6,3.35), constrained_layout=True)
add_density_shadow(ax, df["x_plot"], df["y_plot"])
ax.scatter(df["x_plot"], df["y_plot"], s=1.2, c="#bdbdbd", alpha=0.20,
           linewidths=0, rasterized=True, zorder=1)
rank_colors = {0:"#B94745",1:"#E58A2A",2:"#4C72B0"}
for r, color in [(2,rank_colors[2]),(1,rank_colors[1]),(0,rank_colors[0])]:
    sub = df[df[rank_col].astype(int)==r]
    ax.scatter(sub["x_plot"], sub["y_plot"], s=5.0 if r==0 else 3.5,
               c=color, alpha=0.65 if r==0 else 0.48,
               linewidths=0, rasterized=True, zorder=5)
add_vc(ax, vc)
style_axis(ax, "(c)")
ax.set_xlim(lims[0],lims[1]); ax.set_ylim(lims[2],lims[3])
handles_c = [
    Patch(facecolor=rank_colors[0], edgecolor="none", label="rank 0"),
    Patch(facecolor=rank_colors[1], edgecolor="none", label="rank 1"),
    Patch(facecolor=rank_colors[2], edgecolor="none", label="rank 2"),
    Line2D([0],[0],marker="D",linestyle="None",markerfacecolor="#eeeeee",
           markeredgecolor="black",markersize=6,label="7 VC"),
]
ax.legend(handles=handles_c, loc="upper right", frameon=True, framealpha=0.92, fontsize=6.5)
save(fig, "fig8c_jitter_pareto_map_v5")
plt.close(fig)

# ═══ Fig8d: evidence heatmap (compact) ═══
print("Drawing Fig8d...")
heat = vc.set_index("vc_id").loc[vc_order]
score_cols = ["T1","T2","T3","T4","T5"]
mat = heat[score_cols].astype(float).to_numpy()

fig, ax = plt.subplots(figsize=(4.9,2.75), constrained_layout=True)
im = ax.imshow(mat, aspect="auto", cmap="magma", vmin=0, vmax=1)
ax.set_xticks(np.arange(5)); ax.set_xticklabels(["T1","T2","T3","T4","T5"], fontsize=8)
ax.set_yticks(np.arange(7)); ax.set_yticklabels(vc_order, fontsize=8)
ax.tick_params(length=0)

for i in range(7):
    for j in range(5):
        val = mat[i,j]
        ax.text(j, i, f"{val:.2f}", ha="center", va="center", fontsize=6.8,
                color="white" if val<0.55 else "black")

x0 = 5.35
for k, h in enumerate(["R","Role","AD"]):
    ax.text(x0+k*0.82, -0.85, h, ha="center", va="center", fontsize=7.5, fontweight="bold")
for i, row in enumerate(heat.itertuples()):
    ax.text(x0, i, str(int(row.pareto_rank)), ha="center", va="center", fontsize=7)
    ax.text(x0+0.82, i, role_abbrev(row.profile), ha="center", va="center", fontsize=7)
    ax.text(x0+1.64, i, ad_abbrev(row.ood_status), ha="center", va="center", fontsize=7)

ax.set_xlim(-0.5, 7.65); ax.set_ylim(6.5, -0.5)
ax.text(-0.09, 1.05, "(d)", transform=ax.transAxes, ha="left", va="bottom",
        fontsize=11, fontweight="bold")
for s in ax.spines.values(): s.set_visible(False)
cb = fig.colorbar(im, ax=ax, fraction=0.032, pad=0.012)
cb.set_label("Score", fontsize=8); cb.ax.tick_params(labelsize=7)
save(fig, "fig8d_7vc_evidence_heatmap_v5")
plt.close(fig)

# ═══ Build note ═══
note = f"""# Fig.8 jittered candidate cloud v5 build note
## 2026-06-10

Main change: v4 binned mean cloud compressed candidates into discrete columns.
v5 uses deterministic visual jitter to reveal the full candidate point cloud.

Scientific coordinates:
- A_AT = Al + Ti (at.%)
- R_Ni = Ni/(Al+Ti)

Display coordinates (visual only):
- x_plot = A_AT + uniform(-0.42, 0.42), seed=42
- y_plot = R_Ni + uniform(-0.105, 0.105), seed=42
- Jitter is for visualization only; source values unchanged.

Panels:
- fig8a: {n} candidates, color = S_1-4 = mean(T1,T2,T3,T4)
- fig8b: {n} candidates, color = T5
- fig8c: grey all-candidate cloud + Pareto rank 0/1/2
- fig8d: compact 7-VC evidence heatmap

Abbreviations: PS=phase_safe, HS=high_strength, DS=ductility_safe,
ND=near-domain, OOD=out_of_domain, R=Pareto rank, AD=applicability domain.

Mainline: 7 VC only. No REP naming used.
No source values modified. No table generated. No PDF compiled.
"""
with open(os.path.join(OUTDIR, "FIG8_BUILD_NOTE_v5.md"), "w", encoding="utf-8") as f:
    f.write(note)

print(f"\nFig.8 jittered candidate cloud v5 complete. {n} candidates plotted.")
print(f"Outputs: {OUTDIR}")
