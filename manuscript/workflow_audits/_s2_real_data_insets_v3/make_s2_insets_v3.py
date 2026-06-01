"""
S2 Real-Data Inset Assets v3.
All data from user-provided confirmed values + project audit files.
5 figure types: data table, feature subset, Pareto, profile consensus (radar+heatmap), VC matrix (blue+contrast).
All embed + standalone versions. svg/pdf/1200dpi png.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
import numpy as np; import pandas as pd; import os, warnings
warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
FIG_DIR = os.path.join(ROOT,"manuscript/figures/s2_real_data_insets_v3")
AUDIT_DIR = os.path.join(ROOT,"manuscript/workflow_audits/_s2_real_data_insets_v3")
os.makedirs(FIG_DIR,exist_ok=True); os.makedirs(AUDIT_DIR,exist_ok=True)

P = {"navy":"#0B2748","blue":"#3F79B5","teal":"#278C8C","purple":"#8064B0",
     "amber":"#D78A2A","slate":"#647B9A","grey":"#B8C4D2","lgrey":"#EEF2F5",
     "white":"#FFFFFF","gold":"#D99A2B","red":"#D65F4A","coral":"#D95F4A",
     "bg":"#F7FAFD","dark":"#111827"}

plt.rcParams.update({"font.family":"sans-serif","font.sans-serif":["DejaVu Sans","Arial"],
    "figure.facecolor":"white","axes.facecolor":"white","savefig.dpi":300,"savefig.bbox":"tight"})

def save_embed(fig,name):
    for f,d in [("svg",300),("pdf",300),("png",1200)]:
        s="_1200dpi" if f=="png" else ""; fig.savefig(os.path.join(FIG_DIR,f"{name}{s}.{f}"),dpi=d,bbox_inches="tight")
    plt.close(fig); print(f"  {name}")

# ============================================================
# 1. DATA RELEASE COUNT TABLE
# ============================================================
def make_data_table():
    tasks = [("HV-reg / HV-high","530","Hardness"),
             ("YS-high","1,067","Yield strength"),
             ("UTS-high","538","Tensile strength"),
             ("EL-good","617","Elongation"),
             ("Phase-risk","4,957","Phase compatibility")]
    # Embed
    with plt.rc_context({"font.size":5}):
        fig,ax=plt.subplots(figsize=(2.8,1.3)); ax.axis("off")
        col_labels=["Task/Stream","Records","Data type"]
        cell_text=[[t[0],t[1],t[2]] for t in tasks]
        tab=ax.table(cellText=cell_text,colLabels=col_labels,cellLoc="center",loc="center")
        tab.auto_set_font_size(False); tab.set_fontsize(5)
        for key,cell in tab.get_celld().items():
            cell.set_edgecolor(P["grey"]); cell.set_linewidth(0.3)
            if key[0]==0: cell.set_facecolor("#D6E4F0"); cell.get_text().set_fontweight("bold"); cell.get_text().set_color(P["navy"])
            else: cell.set_facecolor(P["white"]); cell.get_text().set_color(P["navy"])
    save_embed(fig,"s2_data_release_counts_table_embed_v3")
    # Standalone
    with plt.rc_context({"font.size":7}):
        fig,ax=plt.subplots(figsize=(4.5,2.0)); ax.axis("off")
        tab=ax.table(cellText=cell_text,colLabels=col_labels,cellLoc="center",loc="center")
        tab.auto_set_font_size(False); tab.set_fontsize(7)
        for key,cell in tab.get_celld().items():
            cell.set_edgecolor(P["grey"]); cell.set_linewidth(0.4)
            if key[0]==0: cell.set_facecolor("#D6E4F0"); cell.get_text().set_fontweight("bold"); cell.get_text().set_color(P["navy"])
            else: cell.set_facecolor(P["white"]); cell.get_text().set_color(P["navy"])
    save_embed(fig,"s2_data_release_counts_table_standalone_v3")

# ============================================================
# 2. FEATURE SUBSET
# ============================================================
def make_feature_subset():
    tasks=["HV-reg","HV","YS","UTS","EL","Phase"]
    selected=[50,120,135,137,62,148]; baseline=180
    colors=[P["blue"]]*2+[P["teal"]]*2+[P["purple"]]+[P["amber"]]
    y=np.arange(len(tasks))
    # Embed
    with plt.rc_context({"font.size":5,"axes.labelsize":5,"xtick.labelsize":4.5,"ytick.labelsize":4.5,"axes.linewidth":0.4}):
        fig,ax=plt.subplots(figsize=(2.0,1.15))
        ax.barh(y,[baseline]*6,height=0.45,color=P["lgrey"],alpha=0.55,edgecolor="none",zorder=0)
        ax.barh(y,selected,height=0.38,color=colors,alpha=0.92,edgecolor="white",linewidth=0.2,zorder=2)
        for i,s in enumerate(selected): ax.text(s+3,i,f"{s}",va="center",fontsize=4.5,color=P["navy"])
        ax.set_yticks(y); ax.set_yticklabels(tasks,fontsize=4.5); ax.set_xlim(0,baseline*1.15); ax.invert_yaxis()
        ax.spines[["top","right","left"]].set_visible(False); ax.tick_params(left=False); ax.set_xticks([0,100,180])
    save_embed(fig,"s2_feature_subset_embed_v3")
    # Standalone
    with plt.rc_context({"font.size":7,"axes.labelsize":7,"xtick.labelsize":6,"ytick.labelsize":6.5,"axes.linewidth":0.5}):
        fig,ax=plt.subplots(figsize=(3.5,2.0))
        ax.barh(y,[baseline]*6,height=0.50,color=P["lgrey"],alpha=0.55,edgecolor="none",zorder=0,label="Active pool (~180)")
        ax.barh(y,selected,height=0.42,color=colors,alpha=0.90,edgecolor="white",linewidth=0.3,zorder=2,label="Selected")
        for i,s in enumerate(selected): ax.text(s+4,i,f"{s}",va="center",fontsize=7,color=P["navy"])
        ax.set_yticks(y); ax.set_yticklabels(tasks,fontsize=7); ax.set_xlim(0,baseline*1.18)
        ax.invert_yaxis(); ax.set_xlabel("Feature count",fontsize=7,color=P["slate"])
        ax.spines[["top","right","left"]].set_visible(False); ax.tick_params(left=False)
        ax.legend(fontsize=6,loc="lower right",framealpha=0.7)
    save_embed(fig,"s2_feature_subset_standalone_v3")

# ============================================================
# 3. PARETO PROJECTION — O4 vs O1, 7 VCs highlighted
# ============================================================
def make_pareto():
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
    print(f"  Pareto: {len(vr)}/7 VCs matched | non-dominated: {ff.sum()}")

    # Embed
    with plt.rc_context({"font.size":5,"axes.labelsize":5,"xtick.labelsize":4.5,"ytick.labelsize":4.5,"axes.linewidth":0.4}):
        fig,ax=plt.subplots(figsize=(2.0,1.55))
        ax.scatter(dfp[~ff]["O4"],dfp[~ff]["O1"],c=P["lgrey"],s=1.0,alpha=0.10,linewidth=0,rasterized=True)
        ax.scatter(dfp[ff]["O4"],dfp[ff]["O1"],c=P["coral"],s=3.0,alpha=0.72,linewidth=0,rasterized=True)
        for vn,r in vr.items():
            m2=dfp[(abs(dfp["Fe"]-r["Fe"])<0.5)&(abs(dfp["Co"]-r["Co"])<0.5)&(abs(dfp["Ni"]-r["Ni"])<0.5)&(abs(dfp["Cr"]-r["Cr"])<0.5)&(abs(dfp["Al"]-r["Al"])<0.5)&(abs(dfp["Ti"]-r["Ti"])<0.5)]
            if len(m2)>0:
                rr=m2.iloc[0]; ax.scatter(rr["O4"],rr["O1"],c=P["gold"],s=16,edgecolors=P["navy"],linewidth=0.3,zorder=10)
        ax.set_xlabel("Phase compat.",fontsize=4.5,color=P["slate"]); ax.set_ylabel("Streng. benefit",fontsize=4.5,color=P["slate"])
        ax.spines[["top","right"]].set_visible(False)
    save_embed(fig,"s2_pareto_projection_embed_v3")

    # Standalone
    with plt.rc_context({"font.size":7,"axes.labelsize":7,"xtick.labelsize":6,"ytick.labelsize":6,"axes.linewidth":0.5}):
        fig,ax=plt.subplots(figsize=(3.4,2.6))
        ax.scatter(dfp[~ff]["O4"],dfp[~ff]["O1"],c=P["lgrey"],s=1.2,alpha=0.12,linewidth=0,rasterized=True,label="Candidate space")
        ax.scatter(dfp[ff]["O4"],dfp[ff]["O1"],c=P["coral"],s=4,alpha=0.72,linewidth=0,rasterized=True,label="Non-dominated")
        for vn,r in vr.items():
            m2=dfp[(abs(dfp["Fe"]-r["Fe"])<0.5)&(abs(dfp["Co"]-r["Co"])<0.5)&(abs(dfp["Ni"]-r["Ni"])<0.5)&(abs(dfp["Cr"]-r["Cr"])<0.5)&(abs(dfp["Al"]-r["Al"])<0.5)&(abs(dfp["Ti"]-r["Ti"])<0.5)]
            if len(m2)>0:
                rr=m2.iloc[0]; ax.scatter(rr["O4"],rr["O1"],c=P["gold"],s=35,edgecolors=P["navy"],linewidth=0.6,zorder=10)
                ax.annotate(vn,(rr["O4"],rr["O1"]),textcoords="offset points",xytext=(4,4),fontsize=5.5,fontweight="bold",color=P["navy"])
        ax.set_xlabel("Phase compatibility (O4)",fontsize=7,color=P["slate"])
        ax.set_ylabel("Strengthening benefit (O1)",fontsize=7,color=P["slate"])
        ax.legend(fontsize=5.5,loc="lower right",framealpha=0.7); ax.spines[["top","right"]].set_visible(False)
    save_embed(fig,"s2_pareto_projection_standalone_v3")

# ============================================================
# 4. PROFILE CONSENSUS — Radar + Heatmap
# ============================================================
def make_profile_consensus():
    profiles=["Bal.","High-str.","Duct.-safe","Phase-c.","Explor."]
    vc_labels=["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"]
    scores=np.array([[0.79,0.86,0.72,0.83,0.81],[0.58,0.69,0.48,0.49,0.56],
                     [0.60,0.60,0.59,0.59,0.56],[0.60,0.56,0.64,0.67,0.56],
                     [0.78,0.81,0.71,0.82,0.79],[0.51,0.45,0.59,0.58,0.49],
                     [0.66,0.77,0.56,0.61,0.63]])
    angles=np.linspace(0,2*np.pi,len(profiles),endpoint=False).tolist()+[0]

    # Highlight key VCs
    hl_colors={"VC-1":P["blue"],"VC-5":P["teal"],"VC-S1":P["gold"]}
    muted=[P["lgrey"]]*7

    # RADAR embed
    with plt.rc_context({"font.size":4.5,"axes.labelsize":4.5,"xtick.labelsize":4,"ytick.labelsize":4,"axes.linewidth":0.3}):
        fig,ax=plt.subplots(figsize=(2.2,1.8),subplot_kw={"projection":"polar"})
        for i,(vn,sc) in enumerate(zip(vc_labels,scores)):
            vals=list(sc)+[sc[0]]
            c=hl_colors.get(vn,None)
            if c: alpha=0.85; lw=0.9; ls="-"
            else: c=P["grey"]; alpha=0.35; lw=0.4; ls="-"
            ax.fill(vals,angles,alpha=0.04,color=c); ax.plot(angles,vals,color=c,alpha=alpha,lw=lw,ls=ls)
        ax.set_xticks(angles[:-1]); ax.set_xticklabels(profiles,fontsize=4)
        ax.set_ylim(0.35,0.90); ax.set_yticks([0.4,0.6,0.8]); ax.tick_params(pad=0.5)
    save_embed(fig,"s2_profile_consensus_radar_embed_v3")

    # RADAR standalone
    with plt.rc_context({"font.size":6.5}):
        fig,ax=plt.subplots(figsize=(3.5,3.0),subplot_kw={"projection":"polar"})
        for i,(vn,sc) in enumerate(zip(vc_labels,scores)):
            vals=list(sc)+[sc[0]]
            c=hl_colors.get(vn,P["grey"]); alpha=0.85 if vn in hl_colors else 0.35
            lw=1.2 if vn in hl_colors else 0.5
            ax.plot(angles,vals,color=c,alpha=alpha,lw=lw,ls="-",label=vn)
        ax.set_xticks(angles[:-1]); ax.set_xticklabels(profiles,fontsize=6.5)
        ax.set_ylim(0.35,0.90); ax.set_yticks([0.4,0.6,0.8])
        ax.legend(fontsize=5,loc="upper right",bbox_to_anchor=(1.25,1.05))
    save_embed(fig,"s2_profile_consensus_radar_standalone_v3")

    # HEATMAP embed
    cmap_h=LinearSegmentedColormap.from_list("s3_lav",["#F7F1E6","#D2BCE0","#8A5DBF","#5B2D8E"],N=256)
    with plt.rc_context({"font.size":4.5,"axes.labelsize":4.5,"xtick.labelsize":3.8,"ytick.labelsize":4.2,"axes.linewidth":0.3}):
        fig,ax=plt.subplots(figsize=(2.0,1.3))
        im=ax.imshow(scores,cmap=cmap_h,aspect="auto",vmin=0,vmax=1)
        ax.set_xticks(range(5)); ax.set_xticklabels(profiles,fontsize=3.5,rotation=12,ha="right")
        ax.set_yticks(range(7)); ax.set_yticklabels(vc_labels,fontsize=4,fontweight="bold")
        for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.2)
        for j in range(6): ax.axvline(j-0.5,color="white",linewidth=0.2)
        cbar=plt.colorbar(im,ax=ax,shrink=0.75,pad=0.03)
        cbar.set_ticks([0,1]); cbar.set_ticklabels(["L","H"]); cbar.ax.tick_params(labelsize=3); cbar.outline.set_linewidth(0.2)
    save_embed(fig,"s2_profile_consensus_heatmap_embed_v3")

    # HEATMAP standalone
    with plt.rc_context({"font.size":7,"xtick.labelsize":6,"ytick.labelsize":6.5}):
        fig,ax=plt.subplots(figsize=(3.2,2.2))
        im=ax.imshow(scores,cmap=cmap_h,aspect="auto",vmin=0,vmax=1)
        ax.set_xticks(range(5)); ax.set_xticklabels(profiles,fontsize=6,rotation=12,ha="right")
        ax.set_yticks(range(7)); ax.set_yticklabels(vc_labels,fontsize=6.5,fontweight="bold")
        for i in range(7):
            for j in range(5):
                v=scores[i,j]; ax.text(j,i,f"{v:.2f}",ha="center",va="center",fontsize=4.8,fontweight="bold",color="white" if v>0.5 else P["navy"])
        for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.2)
        for j in range(6): ax.axvline(j-0.5,color="white",linewidth=0.2)
        cbar=plt.colorbar(im,ax=ax,shrink=0.82,pad=0.03); cbar.set_ticks([0,1])
        cbar.set_ticklabels(["Low","High"]); cbar.ax.tick_params(labelsize=5); cbar.outline.set_linewidth(0.2)
    save_embed(fig,"s2_profile_consensus_heatmap_standalone_v3")

# ============================================================
# 5. VC COMPOSITION MATRIX — Blue + Contrast
# ============================================================
def make_vc_matrix():
    comps=np.array([[25,19,23,23,4,6],[18,15,29,24,7,7],[22,15,35,18,5,5],
                     [22,21,32,16,4,5],[24,20,23,23,4,6],[20,16,34,24,4,2],[19,16,28,23,6,8]],dtype=float)
    els=["Fe","Co","Ni","Cr","Al","Ti"]; vcl=["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"]
    # Row sum check
    for i,vc in enumerate(vcl): print(f"  {vc} sum: {comps[i].sum():.0f}")
    cmap_blue=LinearSegmentedColormap.from_list("s3_blue",["#EEF2F5","#1F4E79"],N=256)
    cmap_contrast=LinearSegmentedColormap.from_list("s3_contrast",["#2B6CB0","#F7F7F7","#D65F4A"],N=256)

    for cmap_name,cmap in [("blue",cmap_blue),("contrast",cmap_contrast)]:
        # Embed
        with plt.rc_context({"font.size":4.5,"axes.labelsize":4.5}):
            fig,ax=plt.subplots(figsize=(1.8,1.25))
            im=ax.imshow(comps,cmap=cmap,aspect="auto",vmin=0,vmax=40)
            ax.set_xticks(range(6)); ax.set_xticklabels(els,fontsize=4,fontweight="bold")
            ax.set_yticks(range(7)); ax.set_yticklabels(vcl,fontsize=4.2,fontweight="bold")
            for i in range(7):
                for j in range(6):
                    v=comps[i,j]; clr="white" if v>20 else P["navy"]
                    ax.text(j,i,f"{v:.0f}",ha="center",va="center",fontsize=3.8,fontweight="bold",color=clr)
            for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.2)
            for j in range(7): ax.axvline(j-0.5,color="white",linewidth=0.2)
            cbar=plt.colorbar(im,ax=ax,shrink=0.75,pad=0.03)
            cbar.set_label("at.%",fontsize=3.5); cbar.ax.tick_params(labelsize=3); cbar.outline.set_linewidth(0.2)
        save_embed(fig,f"s2_vc_composition_matrix_{cmap_name}_embed_v3")
        # Standalone
        with plt.rc_context({"font.size":7,"xtick.labelsize":6.5,"ytick.labelsize":6.5}):
            fig,ax=plt.subplots(figsize=(3.0,2.3))
            im=ax.imshow(comps,cmap=cmap,aspect="auto",vmin=0,vmax=40)
            ax.set_xticks(range(6)); ax.set_xticklabels(els,fontsize=6.5,fontweight="bold")
            ax.set_yticks(range(7)); ax.set_yticklabels(vcl,fontsize=6.5,fontweight="bold")
            for i in range(7):
                for j in range(6):
                    v=comps[i,j]; clr="white" if v>20 else P["navy"]
                    ax.text(j,i,f"{v:.0f}",ha="center",va="center",fontsize=6.5,fontweight="bold",color=clr)
            for i in range(8): ax.axhline(i-0.5,color="white",linewidth=0.3)
            for j in range(7): ax.axvline(j-0.5,color="white",linewidth=0.3)
            cbar=plt.colorbar(im,ax=ax,shrink=0.82,pad=0.03)
            cbar.set_label("at.%",fontsize=6); cbar.ax.tick_params(labelsize=5.5); cbar.outline.set_linewidth(0.2)
        save_embed(fig,f"s2_vc_composition_matrix_{cmap_name}_standalone_v3")

# ============================================================
# RUN
# ============================================================
print("=== S2 Real-Data Insets v3 ===\n")
make_data_table()
make_feature_subset()
make_pareto()
make_profile_consensus()
make_vc_matrix()

# Asset manifest
manifest=pd.DataFrame([
    {"asset":"data_release_table","embed":"s2_data_release_counts_table_embed_v3","standalone":"s2_data_release_counts_table_standalone_v3","position":"left column data foundation","real":True,"recommended":True},
    {"asset":"feature_subset","embed":"s2_feature_subset_embed_v3","standalone":"s2_feature_subset_standalone_v3","position":"middle column feature eng.","real":True,"recommended":True},
    {"asset":"pareto_projection","embed":"s2_pareto_projection_embed_v3","standalone":"s2_pareto_projection_standalone_v3","position":"right column screening","real":True,"recommended":True},
    {"asset":"profile_consensus_radar","embed":"s2_profile_consensus_radar_embed_v3","standalone":"s2_profile_consensus_radar_standalone_v3","position":"right column consensus","real":True,"recommended":False,"note":"Alternative: heatmap"},
    {"asset":"profile_consensus_heatmap","embed":"s2_profile_consensus_heatmap_embed_v3","standalone":"s2_profile_consensus_heatmap_standalone_v3","position":"right column consensus","real":True,"recommended":True,"note":"Recommended for clarity"},
    {"asset":"vc_composition_blue","embed":"s2_vc_composition_matrix_blue_embed_v3","standalone":"s2_vc_composition_matrix_blue_standalone_v3","position":"right column composition","real":True,"recommended":False,"note":"Alternative: contrast"},
    {"asset":"vc_composition_contrast","embed":"s2_vc_composition_matrix_contrast_embed_v3","standalone":"s2_vc_composition_matrix_contrast_standalone_v3","position":"right column composition","real":True,"recommended":True,"note":"Recommended for readability"},
])
manifest.to_csv(os.path.join(AUDIT_DIR,"S2_ASSET_MANIFEST_V3.csv"),index=False)
print(f"\nDone. {len(manifest)} asset entries. Output: {FIG_DIR}")
