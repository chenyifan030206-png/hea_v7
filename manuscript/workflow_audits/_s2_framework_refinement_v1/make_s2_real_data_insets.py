"""
S2 Framework Refinement: Real-data inset thumbnails.
Compact, non-overlapping-with-main-text versions.
Intrinsic-only features where applicable. Read-only from frozen project data.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np; import pandas as pd
import os, warnings
warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
FIG_DIR = os.path.join(ROOT,"manuscript/figures/s2_framework_refinement_v1")
os.makedirs(FIG_DIR, exist_ok=True)

# S2 muted palette
C = {"navy":"#12335A","blue":"#3F79B5","teal":"#278C8C","purple":"#8064B0",
     "amber":"#D78A2A","slate":"#647B9A","grey":"#B8C4D2","lgrey":"#E8ECF2",
     "bg":"#F7FAFD","white":"#FFFFFF","gold":"#C8963E"}

plt.rcParams.update({"font.family":"sans-serif","font.sans-serif":["DejaVu Sans","Arial"],
    "font.size":6,"axes.titlesize":6.5,"axes.labelsize":5.5,"xtick.labelsize":5,"ytick.labelsize":5,
    "axes.linewidth":0.4,"figure.facecolor":"white","axes.facecolor":"white",
    "savefig.dpi":300,"savefig.bbox":"tight"})

def save_all(fig,name):
    for f,d in [("svg",300),("pdf",300),("png",900)]:
        s="_900dpi" if f=="png" else ""; fig.savefig(os.path.join(FIG_DIR,f"{name}{s}.{f}"),dpi=d,bbox_inches="tight")
    plt.close(fig); print(f"  {name} saved")

# ============================================================
# INSET 1: Feature subset thumbnail
# ============================================================
def inset_feature_subset():
    tasks=["HV reg","HV-high","YS-high","UTS-high","EL-good","phase"]
    selected=[50,120,135,137,62,148]
    baseline=180
    colors=[C["blue"]]*2+[C["teal"]]*2+[C["purple"]]+[C["amber"]]
    y=np.arange(len(tasks))
    fig,ax=plt.subplots(figsize=(2.6,1.5))
    # Baseline reference
    ax.barh(y,[baseline]*6,height=0.5,color=C["lgrey"],alpha=0.6,edgecolor="none",zorder=0)
    ax.barh(y,selected,height=0.42,color=colors,alpha=0.85,edgecolor="white",linewidth=0.3,zorder=2)
    for i,(s,b) in enumerate(zip(selected,[baseline]*6)):
        ax.text(s+3,i,f"{s}",va="center",fontsize=5,color=C["navy"])
    ax.set_yticks(y); ax.set_yticklabels(tasks,fontsize=5.5)
    ax.set_xlim(0,baseline*1.18); ax.invert_yaxis()
    ax.spines[["top","right","left"]].set_visible(False); ax.tick_params(left=False,labelsize=5)
    ax.set_xlabel("Features",fontsize=5.5,color=C["slate"])
    save_all(fig,"inset_feature_subset_thumbnail")

# ============================================================
# INSET 2: Pareto projection thumbnail
# ============================================================
def inset_pareto():
    p=os.path.join(ROOT,"manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv")
    df=pd.read_csv(p)
    vc_tuples={"VC-1":(25,19,23,23,4,6),"VC-2":(18,15,29,24,7,7),"VC-3":(22,15,35,18,5,5),
               "VC-4":(22,21,32,16,4,5),"VC-5":(24,20,23,23,4,6),"VC-6":(20,16,34,24,4,2),
               "VC-S1":(19,16,28,23,6,8)}
    # Match VCs
    vc_rows={}
    vc_ids=set()
    for vn,vt in vc_tuples.items():
        m=df[(abs(df["Fe"]-vt[0])<0.5)&(abs(df["Co"]-vt[1])<0.5)&(abs(df["Ni"]-vt[2])<0.5)&(abs(df["Cr"]-vt[3])<0.5)&(abs(df["Al"]-vt[4])<0.5)&(abs(df["Ti"]-vt[5])<0.5)]
        if len(m)>0: vc_rows[vn]=m.iloc[0]; vc_ids.add(m.index[0])
    # Sample background, keep VCs
    n_s=min(12000,len(df))
    bg=df.drop(index=list(vc_ids)).sample(n=n_s-len(vc_ids),random_state=42)
    dfp=pd.concat([bg,df.loc[list(vc_ids)]])
    is_front=dfp["pareto_front_rank"]<=2
    fig,ax=plt.subplots(figsize=(2.4,1.9))
    dom=dfp[~is_front]
    ax.scatter(dom["O4"],dom["O1"],c=C["lgrey"],s=1.5,alpha=0.18,linewidth=0,rasterized=True)
    fr=dfp[is_front]
    ax.scatter(fr["O4"],fr["O1"],c=C["teal"],s=3,alpha=0.55,linewidth=0,rasterized=True)
    for vn,r in vc_rows.items():
        m2=dfp[(abs(dfp["Fe"]-r["Fe"])<0.5)&(abs(dfp["Co"]-r["Co"])<0.5)&(abs(dfp["Ni"]-r["Ni"])<0.5)&(abs(dfp["Cr"]-r["Cr"])<0.5)&(abs(dfp["Al"]-r["Al"])<0.5)&(abs(dfp["Ti"]-r["Ti"])<0.5)]
        if len(m2)>0:
            rr=m2.iloc[0]; ax.scatter(rr["O4"],rr["O1"],c=C["gold"],s=22,edgecolors=C["navy"],linewidth=0.5,zorder=10)
            if vn in ["VC-1","VC-5","VC-S1"]:
                ax.annotate(vn,(rr["O4"],rr["O1"]),textcoords="offset points",xytext=(3,3),fontsize=4.5,fontweight="bold",color=C["navy"])
    ax.set_xlabel("Phase compat.",fontsize=5.5,color=C["slate"])
    ax.set_ylabel("Streng. benefit",fontsize=5.5,color=C["slate"])
    ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=4.5)
    save_all(fig,"inset_pareto_projection_thumbnail")

# ============================================================
# INSET 3: Profile consensus thumbnail
# ============================================================
def inset_consensus():
    prof=pd.read_csv(os.path.join(ROOT,"manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/09_REFERENCE_PROFILE_SCALARIZATION.csv"))
    pareto=pd.read_csv(os.path.join(ROOT,"manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv"))
    vc_tuples={"VC-1":(25,19,23,23,4,6),"VC-2":(18,15,29,24,7,7),"VC-3":(22,15,35,18,5,5),
               "VC-4":(22,21,32,16,4,5),"VC-5":(24,20,23,23,4,6),"VC-6":(20,16,34,24,4,2),
               "VC-S1":(19,16,28,23,6,8)}
    vc_ids={}
    for vn,vt in vc_tuples.items():
        m=pareto[(abs(pareto["Fe"]-vt[0])<0.5)&(abs(pareto["Co"]-vt[1])<0.5)&(abs(pareto["Ni"]-vt[2])<0.5)&(abs(pareto["Cr"]-vt[3])<0.5)&(abs(pareto["Al"]-vt[4])<0.5)&(abs(pareto["Ti"]-vt[5])<0.5)]
        if len(m)>0: vc_ids[vn]=m.iloc[0]["candidate_id_or_row"]
    rows=[]
    for vn,cid in vc_ids.items():
        for _,r in prof[prof["candidate_id_or_row"]==cid].iterrows():
            rows.append({"VC":vn,"profile":r["profile_name"],"score":r["profile_score"]})
    mat=pd.DataFrame(rows).pivot(index="VC",columns="profile",values="score")
    nm={"balanced_strong_tough":"Bal.","high_strength":"High-str.","ductility_safe":"Duct.-safe",
        "phase_safe":"Phase-cons.","exploration_boundary":"Explor."}
    mat=mat.rename(columns=nm)
    cols=["Bal.","High-str.","Duct.-safe","Phase-cons.","Explor."]
    mat=mat.reindex(index=["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"],columns=cols)
    cmap_cons=LinearSegmentedColormap.from_list("s2_heat",["#E8ECF2","#3F79B5","#12335A"],N=256)
    fig,ax=plt.subplots(figsize=(2.4,1.6))
    im=ax.imshow(mat.values,cmap=cmap_cons,aspect="auto",vmin=0,vmax=1)
    ax.set_xticks(range(5)); ax.set_xticklabels(mat.columns,fontsize=4.5,rotation=15,ha="right")
    ax.set_yticks(range(7)); ax.set_yticklabels(mat.index,fontsize=5,fontweight="bold")
    for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.3)
    for j in range(6): ax.axvline(j-0.5,color="white",linewidth=0.3)
    cbar=plt.colorbar(im,ax=ax,shrink=0.82,pad=0.03)
    cbar.set_ticks([0,1]); cbar.set_ticklabels(["Low","High"]); cbar.ax.tick_params(labelsize=4); cbar.outline.set_linewidth(0.3)
    save_all(fig,"inset_profile_consensus_thumbnail")

# ============================================================
# INSET 4: VC composition matrix thumbnail
# ============================================================
def inset_vc_matrix():
    comps=np.array([[25,19,23,23,4,6],[18,15,29,24,7,7],[22,15,35,18,5,5],
                     [22,21,32,16,4,5],[24,20,23,23,4,6],[20,16,34,24,4,2],[19,16,28,23,6,8]],dtype=float)
    cmap_vc=LinearSegmentedColormap.from_list("s2_vc",["#F0F4F8","#8BADC9","#3F79B5","#12335A"],N=256)
    fig,ax=plt.subplots(figsize=(2.2,1.55))
    im=ax.imshow(comps,cmap=cmap_vc,aspect="auto",vmin=0,vmax=40)
    ax.set_xticks(range(6)); ax.set_xticklabels(["Fe","Co","Ni","Cr","Al","Ti"],fontsize=5,fontweight="bold")
    ax.set_yticks(range(7)); ax.set_yticklabels(["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"],fontsize=5,fontweight="bold")
    for i in range(7):
        for j in range(6):
            v=comps[i,j]; clr="white" if v>20 else C["navy"]
            ax.text(j,i,f"{v:.0f}",ha="center",va="center",fontsize=4.5,fontweight="bold",color=clr)
    for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.3)
    for j in range(7): ax.axvline(j-0.5,color="white",linewidth=0.3)
    cbar=plt.colorbar(im,ax=ax,shrink=0.82,pad=0.03)
    cbar.set_label("at.%",fontsize=5); cbar.ax.tick_params(labelsize=4); cbar.outline.set_linewidth(0.3)
    save_all(fig,"inset_vc_composition_matrix_thumbnail")

# ============================================================
# RUN
# ============================================================
print("=== S2 Real-Data Insets ===\n")
inset_feature_subset()
inset_pareto()
inset_consensus()
inset_vc_matrix()
print("\nDone. 4 insets generated.")

# Source trace
trace=pd.DataFrame([
    {"inset":"feature_subset","source":"Methods 3.2 source pack","columns":"task,n_features","filter":"none","real":True,"outputs":"svg/pdf/png","overlap_risk":"medium","caveat":"Baseline 180 from active manifests; compact S2 thumbnail, not full figure"},
    {"inset":"pareto_projection","source":"08_PARETO_FRONT_ASSIGNMENT.csv","columns":"O1,O4,pareto_front_rank,Fe-Ti","filter":"none","real":True,"outputs":"svg/pdf/png","overlap_risk":"high","caveat":"S2 thumbnail uses O4 vs O1 (inverted axes from main text), fewer annotations"},
    {"inset":"profile_consensus","source":"09_REFERENCE_PROFILE_SCALARIZATION.csv","columns":"profile_name,profile_score","filter":"VC matched only","real":True,"outputs":"svg/pdf/png","overlap_risk":"medium","caveat":"S2 thumbnail: no cell values, compact colormap, simplified labels"},
    {"inset":"vc_composition_matrix","source":"PROJECT_HANDOFF_LOG.md VC table","columns":"Fe,Co,Ni,Cr,Al,Ti","filter":"none","real":True,"outputs":"svg/pdf/png","overlap_risk":"medium","caveat":"S2 thumbnail: compact, no value annotations beyond integers"},
])
trace.to_csv(os.path.join(ROOT,"manuscript/workflow_audits/_s2_framework_refinement_v1/S2_INSET_SOURCE_TRACE.csv"),index=False)
