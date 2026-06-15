"""Fig.8 composition-map cloud v6 — CLR+PCA on Fe,Co,Ni,Cr,Al,Ti composition.
   Continuous 2D point cloud with S1-4/T5/Pareto overlay and 7 VC markers.
   Uses isolated venv .venv_hea_umap_py310."""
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
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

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
    return {"phase_safe":"phase_safe","high_strength":"high_strength",
            "ductility_safe":"ductility_safe","balanced_strong_tough":"balanced_strong_tough",
            "exploration_boundary":"exploration_boundary"}.get(s, s)

def profile_color(p):
    return {"phase_safe":"#4DA66A","high_strength":"#C44E52","ductility_safe":"#4C72B0",
            "balanced_strong_tough":"#8064A2","exploration_boundary":"#E58A2A"}.get(clean_profile(p),"#999999")

def clr_transform(comp):
    comp = np.asarray(comp, dtype=float)
    comp = comp / comp.sum(axis=1, keepdims=True)
    eps = 1e-9
    logc = np.log(comp + eps)
    return logc - logc.mean(axis=1, keepdims=True)

def add_density_shadow(ax, x, y, nx=420, ny=340, sigma=1.8):
    x, y = np.asarray(x,float), np.asarray(y,float)
    fin = np.isfinite(x) & np.isfinite(y); x, y = x[fin], y[fin]
    counts, xe, ye = np.histogram2d(x, y, bins=[nx,ny])
    counts = gaussian_filter(counts.T, sigma=sigma)
    d = np.log1p(counts)
    if np.nanmax(d) > 0: d = d/np.nanmax(d)
    pos = counts[counts>0]; alpha = np.zeros_like(counts)
    if len(pos):
        lo, hi = np.percentile(pos,5), np.percentile(pos,99)
        alpha = np.clip((counts-lo)/(hi-lo+1e-9), 0, 1)**0.65
    ax.imshow(d, extent=[xe[0],xe[-1],ye[0],ye[-1]], origin="lower",
              cmap="Greys", alpha=np.clip(alpha*0.18,0,0.18),
              interpolation="bilinear", aspect="auto", zorder=0)

def style_axis(ax, panel):
    ax.text(0.018, 0.982, panel, transform=ax.transAxes, ha="left", va="top",
            fontsize=10.5, fontweight="bold")
    ax.set_xlabel("C1", fontsize=8); ax.set_ylabel("C2", fontsize=8)
    ax.tick_params(labelsize=7, length=3)
    for s in ax.spines.values(): s.set_linewidth(0.75); s.set_color("#333333")

def add_vc(ax, vc):
    offsets = {"VC-1":(6,8),"VC-5":(6,-9),"VC-2":(-18,7),"VC-3":(-20,6),
               "VC-4":(6,-9),"VC-6":(6,7),"VC-S1":(-20,-8)}
    moff = {"VC-1":(-0.035,0.020),"VC-5":(0.035,-0.020),
            "VC-2":(0.030,0.015),"VC-S1":(-0.030,-0.015)}
    for _, r in vc.iterrows():
        fc = profile_color(r["profile"])
        edge = "black" if clean_ood(r["ood_status"])=="near_domain" else "#C44E52"
        lw = 1.15 if clean_ood(r["ood_status"])=="near_domain" else 1.35
        jx, jy = moff.get(r["vc_id"], (0.0,0.0))
        ax.scatter(r["C1"]+jx, r["C2"]+jy, s=58, marker="o",
                   facecolor="white", edgecolor="white", linewidth=0.6, zorder=19)
        ax.scatter(r["C1"]+jx, r["C2"]+jy, s=36, marker="o",
                   facecolor=fc, edgecolor=edge, linewidth=lw, zorder=20)
        dx, dy = offsets.get(r["vc_id"], (6,6))
        ax.annotate(r["vc_id"], xy=(r["C1"]+jx,r["C2"]+jy),
                    xytext=(dx,dy), textcoords="offset points", fontsize=6.4,
                    ha="left", va="center",
                    arrowprops=dict(arrowstyle="-",lw=0.38,color="#555555"),
                    bbox=dict(boxstyle="round,pad=0.06",fc="white",ec="none",alpha=0.62),
                    zorder=25)

def vc_legend(ax, loc="upper right"):
    handles = [
        Line2D([0],[0],marker="o",linestyle="None",color="black",
               markerfacecolor="white",markeredgecolor="black",markersize=5.5,label="ND VC"),
        Line2D([0],[0],marker="o",linestyle="None",color="#C44E52",
               markerfacecolor="white",markeredgecolor="#C44E52",markersize=5.5,label="OOD VC"),
    ]
    ax.legend(handles=handles, loc=loc, frameon=True, framealpha=0.90,
              fontsize=6.2, borderpad=0.25, handletextpad=0.45)

