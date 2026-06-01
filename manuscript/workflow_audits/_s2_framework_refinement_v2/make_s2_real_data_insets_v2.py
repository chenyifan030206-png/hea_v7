"""
S2 Real-Data Inset Visual Refinement v2.
All 4 insets × 2 versions (embed + standalone).
Distinct palettes per inset. Thumbnail style — no titles, compact axes.
Real project data only. Read-only. No retrain. No HPO.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np; import pandas as pd; import os, warnings
warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
FIG_DIR = os.path.join(ROOT, "manuscript/figures/s2_framework_refinement_v2")
AUDIT_DIR = os.path.join(ROOT, "manuscript/workflow_audits/_s2_framework_refinement_v2")
os.makedirs(FIG_DIR, exist_ok=True); os.makedirs(AUDIT_DIR, exist_ok=True)

# ============================================================
# UNIFIED S2 PALETTE
# ============================================================
P = {"navy":"#0B2748","blue":"#3F79B5","teal":"#278C8C","purple":"#8064B0",
     "amber":"#D78A2A","slate":"#647B9A","grey":"#B8C4D2","lgrey":"#E8ECF2",
     "white":"#FFFFFF","gold":"#D99A2B","bg":"#F7FAFD","red":"#C44E52"}

plt.rcParams.update({"font.family":"sans-serif","font.sans-serif":["DejaVu Sans","Arial"],
    "figure.facecolor":"white","axes.facecolor":"white","savefig.dpi":300,"savefig.bbox":"tight"})

def save_embed(fig, name):
    for f,d in [("svg",300),("pdf",300),("png",900)]:
        s="_900dpi" if f=="png" else ""; fig.savefig(os.path.join(FIG_DIR,f"{name}{s}.{f}"),dpi=d,bbox_inches="tight")
    plt.close(fig); print(f"  {name}")

def save_standalone(fig, name):
    for f,d in [("svg",300),("pdf",300),("png",900)]:
        s="_900dpi" if f=="png" else ""; fig.savefig(os.path.join(FIG_DIR,f"{name}{s}.{f}"),dpi=d,bbox_inches="tight")
    plt.close(fig); print(f"  {name}")

# ============================================================
# EMBED STYLE — tiny, no title, compact
# ============================================================
ES = {"font.size":5.5,"axes.titlesize":0,"axes.labelsize":5.5,"xtick.labelsize":5,
      "ytick.labelsize":5,"axes.linewidth":0.5,"xtick.major.width":0.4,"ytick.major.width":0.4}

# ============================================================
# INSET 1: FEATURE SUBSET
# ============================================================
def inset_feature_subset():
    tasks=["HV-reg","HV","YS","UTS","EL","Phase"]
    selected=[50,120,135,137,62,148]; baseline=180
    colors=[P["blue"]]*2+[P["teal"]]*2+[P["purple"]]+[P["amber"]]
    y=np.arange(len(tasks))

    # Embed
    with plt.rc_context(ES):
        fig,ax=plt.subplots(figsize=(2.2,1.25))
        ax.barh(y,[baseline]*6,height=0.48,color=P["lgrey"],alpha=0.55,edgecolor="none",zorder=0)
        ax.barh(y,selected,height=0.40,color=colors,alpha=0.90,edgecolor="white",linewidth=0.25,zorder=2)
        for i,s in enumerate(selected): ax.text(s+3,i,f"{s}",va="center",fontsize=4.8,color=P["navy"])
        ax.set_yticks(y); ax.set_yticklabels(tasks,fontsize=5)
        ax.set_xlim(0,baseline*1.15); ax.invert_yaxis()
        ax.spines[["top","right","left"]].set_visible(False); ax.tick_params(left=False)
        ax.set_xticks([0,100,180])
    save_embed(fig,"inset_feature_subset_embed_v2")

    # Standalone
    with plt.rc_context({**ES,"font.size":6.5,"axes.labelsize":6.5,"xtick.labelsize":6,"ytick.labelsize":6}):
        fig,ax=plt.subplots(figsize=(3.5,2.0))
        ax.barh(y,[baseline]*6,height=0.50,color=P["lgrey"],alpha=0.55,edgecolor="none",zorder=0,label="Active pool (~180)")
        ax.barh(y,selected,height=0.42,color=colors,alpha=0.90,edgecolor="white",linewidth=0.3,zorder=2,label="Selected subset")
        for i,s in enumerate(selected): ax.text(s+4,i,f"{s}",va="center",fontsize=6.5,color=P["navy"])
        ax.set_yticks(y); ax.set_yticklabels(tasks,fontsize=6.5)
        ax.set_xlim(0,baseline*1.18); ax.invert_yaxis(); ax.set_xlabel("Feature count",fontsize=6.5,color=P["slate"])
        ax.spines[["top","right","left"]].set_visible(False); ax.tick_params(left=False)
        ax.legend(fontsize=5.5,loc="lower right",framealpha=0.7)
    save_standalone(fig,"inset_feature_subset_standalone_v2")

# ============================================================
# INSET 2: PARETO PROJECTION
# ============================================================
def inset_pareto():
    p=os.path.join(ROOT,"manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv")
    df=pd.read_csv(p)
    vcs={"VC-1":(25,19,23,23,4,6),"VC-2":(18,15,29,24,7,7),"VC-3":(22,15,35,18,5,5),
         "VC-4":(22,21,32,16,4,5),"VC-5":(24,20,23,23,4,6),"VC-6":(20,16,34,24,4,2),"VC-S1":(19,16,28,23,6,8)}
    vr,vi={},set()
    for vn,vt in vcs.items():
        m=df[(abs(df["Fe"]-vt[0])<0.5)&(abs(df["Co"]-vt[1])<0.5)&(abs(df["Ni"]-vt[2])<0.5)&(abs(df["Cr"]-vt[3])<0.5)&(abs(df["Al"]-vt[4])<0.5)&(abs(df["Ti"]-vt[5])<0.5)]
        if len(m)>0: vr[vn]=m.iloc[0]; vi.add(m.index[0])
    ns=min(10000,len(df)); bg=df.drop(index=list(vi)).sample(n=ns-len(vi),random_state=42)
    dfp=pd.concat([bg,df.loc[list(vi)]]); ff=dfp["pareto_front_rank"]<=2

    # Embed
    with plt.rc_context(ES):
        fig,ax=plt.subplots(figsize=(2.0,1.55))
        dom=dfp[~ff]; ax.scatter(dom["O4"],dom["O1"],c=P["lgrey"],s=1.2,alpha=0.12,linewidth=0,rasterized=True)
        fr=dfp[ff]; ax.scatter(fr["O4"],fr["O1"],c=P["teal"],s=2.5,alpha=0.60,linewidth=0,rasterized=True)
        for vn,r in vr.items():
            m2=dfp[(abs(dfp["Fe"]-r["Fe"])<0.5)&(abs(dfp["Co"]-r["Co"])<0.5)&(abs(dfp["Ni"]-r["Ni"])<0.5)&(abs(dfp["Cr"]-r["Cr"])<0.5)&(abs(dfp["Al"]-r["Al"])<0.5)&(abs(dfp["Ti"]-r["Ti"])<0.5)]
            if len(m2)>0:
                rr=m2.iloc[0]; ax.scatter(rr["O4"],rr["O1"],c=P["gold"],s=18,edgecolors=P["navy"],linewidth=0.4,zorder=10)
                if vn in ["VC-1","VC-5","VC-S1"]:
                    ax.annotate(vn,(rr["O4"],rr["O1"]),textcoords="offset points",xytext=(2,2),fontsize=4,fontweight="bold",color=P["navy"])
        ax.set_xlabel("Phase compat.",fontsize=5,color=P["slate"]); ax.set_ylabel("Streng. benefit",fontsize=5,color=P["slate"])
        ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=4.5)
    save_embed(fig,"inset_pareto_projection_embed_v2")

    # Standalone
    with plt.rc_context({**ES,"font.size":6.5,"xtick.labelsize":6,"ytick.labelsize":6}):
        fig,ax=plt.subplots(figsize=(3.2,2.4))
        ax.scatter(dom["O4"],dom["O1"],c=P["lgrey"],s=1.5,alpha=0.15,linewidth=0,rasterized=True,label="Candidate space")
        ax.scatter(fr["O4"],fr["O1"],c=P["teal"],s=3.5,alpha=0.65,linewidth=0,rasterized=True,label="Non-dominated")
        for vn,r in vr.items():
            m2=dfp[(abs(dfp["Fe"]-r["Fe"])<0.5)&(abs(dfp["Co"]-r["Co"])<0.5)&(abs(dfp["Ni"]-r["Ni"])<0.5)&(abs(dfp["Cr"]-r["Cr"])<0.5)&(abs(dfp["Al"]-r["Al"])<0.5)&(abs(dfp["Ti"]-r["Ti"])<0.5)]
            if len(m2)>0:
                rr=m2.iloc[0]; ax.scatter(rr["O4"],rr["O1"],c=P["gold"],s=30,edgecolors=P["navy"],linewidth=0.6,zorder=10)
                ax.annotate(vn,(rr["O4"],rr["O1"]),textcoords="offset points",xytext=(3,3),fontsize=5.5,fontweight="bold",color=P["navy"])
        ax.set_xlabel("Phase compatibility (O4)",fontsize=6.5,color=P["slate"])
        ax.set_ylabel("Strengthening benefit (O1)",fontsize=6.5,color=P["slate"])
        ax.legend(fontsize=5,loc="lower right",framealpha=0.7); ax.spines[["top","right"]].set_visible(False)
    save_standalone(fig,"inset_pareto_projection_standalone_v2")

# ============================================================
# INSET 3: PROFILE CONSENSUS (lavender-purple palette)
# ============================================================
def inset_consensus():
    prof=pd.read_csv(os.path.join(ROOT,"manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/09_REFERENCE_PROFILE_SCALARIZATION.csv"))
    pareto=pd.read_csv(os.path.join(ROOT,"manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv"))
    vcs={"VC-1":(25,19,23,23,4,6),"VC-2":(18,15,29,24,7,7),"VC-3":(22,15,35,18,5,5),
         "VC-4":(22,21,32,16,4,5),"VC-5":(24,20,23,23,4,6),"VC-6":(20,16,34,24,4,2),"VC-S1":(19,16,28,23,6,8)}
    vid={}
    for vn,vt in vcs.items():
        m=pareto[(abs(pareto["Fe"]-vt[0])<0.5)&(abs(pareto["Co"]-vt[1])<0.5)&(abs(pareto["Ni"]-vt[2])<0.5)&(abs(pareto["Cr"]-vt[3])<0.5)&(abs(pareto["Al"]-vt[4])<0.5)&(abs(pareto["Ti"]-vt[5])<0.5)]
        if len(m)>0: vid[vn]=m.iloc[0]["candidate_id_or_row"]
    rows=[]
    for vn,cid in vid.items():
        for _,r in prof[prof["candidate_id_or_row"]==cid].iterrows():
            rows.append({"VC":vn,"profile":r["profile_name"],"score":r["profile_score"]})
    mat=pd.DataFrame(rows).pivot(index="VC",columns="profile",values="score")
    nm={"balanced_strong_tough":"Bal.","high_strength":"High-str.","ductility_safe":"Duct.","phase_safe":"Phase-c.","exploration_boundary":"Explor."}
    mat=mat.rename(columns=nm)
    cols=["Bal.","High-str.","Duct.","Phase-c.","Explor."]; mat=mat.reindex(index=["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"],columns=cols)
    # Lavender-purple palette: distinct from blue composition matrix
    cmap_cons=LinearSegmentedColormap.from_list("s2_lavender",["#F7F1E6","#D2BCE0","#8A5DBF","#5B2D8E"],N=256)

    # Embed
    with plt.rc_context(ES):
        fig,ax=plt.subplots(figsize=(2.0,1.35))
        im=ax.imshow(mat.values,cmap=cmap_cons,aspect="auto",vmin=0,vmax=1)
        ax.set_xticks(range(5)); ax.set_xticklabels(mat.columns,fontsize=4,rotation=15,ha="right")
        ax.set_yticks(range(7)); ax.set_yticklabels(mat.index,fontsize=4.5,fontweight="bold")
        for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.25)
        for j in range(6): ax.axvline(j-0.5,color="white",linewidth=0.25)
        cbar=plt.colorbar(im,ax=ax,shrink=0.78,pad=0.03)
        cbar.set_ticks([0,1]); cbar.set_ticklabels(["L","H"]); cbar.ax.tick_params(labelsize=3.5); cbar.outline.set_linewidth(0.25)
    save_embed(fig,"inset_profile_consensus_embed_v2")

    # Standalone
    with plt.rc_context({**ES,"font.size":7,"xtick.labelsize":6,"ytick.labelsize":6}):
        fig,ax=plt.subplots(figsize=(3.2,2.1))
        im=ax.imshow(mat.values,cmap=cmap_cons,aspect="auto",vmin=0,vmax=1)
        ax.set_xticks(range(5)); ax.set_xticklabels(mat.columns,fontsize=6,rotation=15,ha="right")
        ax.set_yticks(range(7)); ax.set_yticklabels(mat.index,fontsize=6.5,fontweight="bold")
        for i in range(7):
            for j in range(5):
                v=mat.values[i,j]
                if not np.isnan(v):
                    ax.text(j,i,f"{v:.2f}",ha="center",va="center",fontsize=4.5,fontweight="bold",color="white" if v>0.5 else P["navy"])
        for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.3)
        for j in range(6): ax.axvline(j-0.5,color="white",linewidth=0.3)
        cbar=plt.colorbar(im,ax=ax,shrink=0.82,pad=0.03)
        cbar.set_ticks([0,1]); cbar.set_ticklabels(["Low","High"]); cbar.ax.tick_params(labelsize=5); cbar.outline.set_linewidth(0.3)
    save_standalone(fig,"inset_profile_consensus_standalone_v2")

# ============================================================
# INSET 4: VC COMPOSITION MATRIX (restrained blue)
# ============================================================
def inset_vc_matrix():
    comps=np.array([[25,19,23,23,4,6],[18,15,29,24,7,7],[22,15,35,18,5,5],
                     [22,21,32,16,4,5],[24,20,23,23,4,6],[20,16,34,24,4,2],[19,16,28,23,6,8]],dtype=float)
    cmap_vc=LinearSegmentedColormap.from_list("s2_vc2",["#EEF2F5","#8FB3CF","#1F4E79"],N=256)

    # Embed
    with plt.rc_context(ES):
        fig,ax=plt.subplots(figsize=(1.85,1.30))
        im=ax.imshow(comps,cmap=cmap_vc,aspect="auto",vmin=0,vmax=40)
        ax.set_xticks(range(6)); ax.set_xticklabels(["Fe","Co","Ni","Cr","Al","Ti"],fontsize=4.5,fontweight="bold")
        ax.set_yticks(range(7)); ax.set_yticklabels(["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"],fontsize=4.5,fontweight="bold")
        for i in range(7):
            for j in range(6):
                v=comps[i,j]; clr="white" if v>20 else P["navy"]
                ax.text(j,i,f"{v:.0f}",ha="center",va="center",fontsize=4,fontweight="bold",color=clr)
        for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.25)
        for j in range(7): ax.axvline(j-0.5,color="white",linewidth=0.25)
        cbar=plt.colorbar(im,ax=ax,shrink=0.78,pad=0.03)
        cbar.set_label("at.%",fontsize=4); cbar.ax.tick_params(labelsize=3.5); cbar.outline.set_linewidth(0.25)
    save_embed(fig,"inset_vc_composition_matrix_embed_v2")

    # Standalone
    with plt.rc_context({**ES,"font.size":7,"xtick.labelsize":6.5,"ytick.labelsize":6.5}):
        fig,ax=plt.subplots(figsize=(3.0,2.2))
        im=ax.imshow(comps,cmap=cmap_vc,aspect="auto",vmin=0,vmax=40)
        ax.set_xticks(range(6)); ax.set_xticklabels(["Fe","Co","Ni","Cr","Al","Ti"],fontsize=6.5,fontweight="bold")
        ax.set_yticks(range(7)); ax.set_yticklabels(["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"],fontsize=6.5,fontweight="bold")
        for i in range(7):
            for j in range(6):
                v=comps[i,j]; clr="white" if v>20 else P["navy"]
                ax.text(j,i,f"{v:.0f}",ha="center",va="center",fontsize=6.5,fontweight="bold",color=clr)
        for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.3)
        for j in range(7): ax.axvline(j-0.5,color="white",linewidth=0.3)
        cbar=plt.colorbar(im,ax=ax,shrink=0.82,pad=0.03)
        cbar.set_label("at.%",fontsize=6); cbar.ax.tick_params(labelsize=5.5); cbar.outline.set_linewidth(0.3)
    save_standalone(fig,"inset_vc_composition_matrix_standalone_v2")

# ============================================================
# RUN
# ============================================================
print("=== S2 Inset Visual Refinement v2 ===\n")
inset_feature_subset()
inset_pareto()
inset_consensus()
inset_vc_matrix()

# Source trace
trace=pd.DataFrame([
    {"inset":"feature_subset","version":"embed/standalone","source":"Methods 3.2 pack","values_changed":"NO","norm":"none","palette":"multi-evidence (blue/teal/purple/amber)","overlap_risk":"medium","caveat":"Baseline 180; compact S2 thumbnail"},
    {"inset":"pareto_projection","version":"embed/standalone","source":"08_PARETO_FRONT_ASSIGNMENT.csv","values_changed":"NO","norm":"none","palette":"grey + teal + gold","overlap_risk":"high","caveat":"O4 vs O1 axes; 3 VC labels only in embed"},
    {"inset":"profile_consensus","version":"embed/standalone","source":"09_REFERENCE_PROFILE_SCALARIZATION.csv","values_changed":"NO","norm":"none","palette":"ivory-lavender-purple (#F7F1E6 to #5B2D8E)","overlap_risk":"medium","caveat":"Distinct from blue composition matrix; standalone shows cell values"},
    {"inset":"vc_composition_matrix","version":"embed/standalone","source":"Handoff log VC table","values_changed":"NO","norm":"none","palette":"restrained blue (#EEF2F5 to #1F4E79)","overlap_risk":"medium","caveat":"Compact color matrix; distinct from lavender consensus"},
])
trace.to_csv(os.path.join(AUDIT_DIR,"S2_INSET_SOURCE_TRACE_V2.csv"),index=False)
print("\nDone. 8 inset versions generated.")
