"""
Framework inset plots v4 — VISUAL QC REVISED.
All layout issues fixed. No retrain. No HPO. No fake data.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
import numpy as np; import pandas as pd; import os, warnings
warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
FIG_DIR = os.path.join(ROOT,"manuscript/figures/framework_insets_v4_revised")
os.makedirs(FIG_DIR,exist_ok=True); SEED=42; np.random.seed(SEED)

ST = {"navy":"#082B55","blue":"#2468B4","teal":"#159A9C","purple":"#7E57C2","amber":"#E08A24",
      "slate":"#64748B","grey":"#B8C4D2","lgrey":"#D7E2F0","white":"#FFFFFF","gold":"#D99A26",
      "coral":"#E4573D","pale":"#EEF6FF","bg":"#F7FAFD","dark":"#111827",
      "Fe":"#4E79A7","Co":"#7B61B3","Ni":"#E15759","Cr":"#59A14F","Al":"#F28E2B","Ti":"#6B7280"}
plt.rcParams.update({"font.family":"sans-serif","font.sans-serif":["DejaVu Sans","Arial"],
    "figure.facecolor":"white","axes.facecolor":"white","savefig.dpi":300,"savefig.bbox":"tight"})

def save(fig,name):
    for fmt,d in [("svg",300),("pdf",300),("png",1200)]:
        s="_1200dpi" if fmt=="png" else ""; fig.savefig(os.path.join(FIG_DIR,f"{name}{s}.{fmt}"),dpi=d,bbox_inches="tight",facecolor="white",edgecolor="none")
    plt.close(fig); print(f"  {name}")

TASKS=[("HV-reg / HV-high","530","Hardness"),("YS-high","1,067","Yield strength"),("UTS-high","538","Tensile strength"),("EL-good","617","Elongation"),("Phase-risk","4,957","Phase compatibility")]
FEAT_NAMES=["HV-reg","HV-high","YS-high","UTS-high","EL-good","Phase-risk"]
FEAT_C=[50,120,135,137,62,148]; FEAT_BL=180
FEAT_CLR=[ST["blue"]]*2+[ST["teal"]]*2+[ST["purple"]]+[ST["amber"]]
PROF_NAMES=["Balanced","High-str.","Duct.-safe","Phase-cons.","Explor."]
VC_NAMES=["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"]
PROF_SC=np.array([[0.79,0.86,0.72,0.83,0.81],[0.58,0.69,0.48,0.49,0.56],[0.60,0.60,0.59,0.59,0.56],[0.60,0.56,0.64,0.67,0.56],[0.78,0.81,0.71,0.82,0.79],[0.51,0.45,0.59,0.58,0.49],[0.66,0.77,0.56,0.61,0.63]])
VC_C=np.array([[25,19,23,23,4,6],[18,15,29,24,7,7],[22,15,35,18,5,5],[22,21,32,16,4,5],[24,20,23,23,4,6],[20,16,34,24,4,2],[19,16,28,23,6,8]],dtype=float)
EL=["Fe","Co","Ni","Cr","Al","Ti"]; EL_CLR=[ST["Fe"],ST["Co"],ST["Ni"],ST["Cr"],ST["Al"],ST["Ti"]]

# ============ PLOT 1: TASK-RELEASE CARD (fixed) ============
def plot1():
    with plt.rc_context({"font.size":6.5}):
        fig,ax=plt.subplots(figsize=(5.0,1.6)); ax.axis("off")
        # Header
        hdr=[("Task / Stream",0.5),("Records",2.6),("Response",4.1)]
        for txt,x in hdr: ax.text(x,1.35,txt,ha="center",va="center",fontsize=5.5,fontweight="bold",color=ST["slate"])
        # Header underline
        ax.plot([0.1,4.9],[1.22,1.22],color=ST["grey"],linewidth=0.4)
        max_n=4957
        for i,(task,rec_s,resp) in enumerate(TASKS):
            y=1.05-i*0.22; rec=int(rec_s.replace(",",""))
            bw=rec/max_n*1.3
            c=[ST["blue"],ST["teal"],ST["teal"],ST["purple"],ST["amber"]][i]
            ax.text(0.5,y,task,ha="center",va="center",fontsize=6.5,fontweight="bold",color=ST["navy"])
            # Record bar inside cell
            ax.barh(y-0.04,bw,0.10,left=2.6-bw/2,color=c,alpha=0.85,edgecolor="none")
            ax.text(2.6,y,f"{rec_s}",ha="center",va="center",fontsize=6,color=ST["navy"])
            ax.text(4.1,y,resp,ha="center",va="center",fontsize=6,color=ST["navy"])
        ax.set_xlim(0,5); ax.set_ylim(0,1.5)
    save(fig,"inset_task_release_dataset_card_v4_revised")

# ============ PLOT 2: FEATURE SUBSET (fixed legend) ============
def plot2():
    y=np.arange(6)[::-1]
    with plt.rc_context({"font.size":7,"axes.labelsize":7,"xtick.labelsize":6,"ytick.labelsize":7,"axes.linewidth":0.6}):
        fig,ax=plt.subplots(figsize=(3.6,2.1))
        ax.barh(y,[FEAT_BL]*6,height=0.42,color=ST["lgrey"],alpha=0.50,edgecolor="none",zorder=0)
        ax.barh(y,FEAT_C,height=0.38,color=FEAT_CLR,alpha=0.90,edgecolor="white",linewidth=0.3,zorder=2)
        for i,s in enumerate(FEAT_C): ax.text(s+3,y[i],f"{s}",va="center",fontsize=7,color=ST["navy"],fontweight="bold")
        ax.set_yticks(y); ax.set_yticklabels(FEAT_NAMES,fontsize=7)
        ax.set_xlim(0,FEAT_BL*1.15); ax.set_xlabel("Feature count",fontsize=7,color=ST["slate"]); ax.set_xticks([0,90,180])
        ax.spines[["top","right","left"]].set_visible(False); ax.tick_params(left=False)
        # Clean legend: one small box outside data, bottom right
        from matplotlib.patches import Patch
        p1=Patch(facecolor=ST["lgrey"],alpha=0.5,label="Active pool (~180)")
        p2=Patch(facecolor=ST["blue"],alpha=0.9,label="Selected")
        ax.legend(handles=[p1,p2],fontsize=5.5,loc="lower right",framealpha=0.7,edgecolor=ST["grey"],borderpad=0.3)
    save(fig,"inset_feature_subset_bullet_tracks_v4_revised")

# ============ PLOT 3: PARETO (fixed labels) ============
def plot3():
    p=os.path.join(ROOT,"manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv")
    df=pd.read_csv(p)
    vcs={"VC-1":(25,19,23,23,4,6),"VC-2":(18,15,29,24,7,7),"VC-3":(22,15,35,18,5,5),
         "VC-4":(22,21,32,16,4,5),"VC-5":(24,20,23,23,4,6),"VC-6":(20,16,34,24,4,2),"VC-S1":(19,16,28,23,6,8)}
    vr,vi={},set()
    for vn,vt in vcs.items():
        m=df[(abs(df["Fe"]-vt[0])<0.5)&(abs(df["Co"]-vt[1])<0.5)&(abs(df["Ni"]-vt[2])<0.5)&(abs(df["Cr"]-vt[3])<0.5)&(abs(df["Al"]-vt[4])<0.5)&(abs(df["Ti"]-vt[5])<0.5)]
        if len(m)>0: vr[vn]=m.iloc[0]; vi.add(m.index[0])
    ns=min(10000,len(df)); bg=df.drop(index=list(vi)).sample(n=ns-len(vi),random_state=SEED)
    dfp=pd.concat([bg,df.loc[list(vi)]]); ff=dfp["pareto_front_rank"]<=2
    # Carefully tuned manual offsets to avoid all overlap
    offsets={"VC-1":(-14,6),"VC-2":(6,-10),"VC-3":(-18,4),"VC-4":(6,-12),
             "VC-5":(-14,6),"VC-6":(5,-8),"VC-S1":(4,-10)}
    with plt.rc_context({"font.size":6.5,"axes.labelsize":7,"xtick.labelsize":5.5,"ytick.labelsize":5.5,"axes.linewidth":0.5}):
        fig,ax=plt.subplots(figsize=(3.8,3.0))
        ax.scatter(dfp[~ff]["O4"],dfp[~ff]["O1"],c=ST["lgrey"],s=1.2,alpha=0.08,linewidth=0,rasterized=True)
        ax.scatter(dfp[ff]["O4"],dfp[ff]["O1"],c=ST["coral"],s=4,alpha=0.82,linewidth=0,rasterized=True)
        for vn,r in vr.items():
            m2=dfp[(abs(dfp["Fe"]-r["Fe"])<0.5)&(abs(dfp["Co"]-r["Co"])<0.5)&(abs(dfp["Ni"]-r["Ni"])<0.5)&(abs(dfp["Cr"]-r["Cr"])<0.5)&(abs(dfp["Al"]-r["Al"])<0.5)&(abs(dfp["Ti"]-r["Ti"])<0.5)]
            if len(m2)>0:
                rr=m2.iloc[0]; ax.scatter(rr["O4"],rr["O1"],c=ST["gold"],s=40,edgecolors=ST["navy"],linewidth=0.8,zorder=10)
                ox,oy=offsets.get(vn,(4,4))
                ax.annotate(vn,(rr["O4"],rr["O1"]),textcoords="offset points",xytext=(ox,oy),fontsize=5.5,fontweight="bold",color=ST["navy"])
        ax.set_xlabel("Phase compatibility (O4)",fontsize=7,color=ST["slate"])
        ax.set_ylabel("Strengthening benefit (O1)",fontsize=7,color=ST["slate"])
        ax.set_xlim(-0.02,1.02); ax.set_ylim(-0.02,1.02)
        ax.spines[["top","right"]].set_visible(False)
        # Minimal legend, no box
        l1=Line2D([0],[0],marker="o",color="w",markerfacecolor=ST["lgrey"],markersize=5,label="Candidate space")
        l2=Line2D([0],[0],marker="o",color="w",markerfacecolor=ST["coral"],markersize=6,label="Pareto front")
        l3=Line2D([0],[0],marker="o",color="w",markerfacecolor=ST["gold"],markeredgecolor=ST["navy"],markersize=7,label="Selected VC")
        ax.legend(handles=[l1,l2,l3],fontsize=5,loc="lower right",framealpha=0.5,edgecolor="none")
    save(fig,"inset_pareto_projection_density_front_v4_revised")

# ============ PLOT 4: FINGERPRINT MATRIX (no-number, primary) ============
def plot4():
    cmap=LinearSegmentedColormap.from_list("fw_fp2",["#F3EEF8","#C4A8DE","#7B52AB","#3D1A6E"],N=256)
    with plt.rc_context({"font.size":7,"xtick.labelsize":6,"ytick.labelsize":6.5}):
        fig,ax=plt.subplots(figsize=(3.6,2.5))
        im=ax.imshow(PROF_SC,cmap=cmap,aspect="auto",vmin=0.45,vmax=0.86)
        ax.set_xticks(range(5)); ax.set_xticklabels(PROF_NAMES,fontsize=6,rotation=12,ha="right")
        ax.set_yticks(range(7)); ax.set_yticklabels(VC_NAMES,fontsize=6.5,fontweight="bold")
        for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.25)
        for j in range(6): ax.axvline(j-0.5,color="white",linewidth=0.25)
        cbar=plt.colorbar(im,ax=ax,shrink=0.78,pad=0.03); cbar.set_ticks([0.45,0.86])
        cbar.set_ticklabels(["Low","High"]); cbar.ax.tick_params(labelsize=5); cbar.outline.set_linewidth(0.3)
    save(fig,"inset_profile_consensus_fingerprint_v4_revised")

# ============ PLOT 5: RADAR GLYPH (backup, cleaned) ============
def plot5():
    angles=np.linspace(0,2*np.pi,len(PROF_NAMES),endpoint=False).tolist()+[0]
    hl_vc=["VC-1","VC-5","VC-S1"]; hl_c=[ST["blue"],ST["teal"],ST["gold"]]
    with plt.rc_context({"font.size":5.5}):
        fig,ax=plt.subplots(figsize=(2.8,2.6),subplot_kw={"projection":"polar"})
        for i,vn in enumerate(VC_NAMES):
            if vn in hl_vc: continue
            vals=list(PROF_SC[i])+[PROF_SC[i][0]]
            ax.plot(angles,vals,color=ST["grey"],alpha=0.18,lw=0.4)
        for vn,c in zip(hl_vc,hl_c):
            i=VC_NAMES.index(vn)
            vals=list(PROF_SC[i])+[PROF_SC[i][0]]
            ax.plot(angles,vals,color=c,alpha=0.88,lw=1.3,label=vn)
        ax.set_xticks(angles[:-1]); ax.set_xticklabels(PROF_NAMES,fontsize=5.5)
        ax.set_ylim(0.44,0.90); ax.set_yticks([0.6,0.8])
        ax.legend(fontsize=4.5,loc="upper right",bbox_to_anchor=(1.22,1.05))
    save(fig,"inset_profile_consensus_radar_glyph_v4_revised")

# ============ PLOT 6: VC COMPOSITION RIBBON (fixed legend) ============
def plot6():
    y=np.arange(7)[::-1]
    with plt.rc_context({"font.size":7,"axes.labelsize":7,"xtick.labelsize":6,"ytick.labelsize":7}):
        fig,ax=plt.subplots(figsize=(5.2,2.6))
        left=np.zeros(7)
        for j in range(6):
            ax.barh(y,VC_C[:,j],left=left,height=0.58,color=EL_CLR[j],alpha=0.88,edgecolor="white",linewidth=0.3,label=EL[j])
            left+=VC_C[:,j]
        ax.set_yticks(y); ax.set_yticklabels(VC_NAMES,fontsize=7,fontweight="bold")
        ax.set_xlabel("Composition (at.%)",fontsize=7,color=ST["slate"])
        ax.set_xlim(0,105); ax.set_xticks([0,50,100]); ax.invert_yaxis()
        ax.spines[["top","right"]].set_visible(False)
        # Legend ABOVE, compact single row, no overlap
        ax.legend(fontsize=5.5,loc="upper center",ncol=6,framealpha=0.7,edgecolor=ST["grey"],bbox_to_anchor=(0.5,1.12),borderpad=0.3)
    save(fig,"inset_vc_composition_ribbon_v4_revised")

# ============ PLOT 7: COMPOSITION MATRIX (backup only) ============
def plot7():
    cmap=LinearSegmentedColormap.from_list("fw_cmb",["#EEF2F8","#1F4E79"],N=256)
    with plt.rc_context({"font.size":7,"xtick.labelsize":6.5,"ytick.labelsize":6.5}):
        fig,ax=plt.subplots(figsize=(3.2,2.5))
        im=ax.imshow(VC_C,cmap=cmap,aspect="auto",vmin=0,vmax=40)
        ax.set_xticks(range(6)); ax.set_xticklabels(EL,fontsize=6.5,fontweight="bold")
        ax.set_yticks(range(7)); ax.set_yticklabels(VC_NAMES,fontsize=6.5,fontweight="bold")
        for i in range(7):
            for j in range(6):
                v=VC_C[i,j]; clr="white" if v>20 else ST["navy"]
                ax.text(j,i,f"{v:.0f}",ha="center",va="center",fontsize=6.5,fontweight="bold",color=clr)
        for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.3)
        for j in range(7): ax.axvline(j-0.5,color="white",linewidth=0.3)
        cbar=plt.colorbar(im,ax=ax,shrink=0.80,pad=0.03); cbar.set_label("at.%",fontsize=6)
        cbar.ax.tick_params(labelsize=5); cbar.outline.set_linewidth(0.3)
    save(fig,"inset_vc_composition_matrix_backup_v4_revised")

# ============ RUN ============
print("=== Framework Insets v4 Revised ===\n")
plot1(); plot2(); plot3(); plot4(); plot5(); plot6(); plot7()
print(f"\nDone: {FIG_DIR}")