def pareto_legend(ax, rc, loc="upper right"):
    handles = [
        Patch(facecolor=rc[0],edgecolor="none",label="rank 0"),
        Patch(facecolor=rc[1],edgecolor="none",label="rank 1"),
        Patch(facecolor=rc[2],edgecolor="none",label="rank 2"),
        Line2D([0],[0],marker="o",linestyle="None",color="black",
               markerfacecolor="white",markeredgecolor="black",markersize=5.5,label="7 VC"),
    ]
    ax.legend(handles=handles, loc=loc, frameon=True, framealpha=0.90,
              fontsize=6.2, borderpad=0.25, handletextpad=0.45)

def save(fig, name):
    fig.savefig(os.path.join(OUTDIR, name+".pdf"), dpi=600)
    fig.savefig(os.path.join(OUTDIR, name+".png"), dpi=450)

plt.rcParams.update({"font.family":"serif","font.size":7,"pdf.fonttype":42,
                     "ps.fonttype":42,"axes.linewidth":0.7,"figure.facecolor":"white"})

# ═══ Load ═══
df = pd.read_csv(FULL_CAND_PATH)
vc_roles = pd.read_csv(VC_ROLE_PATH)
print(f"Loaded: {len(df)} candidates, {len(vc_roles)} VC roles")

# Fixed columns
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
df["S_1_4"] = df[[t1_col,t2_col,t3_col,t4_col]].astype(float).mean(axis=1)

# ═══ Composition-map coordinates ═══
print("Building CLR+PCA composition map...")
comp = df[[fe,co,ni,cr,al,ti]].astype(float).to_numpy()
clr = clr_transform(comp)
X = StandardScaler().fit_transform(clr)
pca = PCA(n_components=2, random_state=42)
coords = pca.fit_transform(X)
df["C1"] = coords[:,0]; df["C2"] = coords[:,1]
print(f"  PCA var: PC1={pca.explained_variance_ratio_[0]:.4f} PC2={pca.explained_variance_ratio_[1]:.4f} sum={pca.explained_variance_ratio_[:2].sum():.4f}")

# Tiny display jitter for C1_plot/C2_plot
rng = np.random.default_rng(42)
sx = 0.0045*(df["C1"].max()-df["C1"].min())
sy = 0.0045*(df["C2"].max()-df["C2"].min())
df["C1_plot"] = df["C1"] + rng.normal(0, sx, size=len(df))
df["C2_plot"] = df["C2"] + rng.normal(0, sy, size=len(df))
n = len(df)

# ═══ 7 VC ═══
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
        "C1":r["C1"],"C2":r["C2"],"C1_plot":r["C1_plot"],"C2_plot":r["C2_plot"],
        "profile":vinfo["profile"],"ood_status":r[ood_col],
        "pareto_rank":int(r[rank_col]),
        "T1":r[t1_col],"T2":r[t2_col],"T3":r[t3_col],"T4":r[t4_col],"T5":r[t5_col]})
vc = pd.DataFrame(vc_rows)
vc["vc_id"] = pd.Categorical(vc["vc_id"], categories=vc_order, ordered=True)
vc = vc.sort_values("vc_id")
print(f"  VCs built: {len(vc)}")

# Shared limits
x_all = df["C1_plot"]; y_all = df["C2_plot"]
xpad = 0.035*(x_all.max()-x_all.min()); ypad = 0.045*(y_all.max()-y_all.min())
lims = (x_all.min()-xpad, x_all.max()+xpad, y_all.min()-ypad, y_all.max()+ypad)

# ═══ Panel a: S1-4 cloud ═══
print("Drawing Fig8a...")
fig, ax = plt.subplots(figsize=(4.25,3.15), constrained_layout=True)
add_density_shadow(ax, df["C1_plot"], df["C2_plot"])
sc = ax.scatter(df["C1_plot"], df["C2_plot"], c=df["S_1_4"], cmap="viridis",
                vmin=0, vmax=1, s=1.15, alpha=0.28, linewidths=0,
                rasterized=True, zorder=3)
add_vc(ax, vc)
style_axis(ax, "(a)")
ax.set_xlim(lims[0],lims[1]); ax.set_ylim(lims[2],lims[3])
cb = fig.colorbar(sc, ax=ax, fraction=0.036, pad=0.012)
cb.set_label(r"$S_{1-4}$", fontsize=8); cb.ax.tick_params(labelsize=7)
vc_legend(ax)
save(fig, "fig8a_compmap_response_cloud_v6")
plt.close(fig)

# ═══ Panel b: T5 cloud ═══
print("Drawing Fig8b...")
fig, ax = plt.subplots(figsize=(4.25,3.15), constrained_layout=True)
add_density_shadow(ax, df["C1_plot"], df["C2_plot"])
sc = ax.scatter(df["C1_plot"], df["C2_plot"], c=df[t5_col].astype(float),
                cmap="cividis", vmin=0, vmax=1, s=1.15, alpha=0.28,
                linewidths=0, rasterized=True, zorder=3)
