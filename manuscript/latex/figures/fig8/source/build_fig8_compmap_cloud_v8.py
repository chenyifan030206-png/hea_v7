"""Fig.8 v8 — layout-only revision of v7. Fixed axes, no panel labels, Times New Roman."""
import os, sys, warnings
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from scipy.ndimage import gaussian_filter
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
OUT = os.path.join(ROOT, "manuscript", "latex", "figures", "fig8")
os.makedirs(OUT, exist_ok=True)
FULL = os.path.join(ROOT, "reports", "derived_rep_cand_v1", "11_REP_CAND_FULL_RANKING.csv")
VC_R = os.path.join(ROOT, "manuscript", "workflow_audits",
    "s4_4_validation_composition_lineage_audit_20260610", "S4_4_7VC_ROLE_TABLE.csv")

# ═══ Times New Roman ═══
plt.rcParams.update({
    "font.family": "Times New Roman",
    "font.serif": ["Times New Roman", "Times", "Nimbus Roman No9 L", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.unicode_minus": False,
    "font.size": 7,
    "axes.linewidth": 0.7,
    "figure.facecolor": "white",
})

# ═══ helpers (identical to v7) ═══
def c_ood(x):
    if pd.isna(x): return "unknown"
    s = str(x).strip().lower().replace("-","_").replace(" ","_")
    if s in ("near","near_domain","in_domain","supported"): return "near_domain"
    if s in ("out","out_domain","out_of_domain","ood"): return "out_of_domain"
    if s in ("extreme","extreme_ood"): return "extreme_ood"
    return s

def c_prof(x):
    if pd.isna(x): return "unknown"
    s = str(x).strip().lower().replace("-","_").replace(" ","_")
    return {"phase_safe":"phase_safe","high_strength":"high_strength",
            "ductility_safe":"ductility_safe","balanced_strong_tough":"balanced_strong_tough",
            "exploration_boundary":"exploration_boundary"}.get(s, s)

def pcol(p):
    return {"phase_safe":"#4DA66A","high_strength":"#C44E52","ductility_safe":"#4C72B0",
            "balanced_strong_tough":"#8064A2","exploration_boundary":"#E58A2A"}.get(c_prof(p),"#999999")

def clr(comp):
    comp = np.asarray(comp, float); comp = comp/comp.sum(axis=1,keepdims=True)
    eps = 1e-9; lc = np.log(comp+eps); return lc - lc.mean(axis=1,keepdims=True)

def robust_asinh(s, sf=1.8):
    s = np.asarray(s,float); med = np.nanmedian(s)
    q25,q75 = np.nanpercentile(s,[25,75]); iqr = q75-q25
    if not np.isfinite(iqr) or iqr<=0: iqr = np.nanstd(s)
    if not np.isfinite(iqr) or iqr<=0: iqr = 1.0
    return np.arcsinh((s-med)/(iqr*sf))

def robust_limits(x, y, xq=(0.2,99.8), yq=(0.2,99.8), pf=0.045):
    xlo,xhi = np.nanpercentile(x,xq); ylo,yhi = np.nanpercentile(y,yq)
    xp = pf*(xhi-xlo); yp = pf*(yhi-ylo)
    return xlo-xp, xhi+xp, ylo-yp, yhi+yp

def include_vc(lims, vc):
    xlo,xhi,ylo,yhi = lims
    xlo=min(xlo,vc["C1_plot"].min()); xhi=max(xhi,vc["C1_plot"].max())
    ylo=min(ylo,vc["C2_plot"].min()); yhi=max(yhi,vc["C2_plot"].max())
    xp=0.035*(xhi-xlo); yp=0.035*(yhi-ylo)
    return xlo-xp, xhi+xp, ylo-yp, yhi+yp

def density_shadow(ax, x, y, nx=420, ny=340, sigma=1.8):
    x,y=np.asarray(x,float),np.asarray(y,float); f=np.isfinite(x)&np.isfinite(y); x,y=x[f],y[f]
    cnt, xe, ye = np.histogram2d(x,y,bins=[nx,ny])
    cnt=gaussian_filter(cnt.T,sigma=sigma); d=np.log1p(cnt)
    if np.nanmax(d)>0: d=d/np.nanmax(d)
    pos=cnt[cnt>0]; a=np.zeros_like(cnt)
    if len(pos):
        lo,hi=np.percentile(pos,5),np.percentile(pos,99)
        a=np.clip((cnt-lo)/(hi-lo+1e-9),0,1)**0.65
    ax.imshow(d,extent=[xe[0],xe[-1],ye[0],ye[-1]],origin="lower",cmap="Greys",
              alpha=np.clip(a*0.18,0,0.18),interpolation="bilinear",aspect="auto",zorder=0)

def style(ax):
    """v8: no panel label, just axis labels and ticks."""
    ax.set_xlabel(r"C1*", fontsize=8)
    ax.set_ylabel(r"C2*", fontsize=8)
    ax.tick_params(labelsize=7, length=3)
    for sp in ax.spines.values(): sp.set_linewidth(0.75); sp.set_color("#333333")

def add_vc(ax, vc):
    off = {"VC-1":(6,8),"VC-5":(6,-9),"VC-2":(-16,7),"VC-3":(-18,6),
           "VC-4":(6,-9),"VC-6":(6,7),"VC-S1":(-18,-8)}
    moff = {"VC-1":(-0.025,0.015),"VC-5":(0.025,-0.015),
            "VC-2":(0.020,0.010),"VC-S1":(-0.020,-0.010)}
    for _,r in vc.iterrows():
        fc=pcol(r["profile"]); o=c_ood(r["ood_status"])
        ed="black" if o=="near_domain" else "#C44E52"; lw=1.0 if o=="near_domain" else 1.2
        jx,jy=moff.get(r["vc_id"],(0.0,0.0))
        ax.scatter(r["C1_plot"]+jx,r["C2_plot"]+jy,s=44,marker="o",
                   facecolor="white",edgecolor="white",linewidth=0.4,zorder=19)
        ax.scatter(r["C1_plot"]+jx,r["C2_plot"]+jy,s=26,marker="o",
                   facecolor=fc,edgecolor=ed,linewidth=lw,zorder=20)
        dx,dy=off.get(r["vc_id"],(6,6))
        ax.annotate(r["vc_id"],xy=(r["C1_plot"]+jx,r["C2_plot"]+jy),
                    xytext=(dx,dy),textcoords="offset points",fontsize=5.9,
                    ha="left",va="center",
                    arrowprops=dict(arrowstyle="-",lw=0.35,color="#555555"),
                    bbox=dict(boxstyle="round,pad=0.04",fc="white",ec="none",alpha=0.55),zorder=25)

def vc_legend(ax, loc="upper right"):
    h=[Line2D([0],[0],marker="o",linestyle="None",markerfacecolor="white",
              markeredgecolor="black",markeredgewidth=1.2,color="black",
              label="ND VC",markersize=4.8),
       Line2D([0],[0],marker="o",linestyle="None",markerfacecolor="white",
              markeredgecolor="#C44E52",markeredgewidth=1.2,color="#C44E52",
              label="OOD VC",markersize=4.8)]
    ax.legend(handles=h,loc=loc,frameon=True,framealpha=0.88,fontsize=5.8,
              borderpad=0.22,handletextpad=0.38)

def pareto_legend(ax, rc, loc="upper right"):
    h=[Patch(facecolor=rc[0],edgecolor="none",label="rank 0"),
       Patch(facecolor=rc[1],edgecolor="none",label="rank 1"),
       Patch(facecolor=rc[2],edgecolor="none",label="rank 2"),
       Line2D([0],[0],marker="o",linestyle="None",markerfacecolor="white",
              markeredgecolor="black",markeredgewidth=1.2,color="black",
              label="7 VC",markersize=4.8)]
    ax.legend(handles=h,loc=loc,frameon=True,framealpha=0.88,fontsize=5.8,
              borderpad=0.22,handletextpad=0.38)

def save(fig,name):
    fig.savefig(os.path.join(OUT,name+".pdf"),dpi=600)
    fig.savefig(os.path.join(OUT,name+".png"),dpi=450)

# ═══ 1. Load (identical to v7) ═══
df=pd.read_csv(FULL); vr=pd.read_csv(VC_R)
print(f"Loaded: {len(df)} candidates")
cand="candidate_id_or_row"; fe,co,ni,cr,al,ti="Fe","Co","Ni","Cr","Al","Ti"
rk="pareto_front_rank"; ood_c="OOD_warning"; prof_c="best_profile"
t1="O1_hardness_benefit"; t2="O2_strength_threshold"; t3="O3_ductility_safety"
t4="O4_phase_safety"; t5="O5_applicability_boundary"

df[ood_c]=df[ood_c].map(c_ood); df[prof_c]=df[prof_c].map(c_prof)
df["S_1_4"]=df[[t1,t2,t3,t4]].astype(float).mean(axis=1)

# ═══ 2. PCA (identical to v7) ═══
print("PCA...")
comp=df[[fe,co,ni,cr,al,ti]].astype(float).to_numpy()
X=StandardScaler().fit_transform(clr(comp))
pca=PCA(n_components=2,random_state=42); coords=pca.fit_transform(X)
df["C1"]=coords[:,0]; df["C2"]=coords[:,1]
e1,e2=pca.explained_variance_ratio_[0],pca.explained_variance_ratio_[1]
print(f"  PC1={e1:.4f} PC2={e2:.4f} sum={e1+e2:.4f}")

# ═══ 3. Robust display transform (identical to v7) ═══
print("Robust asinh display...")
df["C1d"]=robust_asinh(df["C1"]); df["C2d"]=robust_asinh(df["C2"])
rng=np.random.default_rng(42)
sx=0.0025*(df["C1d"].max()-df["C1d"].min())
sy=0.0025*(df["C2d"].max()-df["C2d"].min())
df["C1_plot"]=df["C1d"]+rng.normal(0,sx,size=len(df))
df["C2_plot"]=df["C2d"]+rng.normal(0,sy,size=len(df))
n=len(df)

# ═══ 4. 7 VC (identical to v7) ═══
vcm={"VC-1":{"cid":"CAND_46825","profile":"phase_safe"},
     "VC-2":{"cid":"CAND_00002","profile":"high_strength"},
     "VC-3":{"cid":"CAND_25895","profile":"ductility_safe"},
     "VC-4":{"cid":"CAND_28842","profile":"ductility_safe"},
     "VC-5":{"cid":"CAND_41073","profile":"phase_safe"},
     "VC-6":{"cid":"CAND_13154","profile":"ductility_safe"},
     "VC-S1":{"cid":"CAND_06516","profile":"high_strength"}}
vo=["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"]
vrs=[]
for vi,vi2 in vcm.items():
    rw=df[df[cand]==vi2["cid"]]; r=rw.iloc[0]
    vrs.append({"vc_id":vi,"candidate_id":vi2["cid"],
        "C1":r["C1"],"C2":r["C2"],"C1_plot":r["C1_plot"],"C2_plot":r["C2_plot"],
        "profile":vi2["profile"],"ood_status":r[ood_c],"pareto_rank":int(r[rk]),
        "T1":r[t1],"T2":r[t2],"T3":r[t3],"T4":r[t4],"T5":r[t5]})
vc=pd.DataFrame(vrs); vc["vc_id"]=pd.Categorical(vc["vc_id"],categories=vo,ordered=True)
vc=vc.sort_values("vc_id")
print(f"  VCs: {len(vc)}")

# ═══ 5. Shared limits & ticks ═══
lims=robust_limits(df["C1_plot"],df["C2_plot"])
lims=include_vc(lims,vc)
shared_xlim = (lims[0], lims[1])
shared_ylim = (lims[2], lims[3])
shared_xticks = np.linspace(shared_xlim[0], shared_xlim[1], 5)
shared_yticks = np.linspace(shared_ylim[0], shared_ylim[1], 5)
print(f"  shared xlim: {shared_xlim}  ylim: {shared_ylim}")
print(f"  shared xticks: {shared_xticks}")
print(f"  shared yticks: {shared_yticks}")

# ═══ 6. Fixed layout dimensions ═══
# All three cloud panels use identical figure size and axes box.
# (a) and (b) have colorbar; (c) uses same axes box but no colorbar.
FIG_W, FIG_H = 4.25, 3.15
AX_LEFT, AX_BOTTOM, AX_W, AX_H = 0.14, 0.14, 0.66, 0.78
CBAR_LEFT, CBAR_BOTTOM, CBAR_W, CBAR_H = 0.83, 0.22, 0.030, 0.58

# ═══ Panel a: response cloud ═══
print("Drawing (a)...")
fig = plt.figure(figsize=(FIG_W, FIG_H))
ax = fig.add_axes([AX_LEFT, AX_BOTTOM, AX_W, AX_H])
density_shadow(ax, df["C1_plot"], df["C2_plot"])
sc = ax.scatter(df["C1_plot"], df["C2_plot"], c=df["S_1_4"], cmap="viridis",
                vmin=0, vmax=1, s=0.95, alpha=0.28, linewidths=0,
                rasterized=True, zorder=3)
add_vc(ax, vc)
style(ax)
ax.set_xlim(shared_xlim); ax.set_ylim(shared_ylim)
ax.set_xticks(shared_xticks); ax.set_yticks(shared_yticks)
cax = fig.add_axes([CBAR_LEFT, CBAR_BOTTOM, CBAR_W, CBAR_H])
cb = fig.colorbar(sc, cax=cax)
cb.set_label(r"$S_{1-4}$", fontsize=8); cb.ax.tick_params(labelsize=7)
vc_legend(ax)
save(fig, "fig8a_compmap_response_cloud_v8")
plt.close(fig)

# ═══ Panel b: T5 cloud ═══
print("Drawing (b)...")
fig = plt.figure(figsize=(FIG_W, FIG_H))
ax = fig.add_axes([AX_LEFT, AX_BOTTOM, AX_W, AX_H])
density_shadow(ax, df["C1_plot"], df["C2_plot"])
sc = ax.scatter(df["C1_plot"], df["C2_plot"], c=df[t5].astype(float), cmap="cividis",
                vmin=0, vmax=1, s=0.95, alpha=0.28, linewidths=0,
                rasterized=True, zorder=3)
add_vc(ax, vc)
style(ax)
ax.set_xlim(shared_xlim); ax.set_ylim(shared_ylim)
ax.set_xticks(shared_xticks); ax.set_yticks(shared_yticks)
cax = fig.add_axes([CBAR_LEFT, CBAR_BOTTOM, CBAR_W, CBAR_H])
cb = fig.colorbar(sc, cax=cax)
cb.set_label(r"$T_5$", fontsize=8); cb.ax.tick_params(labelsize=7)
vc_legend(ax)
save(fig, "fig8b_compmap_t5_cloud_v8")
plt.close(fig)

# ═══ Panel c: Pareto map (same axes box, no colorbar) ═══
print("Drawing (c)...")
fig = plt.figure(figsize=(FIG_W, FIG_H))
ax = fig.add_axes([AX_LEFT, AX_BOTTOM, AX_W, AX_H])
density_shadow(ax, df["C1_plot"], df["C2_plot"])
ax.scatter(df["C1_plot"], df["C2_plot"], s=0.75, c="#bdbdbd", alpha=0.18,
           linewidths=0, rasterized=True, zorder=1)
rc = {0:"#B94745", 1:"#E58A2A", 2:"#4C72B0"}
for r, color in [(2,rc[2]),(1,rc[1]),(0,rc[0])]:
    sub = df[df[rk].astype(int)==r]
    ax.scatter(sub["C1_plot"], sub["C2_plot"], s=2.4 if r==0 else 1.9,
               c=color, alpha=0.58 if r==0 else 0.44,
               linewidths=0, rasterized=True, zorder=5)
add_vc(ax, vc)
style(ax)
ax.set_xlim(shared_xlim); ax.set_ylim(shared_ylim)
ax.set_xticks(shared_xticks); ax.set_yticks(shared_yticks)
pareto_legend(ax, rc)
save(fig, "fig8c_compmap_pareto_map_v8")
plt.close(fig)

# ═══ Panel d: heatmap ═══
print("Drawing (d)...")
heat = vc.set_index("vc_id").loc[vo]
scols = ["T1","T2","T3","T4","T5"]; mat = heat[scols].astype(float).to_numpy()

fig, ax = plt.subplots(figsize=(3.45, 2.35), constrained_layout=True)
im = ax.imshow(mat, aspect="auto", cmap="magma", vmin=0, vmax=1)
ax.set_xticks(np.arange(5)); ax.set_xticklabels(["T1","T2","T3","T4","T5"], fontsize=7)
ax.set_yticks(np.arange(7)); ax.set_yticklabels(vo, fontsize=7)
ax.tick_params(length=0)

for i in range(7):
    for j in range(5):
        val = mat[i,j]
        ax.text(j, i, f"{val:.2f}", ha="center", va="center", fontsize=5.8,
                color="white" if val < 0.55 else "black")

for s in ax.spines.values(): s.set_visible(False)
cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.018)
cb.set_label("Score", fontsize=7); cb.ax.tick_params(labelsize=6.2)
save(fig, "fig8d_7vc_evidence_heatmap_v8")
plt.close(fig)

