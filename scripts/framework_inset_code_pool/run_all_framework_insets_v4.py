"""
Framework inset code pool v4 — run_all.
Generates 7 real-data compact inset plots for Figure 1 framework.
No retrain. No HPO. No fake data. Compact embed style — no titles, no captions.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
import numpy as np; import pandas as pd
import os, warnings
warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
FIG_DIR = os.path.join(ROOT,"manuscript/figures/framework_insets_v4")
os.makedirs(FIG_DIR,exist_ok=True); SEED=42; np.random.seed(SEED)

# ============ STYLE ============
ST = {"navy":"#082B55","blue":"#2468B4","teal":"#159A9C","purple":"#7E57C2","amber":"#E08A24",
      "slate":"#64748B","grey":"#B8C4D2","lgrey":"#D7E2F0","white":"#FFFFFF","gold":"#D99A26",
      "coral":"#E4573D","red":"#D9534F","pale":"#EEF6FF","bg":"#F7FAFD","dark":"#111827",
      "Fe":"#4E79A7","Co":"#7B61B3","Ni":"#E15759","Cr":"#59A14F","Al":"#F28E2B","Ti":"#6B7280"}
plt.rcParams.update({"font.family":"sans-serif","font.sans-serif":["DejaVu Sans","Arial"],
    "figure.facecolor":"white","axes.facecolor":"white","savefig.dpi":300,"savefig.bbox":"tight"})

def save(fig,name):
    for fmt,d in [("svg",300),("pdf",300),("png",1200)]:
        s="_1200dpi" if fmt=="png" else ""; fig.savefig(os.path.join(FIG_DIR,f"{name}{s}.{fmt}"),dpi=d,bbox_inches="tight",facecolor="white",edgecolor="none")
    plt.close(fig); print(f"  {name}")

# ============ DATA CONSTANTS ============
TASKS=[("HV-reg / HV-high","530","Hardness"),("YS-high","1,067","Yield strength"),("UTS-high","538","Tensile strength"),("EL-good","617","Elongation"),("Phase-risk","4,957","Phase compatibility")]
FEAT_NAMES=["HV-reg","HV-high","YS-high","UTS-high","EL-good","Phase-risk"]
FEAT_COUNTS=[50,120,135,137,62,148]; FEAT_BASELINE=180
FEAT_COLORS=[ST["blue"]]*2+[ST["teal"]]*2+[ST["purple"]]+[ST["amber"]]
PROFILE_NAMES=["Balanced","High-str.","Duct.-safe","Phase-cons.","Explor."]
VC_NAMES=["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"]
PROF_SCORES=np.array([[0.79,0.86,0.72,0.83,0.81],[0.58,0.69,0.48,0.49,0.56],[0.60,0.60,0.59,0.59,0.56],[0.60,0.56,0.64,0.67,0.56],[0.78,0.81,0.71,0.82,0.79],[0.51,0.45,0.59,0.58,0.49],[0.66,0.77,0.56,0.61,0.63]])
VC_COMP=np.array([[25,19,23,23,4,6],[18,15,29,24,7,7],[22,15,35,18,5,5],[22,21,32,16,4,5],[24,20,23,23,4,6],[20,16,34,24,4,2],[19,16,28,23,6,8]],dtype=float)
EL_NAMES=["Fe","Co","Ni","Cr","Al","Ti"]; EL_COLORS=[ST["Fe"],ST["Co"],ST["Ni"],ST["Cr"],ST["Al"],ST["Ti"]]

# ============ PLOT 1: TASK-RELEASE DATASET CARD ============
def plot1():
    max_n=4957
    with plt.rc_context({"font.size":6.5}):
        fig,ax=plt.subplots(figsize=(4.8,1.8)); ax.axis("off")
        col_labels=["Task","Records","Response"]
        n_rows=len(TASKS)
        # Draw table with embedded record bars
        for i,(task,rec_str,resp) in enumerate(TASKS):
            y=1.0-i*0.18
            rec=int(rec_str.replace(",",""))
            bar_w=rec/max_n*1.8
            # Record bar
            c=[ST["blue"],ST["teal"],ST["teal"],ST["purple"],ST["amber"]][i]
            ax.barh(y-0.85,bar_w,0.08,left=2.0,color=c,alpha=0.85,edgecolor="none")
            ax.text(0.05,0.97-i*0.18,task,transform=ax.transAxes,fontsize=6.5,fontweight="bold",color=ST["navy"],va="top")
            ax.text(2.05,0.97-i*0.18,f"{rec_str} records",transform=ax.transAxes,fontsize=6,color=ST["slate"],va="top")
            ax.text(4.05,0.97-i*0.18,resp,transform=ax.transAxes,fontsize=6,color=ST["navy"],va="top")
        # Header
        ax.text(0.05,1.02,"Task / Stream",transform=ax.transAxes,fontsize=5.5,fontweight="bold",color=ST["slate"])
        ax.text(2.05,1.02,"Records",transform=ax.transAxes,fontsize=5.5,fontweight="bold",color=ST["slate"])
        ax.text(4.05,1.02,"Response",transform=ax.transAxes,fontsize=5.5,fontweight="bold",color=ST["slate"])
        ax.plot([0.02*6,0.98*6],[0.98*1.15,0.98*1.15],color=ST["grey"],linewidth=0.5,clip_on=False)
        ax.set_xlim(0,6); ax.set_ylim(0,1.15)
    save(fig,"inset_task_release_dataset_card_v4")

# ============ PLOT 2: FEATURE SUBSET BULLET TRACKS ============
def plot2():
    y=np.arange(6)[::-1]
    with plt.rc_context({"font.size":7,"axes.labelsize":7,"xtick.labelsize":6,"ytick.labelsize":7,"axes.linewidth":0.6}):
        fig,ax=plt.subplots(figsize=(3.6,2.1))
        # Full track
        ax.barh(y,[FEAT_BASELINE]*6,height=0.42,color=ST["lgrey"],alpha=0.50,edgecolor="none",zorder=0)
        # Selected bars
        ax.barh(y,FEAT_COUNTS,height=0.38,color=FEAT_COLORS,alpha=0.90,edgecolor="white",linewidth=0.3,zorder=2)
        for i,s in enumerate(FEAT_COUNTS): ax.text(s+3,y[i],f"{s}",va="center",fontsize=7,color=ST["navy"],fontweight="bold")
        ax.set_yticks(y); ax.set_yticklabels(FEAT_NAMES,fontsize=7)
        ax.set_xlim(0,FEAT_BASELINE*1.15); ax.set_xlabel("Feature count",fontsize=7,color=ST["slate"])
        ax.set_xticks([0,90,180])
        ax.spines[["top","right","left"]].set_visible(False); ax.tick_params(left=False)
        # Minimal legend outside data
        ax.text(FEAT_BASELINE*0.92,5.5,"Active pool",fontsize=5.5,color=ST["grey"],ha="right")
        ax.text(FEAT_BASELINE*0.92,5.2,"Selected",fontsize=5.5,color=ST["navy"],ha="right")
    save(fig,"inset_feature_subset_bullet_tracks_v4")

# ============ PLOT 3: PARETO PROJECTION ============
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
    manual_offsets={"VC-1":(6,5),"VC-2":(5,-9),"VC-3":(-12,4),"VC-4":(-12,-10),"VC-5":(6,5),"VC-6":(-14,4),"VC-S1":(4,-9)}
    with plt.rc_context({"font.size":6.5,"axes.labelsize":7,"xtick.labelsize":5.5,"ytick.labelsize":5.5,"axes.linewidth":0.5}):
        fig,ax=plt.subplots(figsize=(3.6,2.8))
        ax.scatter(dfp[~ff]["O4"],dfp[~ff]["O1"],c=ST["lgrey"],s=1.2,alpha=0.10,linewidth=0,rasterized=True,label="Candidate space")
        ax.scatter(dfp[ff]["O4"],dfp[ff]["O1"],c=ST["coral"],s=4,alpha=0.80,linewidth=0,rasterized=True,label="Pareto front")
        for vn,r in vr.items():
            m2=dfp[(abs(dfp["Fe"]-r["Fe"])<0.5)&(abs(dfp["Co"]-r["Co"])<0.5)&(abs(dfp["Ni"]-r["Ni"])<0.5)&(abs(dfp["Cr"]-r["Cr"])<0.5)&(abs(dfp["Al"]-r["Al"])<0.5)&(abs(dfp["Ti"]-r["Ti"])<0.5)]
            if len(m2)>0:
                rr=m2.iloc[0]; ax.scatter(rr["O4"],rr["O1"],c=ST["gold"],s=40,edgecolors=ST["navy"],linewidth=0.8,zorder=10)
                ox,oy=manual_offsets.get(vn,(4,4))
                ax.annotate(vn,(rr["O4"],rr["O1"]),textcoords="offset points",xytext=(ox,oy),fontsize=5.5,fontweight="bold",color=ST["navy"])
        ax.set_xlabel("Phase compatibility (O4)",fontsize=7,color=ST["slate"])
        ax.set_ylabel("Strengthening benefit (O1)",fontsize=7,color=ST["slate"])
        ax.legend(fontsize=5.5,loc="lower right",framealpha=0.7,edgecolor=ST["grey"]); ax.spines[["top","right"]].set_visible(False)
        ax.set_xlim(-0.02,1.02); ax.set_ylim(-0.02,1.02)
    save(fig,"inset_pareto_projection_density_front_v4")

# ============ PLOT 4: RADAR GLYPH ============
def plot4():
    angles=np.linspace(0,2*np.pi,len(PROFILE_NAMES),endpoint=False).tolist()+[0]
    hl_vc=["VC-1","VC-5","VC-S1"]; hl_colors=[ST["blue"],ST["teal"],ST["gold"]]
    with plt.rc_context({"font.size":6}):
        fig,ax=plt.subplots(figsize=(3.2,3.0),subplot_kw={"projection":"polar"})
        # Background VCs
        for i,vn in enumerate(VC_NAMES):
            if vn in hl_vc: continue
            vals=list(PROF_SCORES[i])+[PROF_SCORES[i][0]]
            ax.plot(angles,vals,color=ST["grey"],alpha=0.22,lw=0.5)
        # Highlighted VCs
        for vn,c in zip(hl_vc,hl_colors):
            i=VC_NAMES.index(vn)
            vals=list(PROF_SCORES[i])+[PROF_SCORES[i][0]]
            ax.plot(angles,vals,color=c,alpha=0.90,lw=1.5,label=vn)
            ax.fill(angles,vals,color=c,alpha=0.06)
        ax.set_xticks(angles[:-1]); ax.set_xticklabels(PROFILE_NAMES,fontsize=5.8)
        ax.set_ylim(0.42,0.92); ax.set_yticks([0.5,0.7,0.9])
        ax.legend(fontsize=5,loc="upper right",bbox_to_anchor=(1.25,1.08))
    save(fig,"inset_profile_consensus_radar_glyph_v4")

# ============ PLOT 5: FINGERPRINT MATRIX ============
def plot5():
    cmap_f=LinearSegmentedColormap.from_list("fw_finger",["#F0EBF7","#B8A0D4","#7B52AB","#3F1D6E"],N=256)
    for ver,show_nums in [("nonumber",False),("numbered",True)]:
        with plt.rc_context({"font.size":7,"xtick.labelsize":6,"ytick.labelsize":6.5}):
            fig,ax=plt.subplots(figsize=(3.6,2.5))
            im=ax.imshow(PROF_SCORES,cmap=cmap_f,aspect="auto",vmin=0.45,vmax=0.86)
            ax.set_xticks(range(5)); ax.set_xticklabels(PROFILE_NAMES,fontsize=6,rotation=12,ha="right")
            ax.set_yticks(range(7)); ax.set_yticklabels(VC_NAMES,fontsize=6.5,fontweight="bold")
            if show_nums:
                for i in range(7):
                    for j in range(5):
                        v=PROF_SCORES[i,j]; clr="white" if v>0.65 else ST["navy"]
                        ax.text(j,i,f"{v:.2f}",ha="center",va="center",fontsize=5,fontweight="bold",color=clr)
            for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.3)
            for j in range(6): ax.axvline(j-0.5,color="white",linewidth=0.3)
            cbar=plt.colorbar(im,ax=ax,shrink=0.80,pad=0.03); cbar.set_ticks([0.45,0.86])
            cbar.set_ticklabels(["Low","High"]); cbar.ax.tick_params(labelsize=5); cbar.outline.set_linewidth(0.3)
        save(fig,f"inset_profile_consensus_fingerprint_matrix_{ver}_v4")

# ============ PLOT 6: VC COMPOSITION RIBBON ============
def plot6():
    y=np.arange(7)[::-1]
    with plt.rc_context({"font.size":7,"axes.labelsize":7,"xtick.labelsize":6,"ytick.labelsize":7}):
        fig,ax=plt.subplots(figsize=(5.0,2.3))
        left=np.zeros(7)
        for j in range(6):
            ax.barh(y,VC_COMP[:,j],left=left,height=0.55,color=EL_COLORS[j],alpha=0.88,edgecolor="white",linewidth=0.3,label=EL_NAMES[j])
            left+=VC_COMP[:,j]
        ax.set_yticks(y); ax.set_yticklabels(VC_NAMES,fontsize=7,fontweight="bold")
        ax.set_xlabel("Composition (at.%)",fontsize=7,color=ST["slate"])
        ax.set_xlim(0,105); ax.set_xticks([0,50,100]); ax.invert_yaxis()
        ax.spines[["top","right"]].set_visible(False)
        ax.legend(fontsize=5.5,loc="lower right",ncol=6,framealpha=0.7,edgecolor=ST["grey"])
    save(fig,"inset_vc_composition_ribbon_v4")

# ============ PLOT 7: VC COMPOSITION MATRIX (backup) ============
def plot7():
    for cmap_name,cmap in [("blue",LinearSegmentedColormap.from_list("fw_b",["#EEF2F8","#1F4E79"],N=256)),
                            ("diverging",LinearSegmentedColormap.from_list("fw_d",["#2B6CB0","#F7F7F7","#D65F4A"],N=256))]:
        with plt.rc_context({"font.size":7,"xtick.labelsize":6.5,"ytick.labelsize":6.5}):
            fig,ax=plt.subplots(figsize=(3.2,2.5))
            im=ax.imshow(VC_COMP,cmap=cmap,aspect="auto",vmin=0,vmax=40)
            ax.set_xticks(range(6)); ax.set_xticklabels(EL_NAMES,fontsize=6.5,fontweight="bold")
            ax.set_yticks(range(7)); ax.set_yticklabels(VC_NAMES,fontsize=6.5,fontweight="bold")
            for i in range(7):
                for j in range(6):
                    v=VC_COMP[i,j]; clr="white" if v>20 else ST["navy"]
                    ax.text(j,i,f"{v:.0f}",ha="center",va="center",fontsize=6.5,fontweight="bold",color=clr)
            for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.3)
            for j in range(7): ax.axvline(j-0.5,color="white",linewidth=0.3)
            cbar=plt.colorbar(im,ax=ax,shrink=0.80,pad=0.03); cbar.set_label("at.%",fontsize=6)
            cbar.ax.tick_params(labelsize=5); cbar.outline.set_linewidth(0.3)
        save(fig,f"inset_vc_composition_matrix_{cmap_name}_v4")

# ============ RUN ALL ============
print("=== Framework Inset Code Pool v4 ===\n")
plot1(); plot2(); plot3(); plot4(); plot5(); plot6(); plot7()
print(f"\nDone. Output: {FIG_DIR}")