add_vc(ax, vc)
style_axis(ax, "(b)")
ax.set_xlim(lims[0],lims[1]); ax.set_ylim(lims[2],lims[3])
cb = fig.colorbar(sc, ax=ax, fraction=0.036, pad=0.012)
cb.set_label(r"$T_5$", fontsize=8); cb.ax.tick_params(labelsize=7)
vc_legend(ax)
save(fig, "fig8b_compmap_t5_cloud_v6")
plt.close(fig)

# ═══ Panel c: Pareto map ═══
print("Drawing Fig8c...")
fig, ax = plt.subplots(figsize=(4.25,3.15), constrained_layout=True)
add_density_shadow(ax, df["C1_plot"], df["C2_plot"])
ax.scatter(df["C1_plot"], df["C2_plot"], s=0.95, c="#bdbdbd", alpha=0.22,
           linewidths=0, rasterized=True, zorder=1)
rank_colors = {0:"#B94745",1:"#E58A2A",2:"#4C72B0"}
for r, color in [(2,rank_colors[2]),(1,rank_colors[1]),(0,rank_colors[0])]:
    sub = df[df[rank_col].astype(int)==r]
    ax.scatter(sub["C1_plot"], sub["C2_plot"], s=3.2 if r==0 else 2.4,
               c=color, alpha=0.62 if r==0 else 0.46,
               linewidths=0, rasterized=True, zorder=5)
add_vc(ax, vc)
style_axis(ax, "(c)")
ax.set_xlim(lims[0],lims[1]); ax.set_ylim(lims[2],lims[3])
pareto_legend(ax, rank_colors)
save(fig, "fig8c_compmap_pareto_map_v6")
plt.close(fig)

# ═══ Panel d: pure heatmap ═══
print("Drawing Fig8d...")
heat = vc.set_index("vc_id").loc[vc_order]
score_cols = ["T1","T2","T3","T4","T5"]
mat = heat[score_cols].astype(float).to_numpy()

fig, ax = plt.subplots(figsize=(3.35,2.25), constrained_layout=True)
im = ax.imshow(mat, aspect="auto", cmap="magma", vmin=0, vmax=1)
ax.set_xticks(np.arange(5)); ax.set_xticklabels(["T1","T2","T3","T4","T5"], fontsize=7)
ax.set_yticks(np.arange(7)); ax.set_yticklabels(vc_order, fontsize=7)
ax.tick_params(length=0)
ax.text(-0.16, 1.05, "(d)", transform=ax.transAxes, ha="left", va="bottom",
        fontsize=10.5, fontweight="bold")
for s in ax.spines.values(): s.set_visible(False)
cb = fig.colorbar(im, ax=ax, fraction=0.050, pad=0.020)
cb.set_label("Score", fontsize=7); cb.ax.tick_params(labelsize=6.5)
save(fig, "fig8d_7vc_evidence_heatmap_v6")
plt.close(fig)

# ═══ Save coordinates & build note ═══
df[[cand_col,"C1","C2","C1_plot","C2_plot","S_1_4",t5_col,rank_col]].to_csv(
    os.path.join(OUTDIR,"fig8_compmap_coordinates_v6.csv"), index=False)

note = f"""# Fig.8 composition-map cloud v6 build note
## 2026-06-10

Main change: A_AT/R_Ni axes (v5) caused vertical stripes from discrete 1 at.% grid.
v6 uses CLR+PCA on 6-element composition for a continuous 2D point cloud.

Coordinate construction:
- input: Fe, Co, Ni, Cr, Al, Ti nominal at.% composition
- normalize to sum=1, CLR transform, StandardScaler
- PCA(n_components=2, random_state=42)
- axes: C1, C2
- PC1 var = {pca.explained_variance_ratio_[0]:.4f}, PC2 var = {pca.explained_variance_ratio_[1]:.4f}, total = {pca.explained_variance_ratio_[:2].sum():.4f}

Display jitter: Gaussian (sigma proportional to 0.0045*range), seed=42.
Applied to C1_plot/C2_plot only. Source values unchanged. Not used for VC markers.

Panels:
- (a): {n} candidates, color = S_1-4 = mean(T1,T2,T3,T4)
- (b): {n} candidates, color = T5
- (c): grey cloud + Pareto rank 0/1/2 overlay
- (d): pure 7-VC heatmap (no side annotations, no cell numbers)

VC markers: circle with white halo, fill=profile color, edge=domain (black=ND, red=OOD).

Mainline: 7 VC only. No REP naming. No source values modified.
"""
with open(os.path.join(OUTDIR,"FIG8_BUILD_NOTE_v6.md"),"w",encoding="utf-8") as f:
    f.write(note)

print(f"\nFig.8 composition-map cloud v6 complete. {n} candidates plotted.")
print(f"Outputs: {OUTDIR}")
