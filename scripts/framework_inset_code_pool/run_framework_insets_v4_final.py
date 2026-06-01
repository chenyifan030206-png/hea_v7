"""
Framework inset plots v4 — FINAL revisions.
Task card discarded. Legend removed from feature subset. Pareto labels tuned.
Heatmap colorbar narrowed. Ribbon tightened. Radar backup only.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
import numpy as np; import pandas as pd; import os, warnings
warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
FIG_DIR = os.path.join(ROOT,"manuscript/figures/framework_insets_v4_final")
os.makedirs(FIG_DIR,exist_ok=True); SEED=42; np.random.seed(SEED)

ST = {"navy":"#082B55","blue":"#2468B4","teal":"#159A9C","purple":"#7E57C2","amber":"#E08A24",
      "slate":"#64748B","grey":"#B8C4D2","lgrey":"#D7E2F0","white":"#FFFFFF","gold":"#D99A26",
      "coral":"#E4573D","Fe":"#4E79A7","Co":"#7B61B3","Ni":"#E15759","Cr":"#59A14F","Al":"#F28E2B","Ti":"#6B7280"}
plt.rcParams.update({"font.family":"sans-serif","font.sans-serif":["DejaVu Sans","Arial"],
    "figure.facecolor":"white","axes.facecolor":"white","savefig.dpi":300,"savefig.bbox":"tight"})

def save(fig,name):
    for fmt,d in [("svg",300),("pdf",300),("png",1200)]:
        s="_1200dpi" if fmt=="png" else ""; fig.savefig(os.path.join(FIG_DIR,f"{name}{s}.{fmt}"),dpi=d,bbox_inches="tight",facecolor="white",edgecolor="none")
    plt.close(fig); print(f"  {name}")

FEAT_N=["HV-reg","HV-high","YS-high","UTS-high","EL-good","Phase-risk"]
FEAT_C=[50,120,135,137,62,148]; FEAT_B=180
FEAT_CLR=[ST["blue"]]*2+[ST["teal"]]*2+[ST["purple"]]+[ST["amber"]]
PROF_N=["Balanced","High-str.","Duct.-safe","Phase-cons.","Explor."]
VC_N=["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"]
PROF_S=np.array([[0.79,0.86,0.72,0.83,0.81],[0.58,0.69,0.48,0.49,0.56],[0.60,0.60,0.59,0.59,0.56],[0.60,0.56,0.64,0.67,0.56],[0.78,0.81,0.71,0.82,0.79],[0.51,0.45,0.59,0.58,0.49],[0.66,0.77,0.56,0.61,0.63]])
VC_C=np.array([[25,19,23,23,4,6],[18,15,29,24,7,7],[22,15,35,18,5,5],[22,21,32,16,4,5],[24,20,23,23,4,6],[20,16,34,24,4,2],[19,16,28,23,6,8]],dtype=float)
EL=["Fe","Co","Ni","Cr","Al","Ti"]; EL_C=[ST["Fe"],ST["Co"],ST["Ni"],ST["Cr"],ST["Al"],ST["Ti"]]

# ============ A: FEATURE SUBSET — no legend, shift 148, darken x-label ============
def plot_feature():
    y=np.arange(6)[::-1]
    with plt.rc_context({"font.size":7,"axes.labelsize":7.5,"xtick.labelsize":6,"ytick.labelsize":7,"axes.linewidth":0.6}):
        fig,ax=plt.subplots(figsize=(3.6,2.1))
        ax.barh(y,[FEAT_B]*6,height=0.42,color=ST["lgrey"],alpha=0.50,edgecolor="none",zorder=0)
        ax.barh(y,FEAT_C,height=0.38,color=FEAT_CLR,alpha=0.90,edgecolor="white",linewidth=0.3,zorder=2)
        for i,s in enumerate(FEAT_C):
            offset = -6 if s >= 140 else 3
            ax.text(s+offset,y[i],f"{s}",va="center",fontsize=7,color=ST["navy"],fontweight="bold")
        ax.set_yticks(y); ax.set_yticklabels(FEAT_N,fontsize=7)
        ax.set_xlim(0,FEAT_B*1.15); ax.set_xlabel("Feature count",fontsize=7.5,color=ST["navy"],fontweight="bold"); ax.set_xticks([0,90,180])
        ax.spines[["top","right","left"]].set_visible(False); ax.tick_params(left=False)
    save(fig,"inset_feature_subset_bullet_tracks_final")

# ============ B: PARETO — improved labels, more visible background, no legend ============
def plot_pareto():
    p=os.path.join(ROOT,"manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv")
    df=pd.read_csv(p)
    vc_d={"VC-1":(25,19,23,23,4,6),"VC-2":(18,15,29,24,7,7),"VC-3":(22,15,35,18,5,5),
          "VC-4":(22,21,32,16,4,5),"VC-5":(24,20,23,23,4,6),"VC-6":(20,16,34,24,4,2),"VC-S1":(19,16,28,23,6,8)}
    vr,vi={},set()
    for vn,vt in vc_d.items():
        m=df[(abs(df["Fe"]-vt[0])<0.5)&(abs(df["Co"]-vt[1])<0.5)&(abs(df["Ni"]-vt[2])<0.5)&(abs(df["Cr"]-vt[3])<0.5)&(abs(df["Al"]-vt[4])<0.5)&(abs(df["Ti"]-vt[5])<0.5)]
        if len(m)>0: vr[vn]=m.iloc[0]; vi.add(m.index[0])
    ns=min(10000,len(df)); bg=df.drop(index=list(vi)).sample(n=ns-len(vi),random_state=SEED)
    dfp=pd.concat([bg,df.loc[list(vi)]]); ff=dfp["pareto_front_rank"]<=2
    # Tuned offsets for all VCs — no clipping, no overlap
    offs={"VC-1":(-18,7),"VC-2":(7,-11),"VC-3":(-20,5),"VC-4":(8,-13),
          "VC-5":(-20,7),"VC-6":(7,-9),"VC-S1":(5,-12)}
    with plt.rc_context({"font.size":6.5,"axes.labelsize":7.5,"xtick.labelsize":6,"ytick.labelsize":6,"axes.linewidth":0.5}):
        fig,ax=plt.subplots(figsize=(4.0,3.2))
        # Background: more visible
        ax.scatter(dfp[~ff]["O4"],dfp[~ff]["O1"],c=ST["lgrey"],s=1.8,alpha=0.15,linewidth=0,rasterized=True)
        # Pareto front
        ax.scatter(dfp[ff]["O4"],dfp[ff]["O1"],c=ST["coral"],s=5,alpha=0.82,linewidth=0,rasterized=True)
        # VC points
        for vn,r in vr.items():
            m2=dfp[(abs(dfp["Fe"]-r["Fe"])<0.5)&(abs(dfp["Co"]-r["Co"])<0.5)&(abs(dfp["Ni"]-r["Ni"])<0.5)&(abs(dfp["Cr"]-r["Cr"])<0.5)&(abs(dfp["Al"]-r["Al"])<0.5)&(abs(dfp["Ti"]-r["Ti"])<0.5)]
            if len(m2)>0:
                rr=m2.iloc[0]; ax.scatter(rr["O4"],rr["O1"],c=ST["gold"],s=50,edgecolors=ST["navy"],linewidth=0.8,zorder=10)
                ox,oy=offs.get(vn,(4,4))
                ax.annotate(vn,(rr["O4"],rr["O1"]),textcoords="offset points",xytext=(ox,oy),fontsize=6,fontweight="bold",color=ST["navy"])
        ax.set_xlabel("Phase compatibility (O4)",fontsize=7.5,color=ST["navy"],fontweight="bold")
        ax.set_ylabel("Strengthening benefit (O1)",fontsize=7.5,color=ST["navy"],fontweight="bold")
        ax.set_xlim(-0.02,1.02); ax.set_ylim(-0.02,1.02)
        ax.spines[["top","right"]].set_visible(False)
        # Tiny visual cue only — no formal legend
        ax.text(0.03,0.04,"Background: candidate space | Coral: Pareto front | Gold: selected VC",transform=ax.transAxes,fontsize=4.8,color=ST["slate"],alpha=0.7)
    save(fig,"inset_pareto_projection_density_front_final")

# ============ C: PROFILE CONSENSUS HEATMAP — narrower colorbar, smaller labels ============
def plot_heatmap():
    cmap=LinearSegmentedColormap.from_list("fw_fin",["#F3EEF8","#C4A8DE","#7B52AB","#3D1A6E"],N=256)
    with plt.rc_context({"font.size":7,"xtick.labelsize":6,"ytick.labelsize":7}):
        fig,ax=plt.subplots(figsize=(3.8,2.6))
        im=ax.imshow(PROF_S,cmap=cmap,aspect="auto",vmin=0.45,vmax=0.86)
        ax.set_xticks(range(5)); ax.set_xticklabels(PROF_N,fontsize=6.2,rotation=15,ha="right")
        ax.set_yticks(range(7)); ax.set_yticklabels(VC_N,fontsize=7,fontweight="bold")
        for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.25)
        for j in range(6): ax.axvline(j-0.5,color="white",linewidth=0.25)
        cbar=plt.colorbar(im,ax=ax,shrink=0.72,pad=0.03); cbar.set_ticks([0.45,0.86])
        cbar.set_ticklabels(["Low","High"]); cbar.ax.tick_params(labelsize=4.5); cbar.outline.set_linewidth(0.25)
    save(fig,"inset_profile_consensus_heatmap_final")

# ============ D: RADAR GLYPH — backup, further reduced ============
def plot_radar():
    angles=np.linspace(0,2*np.pi,len(PROF_N),endpoint=False).tolist()+[0]
    hl_vc=["VC-1","VC-5","VC-S1"]; hl_c=[ST["blue"],ST["teal"],ST["gold"]]
    with plt.rc_context({"font.size":5}):
        fig,ax=plt.subplots(figsize=(2.6,2.4),subplot_kw={"projection":"polar"})
        for i,vn in enumerate(VC_N):
            if vn in hl_vc: continue
            vals=list(PROF_S[i])+[PROF_S[i][0]]; ax.plot(angles,vals,color=ST["grey"],alpha=0.16,lw=0.35)
        for vn,c in zip(hl_vc,hl_c):
            i=VC_N.index(vn); vals=list(PROF_S[i])+[PROF_S[i][0]]
            ax.plot(angles,vals,color=c,alpha=0.88,lw=1.2,label=vn)
        ax.set_xticks(angles[:-1]); ax.set_xticklabels(PROF_N,fontsize=5.2)
        ax.set_ylim(0.44,0.90); ax.set_yticks([0.6,0.8])
        ax.legend(fontsize=4.2,loc="upper right",bbox_to_anchor=(1.20,1.02))
    save(fig,"inset_profile_consensus_radar_backup_final")

# ============ E: COMPOSITION RIBBON — tighter, darker x-label ============
def plot_ribbon():
    y=np.arange(7)[::-1]
    with plt.rc_context({"font.size":7,"axes.labelsize":7.5,"xtick.labelsize":6,"ytick.labelsize":7}):
        fig,ax=plt.subplots(figsize=(5.2,2.3))
        left=np.zeros(7)
        for j in range(6):
            ax.barh(y,VC_C[:,j],left=left,height=0.65,color=EL_C[j],alpha=0.88,edgecolor="white",linewidth=0.3,label=EL[j])
            left+=VC_C[:,j]
        ax.set_yticks(y); ax.set_yticklabels(VC_N,fontsize=7,fontweight="bold")
        ax.set_xlabel("Composition (at.%)",fontsize=7.5,color=ST["navy"],fontweight="bold")
        ax.set_xlim(0,105); ax.set_xticks([0,50,100]); ax.invert_yaxis()
        ax.spines[["top","right"]].set_visible(False)
        ax.legend(fontsize=5.5,loc="upper center",ncol=6,framealpha=0.7,edgecolor=ST["grey"],bbox_to_anchor=(0.5,1.14),borderpad=0.25)
    save(fig,"inset_vc_composition_ribbon_final")

# ============ RUN ============
print("=== Framework Insets v4 FINAL ===\n")
plot_feature(); plot_pareto(); plot_heatmap(); plot_radar(); plot_ribbon()
print(f"\nDone: {FIG_DIR}")