# ═══ Build note ═══
note = f"""# Fig.8 v8 build note
## 2026-06-11

v8 is a layout-only revision of v7. No source scores, candidate IDs,
Pareto ranks, profiles, OOD status, VC identities, or selection logic were modified.

Changes from v7:
1. Removed all panel labels (a)(b)(c)(d) for manual assembly.
2. Fixed axes boxes: all three cloud panels use identical
   figsize=({FIG_W},{FIG_H}) and axes rect=[{AX_LEFT},{AX_BOTTOM},{AX_W},{AX_H}].
3. Shared xlim={shared_xlim}, ylim={shared_ylim}.
4. Shared 5 ticks per axis: xticks=[{shared_xticks[0]:.2f}..{shared_xticks[-1]:.2f}].
5. Font set to Times New Roman (fallback: Times, Nimbus Roman No9 L, DejaVu Serif).

Coordinate pipeline (unchanged from v7):
  Fe,Co,Ni,Cr,Al,Ti → normalize → CLR → StandardScaler → PCA → C1/C2
  C1/C2 → robust_asinh → C1d/C2d → tiny Gaussian jitter → C1_plot/C2_plot

PCA: PC1={e1:.4f}, PC2={e2:.4f}, sum={e1+e2:.4f}.
All {n} candidates used. 7 VC only. No REP naming.
No source values modified. No table generated. No PDF compiled.
"""
with open(os.path.join(OUT, "FIG8_BUILD_NOTE_v8.md"), "w", encoding="utf-8") as f:
    f.write(note)

print(f"\nFig.8 v8 complete. {n} candidates plotted.")
print(f"Outputs: {OUT}")
