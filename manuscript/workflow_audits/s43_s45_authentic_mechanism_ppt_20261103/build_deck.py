#!/usr/bin/env python3
# coding: utf-8
"""Source-faithful non-generative PPT: SHAP -> XRD/SEM/EDS -> HV/tensile/fracture.
Run from repository root; never edits scientific sources.
"""
import csv, hashlib, json, math, re
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageOps
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

REPO = Path(__file__).resolve().parents[3]
BASE = Path(__file__).resolve().parent
EXP = REPO / "manuscript/latex/exp"
PR31 = REPO / "manuscript/workflow_audits/s43_s45_unified_mechanism_codex_20261103"
OUT = BASE / "output"
AUX = OUT / "assets"
OUT.mkdir(exist_ok=True, parents=True)
AUX.mkdir(exist_ok=True, parents=True)
PPT = OUT / "HEA_v7_SHAP_XRD_SEM_EDS_Hardness_Tensile_Mechanism.pptx"

ALL = {
 "A":{"color":"2077AD","comp":[22,21,32,16,4,5],"T1":0.541,"T3":0.751,"HV":376.77,"YS":665.19,"UTS":1040.35,"EL":26.61,"peak_strain":24.07},
 "B":{"color":"C75269","comp":[25,19,23,23,4,6],"T1":0.844,"T3":0.349,"HV":472.60,"YS":646.16,"UTS":740.93,"EL":0.60,"peak_strain":0.59},
 "C":{"color":"298A66","comp":[24,20,23,23,4,6],"T1":0.712,"T3":0.396,"HV":399.92,"YS":578.10,"UTS":896.69,"EL":8.69,"peak_strain":8.62},
 "D":{"color":"8869B0","comp":[20,16,34,24,4,2],"T1":0.434,"T3":0.971,"HV":288.44,"YS":384.23,"UTS":717.86,"EL":42.83,"peak_strain":35.43}
}
HVPTS={"A":[372.8,388.6,376.6,380.5,378.5,369.0,359.8,382.5,370.9,388.5],
       "B":[476.5,473.0,475.7,473.9,467.6,477.3,470.5,470.5,470.5,470.5]}
EDS = {"B":[27.77,18.88,22.76,19.98,2.66,7.95],
       "C":[28.14,22.68,20.61,22.64,1.49,4.44],
       "D":[22.65,15.84,34.84,23.00,1.89,1.78]}
SEM_PATHS={
 "A":"20260715-DUAN(1)/20260715-DUAN/A1-09中间层.tif",
 "B":"20260715-DUAN(1)/20260715-DUAN/B1-10中间层.tif",
 "C":"20261014-DUAN/20261014-DUAN/C2-0.tif",
 "D":"20261014-DUAN/20261014-DUAN/D2-0.tif"
}
FRACTURE_PATHS={
 "A":"20260911-DUAN(1)/20260911-DUAN/A2-1.tif",
 "B":"20260911-DUAN(1)/20260911-DUAN/B2-1.tif",
 "C":"20261014-DUAN/20261014-DUAN/CT-1.tif",
 "D":"20261014-DUAN/20261014-DUAN/DT-1.tif"
}
XRD_PATHS={
 "A":"XRD(1)/XRD/A.uxd","B":"XRD(1)/XRD/B.uxd",
 "C":"XRD CD/20260923-DUAN/C.uxd","D":"XRD CD/20260923-DUAN/D.uxd"
}
EDS_LINES={
 "A":"20260722-DUAN1/EDS/线数据 1.csv",
 "B":"20260722-DUAN1/EDS/线数据 4.csv"
}
TENSILE_PATHS={a:f"拉伸测试（江西）/拉伸/{a}.is_metal_Exports/{a}_1.csv" for a in ALL}
REFS=[
 ("R1","Yin & Curtin (2019), FCC solid-solution misfit theory","10.1038/s41524-019-0151-x","L4","Supports mismatch-to-slip-resistance theory, not A–D strengthening magnitude."),
 ("R2","Lee et al. (2022), phase-specific model explanations","10.1038/s41524-022-00704-y","L3","Global importance cannot establish an individual B2/other phase."),
 ("R3","Ren et al. (2023), rapid-solidification solute trapping","10.1038/s41467-023-43563-x","L3","Links melt-pool evolution and solute redistribution; no cladding dilution measured here."),
 ("R4","Guo et al. (2025), cell/dislocation co-evolution","10.1038/s41467-025-56710-3","L4","LPBF Ni-Co-Cr-Ti-Al analog; no A–D TEM dislocation-density measurement."),
 ("R5","Feng et al. (2021), deformable B2 conditions","10.1038/s41467-021-23689-6","L4","B2 not always brittle; A–D B2 presence unconfirmed."),
 ("R6","Gao et al. (2025), heterogeneous strain accommodation","10.1038/s41467-025-64871-4","L4","Direct HDI quantification in different alloy; A–D lack loading–unloading data."),
 ("R7","Wang et al. (2018), hierarchical AM cell architecture","10.1038/nmat5021","L4","LPBF stainless steel analog; not a direct laser-cladding HEA mechanism.")
]

SOURCE=[]
def file_record(path, panel, use):
    path=Path(path); assert path.is_file(),f"Missing real source: {path}"
    h=hashlib.sha256(path.read_bytes()).hexdigest()
    SOURCE.append([panel,str(path.relative_to(REPO)),h,path.stat().st_size,use])
    return path
def hexrgb(h):return RGBColor.from_string(h)
NAVY="14243B"; TEXT="1C2D43"; MUTE="536476"; BORDER="DCE5EF"; BG="F7F9FC"; WHITE="FFFFFF"
COLORS={a:ALL[a]["color"] for a in ALL}
plt.rcParams.update({"font.family":"DejaVu Sans","axes.spines.top":False,
 "axes.spines.right":False,"axes.labelcolor":"#354459","xtick.color":"#526376",
 "ytick.color":"#526376","font.size":9,"figure.facecolor":"white","axes.facecolor":"white"})
def newplot():
    return (AUX/f"plot_{len(list(AUX.glob('plot_*.png')))+1:02d}.png")
def saveplot(fig,path):
    fig.savefig(path,dpi=200,bbox_inches="tight",facecolor="white")
    plt.close(fig)
    return path

def shap_data():
    p=file_record(PR31/"FIG7_TASKWISE_RANK_DIRECTION.csv","S03","Existing frozen global SHAP 60 displayed ranks, not recomputed")
    out={}
    with p.open(encoding="utf-8-sig",newline="") as f:
        for r in csv.DictReader(f):
            t=r["task"]; n=int(r["rank"])
            if n<=5:
                out.setdefault(t,[]).append((n,r["feature"],float(r["mean_abs_shap"])))
    return out
def make_shap():
    d=shap_data()
    order=["HV regression","HV-high","YS-high","UTS-high","EL-good","phase-risk"]
    names={"FCC_stabilizer_sum":"FCC stabilizer",
    "BCC_B2_stabilizer_sum":"BCC/B2 stabilizer",
    "atomic_radius_weighted_std":"radius std.",
    "atomic_radius_weighted_mean":"radius mean",
    "metallic_radius_weighted_mean":"metallic radius mean",
    "metallic_radius_weighted_std":"metallic radius std.",
    "shear_modulus_GPa_weighted_std":"shear modulus std.",
    "shear_modulus_GPa_weighted_mean":"shear modulus mean",
    "melting_point_K_weighted_std":"melting-point std.",
    "melting_point_K_range":"melting-point range",
    "valence_electrons_weighted_mean":"valence electron mean",
    "electronegativity_pauling_weighted_mean":"electronegativity",
    "FeCoNi_sum":"Fe+Co+Ni","FeCoNiCr_sum":"Fe+Co+Ni+Cr",
    "Al_plus_Ti":"Al+Ti","VEC":"VEC","melting_point_weighted_mean":"melting-point mean",
    "bulk_modulus_GPa_weighted_std":"bulk modulus std."}
    fig,axes=plt.subplots(2,3,figsize=(15,7.8),gridspec_kw={"hspace":0.70,"wspace":0.62})
    for ax,t in zip(axes.flat,order):
        pairs=sorted(d[t])
        labels=[names.get(z[1],z[1].replace("_weighted_"," ").replace("_"," ")) for z in pairs]
        values=[z[2] for z in pairs]
        col="#2A77A9" if t=="HV regression" else "#677C96"
        if t=="HV-high":col="#4A93C1"
        if t=="YS-high":col="#9168B6"
        if t=="UTS-high":col="#C86B91"
        if t=="EL-good":col="#278A67"
        if t=="phase-risk":col="#CF8441"
        yy=np.arange(len(pairs))[::-1]
        ax.barh(yy,values,color=col,height=.63,alpha=.94)
        ax.set_yticks(yy,labels)
        ax.tick_params(axis="y",labelsize=8)
        ax.set_xlim(0,max(values)*1.25)
        ax.set_title(t,loc="left",fontweight="bold",fontsize=12,color="#14243B")
        ax.grid(axis="x",alpha=.13)
        ax.set_axisbelow(True)
        for y,v in zip(yy,values):ax.text(v+max(values)*.028,y,f"{v:.3f}" if t!="HV regression" else f"{v:.1f}",va="center",fontsize=8)
        ax.set_xlabel("mean |SHAP|, task-specific model-output scale",fontsize=7.4)
    return saveplot(fig,newplot())

def read_uxd(path):
    vals=[]
    for line in path.read_text(encoding="latin-1",errors="ignore").splitlines():
        line=line.strip()
        m=re.match(r"^(\d{1,2}\.\d+)\s+([0-9]+(?:\.\d+)?)",line)
        if m:
            x=float(m.group(1)); y=float(m.group(2))
            if 10<=x<=90: vals.append((x,y))
    if len(vals)<1000:raise ValueError(f"XRD parsed too few points: {path} {len(vals)}")
    return np.asarray(vals,float)
def make_xrd():
    fig,ax=plt.subplots(figsize=(13.6,4.6))
    sums=[]
    for i,a in enumerate(ALL):
        path=file_record(EXP/XRD_PATHS[a],"S05","Bruker native .uxd; displayed traces normalized independently")
        xy=read_uxd(path)
        m=(xy[:,0]>=38)&(xy[:,0]<=80)
        xs=xy[m,0];ys=xy[m,1]
        y0=np.percentile(ys,10); y1=np.percentile(ys,99.5)
        z=np.clip((ys-y0)/max(y1-y0,1),0,1.35)
        ax.plot(xs,z+i*1.45,c="#"+COLORS[a],lw=1.0)
        ax.text(38.2,i*1.45+.70,a,fontsize=12,weight="bold",color="#"+COLORS[a])
        sums.append((a,xy.shape[0],float(xs[np.argmax(ys)])))
    for x,h in [(43.75,"(111)"),(50.82,"(200)"),(74.7,"(220)")]:
        ax.axvline(x,ls="--",lw=.7,color="#8592A4",alpha=.7)
        ax.text(x+0.18,5.53,h,fontsize=8,color="#374A62")
    ax.set_xlim(38,80);ax.set_ylim(-.25,6.05);ax.set_xlabel(r"$2\theta$ (degrees, Cu K$\alpha$)")
    ax.set_ylabel("Normalized measured intensity + display offset")
    ax.set_yticks([]);ax.grid(alpha=.11,axis="x")
    return saveplot(fig,newplot())

def eds_line_csv(path):
    with path.open(encoding="utf-8-sig",newline="") as f:
        r=csv.reader(f)
        head=next(r)
        rows=[]
        for row in r:
            if len(row)>=7:
                try:rows.append([float(z) for z in row[:7]])
                except:pass
    if len(rows)<80:raise ValueError("Too few EDS numeric rows")
    return np.asarray(rows,float)
def make_eds_lines():
    fig,axes=plt.subplots(2,1,figsize=(13.0,4.5),sharex=False,gridspec_kw={"hspace":.5})
    for ax,a in zip(axes,["A","B"]):
        p=file_record(EXP/EDS_LINES[a],"S07","Original EDS native line-scan raw X-ray counts, not at.%")
        arr=eds_line_csv(p)
        for idx,name,color in [(1,"Al","#D49951"),(2,"Ti","#7D6AB0"),(4,"Fe","#336EAA"),(6,"Ni","#369D87")]:
            ax.plot(arr[::3,0],arr[::3,idx],lw=.9,label=name,color=color,alpha=.86)
        ax.set_title(f"{a}: raw local scan counts",loc="left",fontsize=10,fontweight="bold")
        ax.set_ylabel("X-ray counts");ax.set_xlabel("Scan distance (µm)")
        ax.grid(alpha=.14)
        ax.legend(ncol=4,fontsize=7,loc="upper right",frameon=False)
    return saveplot(fig,newplot())
def make_eds_comp():
    fig,ax=plt.subplots(figsize=(10.5,4.0))
    el=["Fe","Co","Ni","Cr","Al","Ti"]
    x=np.arange(6);w=.25
    for idx,a in enumerate(["B","C","D"]):
        ax.bar(x+(idx-1)*w,EDS[a],w,label=a,color="#"+COLORS[a],alpha=.90)
    ax.set_xticks(x,el);ax.set_ylabel("M1 EDS composition (wt.%, normalized six elements)")
    ax.legend(title="Specimen-label group",frameon=False)
    ax.grid(axis="y",alpha=.15);ax.set_axisbelow(True)
    return saveplot(fig,newplot())
def make_hardness():
    fig,ax=plt.subplots(figsize=(12.5,4.5))
    for i,a in enumerate(ALL):
        if a in HVPTS:
            vals=HVPTS[a];xx=np.linspace(i-.13,i+.13,len(vals))
            ax.scatter(xx,vals,s=18,color="#"+COLORS[a],alpha=.63,zorder=3)
            ax.errorbar([i],[np.mean(vals)],yerr=[np.std(vals,ddof=1)],fmt="o",ms=9,
                        color="#"+COLORS[a],capsize=6,linewidth=1.8,zorder=5)
        else:ax.scatter([i],[ALL[a]["HV"]],s=110,marker="D",color="#"+COLORS[a],zorder=5)
        ax.text(i,ALL[a]["HV"]+15,f'{ALL[a]["HV"]:.2f}',ha="center",fontsize=10,weight="bold")
    ax.set_xlim(-.6,3.6);ax.set_ylim(240,515)
    ax.set_xticks(np.arange(4),list(ALL.keys()));ax.set_ylabel("HV0.2")
    ax.grid(axis="y",alpha=.15)
    return saveplot(fig,newplot())
def tensile_csv(path):
    # The native CSV export contains intermittent non-UTF8 bytes outside usable numeric rows.
    # Preserve its numeric records; replace undecodable characters without changing raw source.
    with path.open(encoding="utf-8-sig",errors="replace",newline="") as f:
        rows=list(csv.reader(f))
    arr=[]
    for row in rows[2:]:
        try:
            x=float(row[3].strip().replace('"',""));y=float(row[4].strip().replace('"',""))
            if np.isfinite(x) and np.isfinite(y):arr.append([x,y])
        except (ValueError,IndexError):pass
    if len(arr)<80:raise ValueError("too few tensile points "+str(path))
    return np.asarray(arr,float)
def make_tensile():
    fig,ax=plt.subplots(figsize=(13,5))
    data=[]
    for a in ALL:
        f=file_record(EXP/TENSILE_PATHS[a],"S09","Original Jiangxi instrument export: digital strain (%) vs engineering stress (MPa)")
        ar=tensile_csv(f)
        ar=ar[(ar[:,0]>=-.10)&(ar[:,0]<50)&(ar[:,1]>=0)&(ar[:,1]<1600)]
        stop=ALL[a]["EL"]+2.0
        ar=ar[ar[:,0]<=stop]
        st=max(1,int(math.ceil(len(ar)/1600)))
        xx,yy=ar[::st,0],ar[::st,1]
        ax.plot(xx,yy,lw=1.7,color="#"+COLORS[a],label=f"{a}: UTS {ALL[a]['UTS']:.0f} MPa / Aₜ {ALL[a]['EL']:.2f}%")
        data.append([a,len(ar),round(float(max(ar[:,1])),2),round(float(max(ar[:,0])),2)])
    ax.set_xlim(-.25,46);ax.set_ylim(0,1180)
    ax.set_xlabel("Digital engineering strain (%) — native instrument export")
    ax.set_ylabel("Engineering stress (MPa)")
    ax.grid(alpha=.14);ax.legend(loc="upper right",fontsize=9,frameon=False)
    (OUT/"tensile_trace_checks.json").write_text(json.dumps(data,indent=2),encoding="utf-8")
    return saveplot(fig,newplot())
def make_tradeoff():
    fig,ax=plt.subplots(figsize=(9.5,4.7))
    for a,v in ALL.items():
        ax.scatter(v["EL"],v["UTS"],s=210,color="#"+v["color"],edgecolor="white",linewidth=1.1,zorder=4)
        ax.annotate(a,(v["EL"],v["UTS"]),xytext=(7,7),textcoords="offset points",fontweight="bold")
    ax.set_xlim(-3,49);ax.set_ylim(630,1090);ax.grid(alpha=.15)
    ax.set_xlabel("Measured total elongation (%)");ax.set_ylabel("Measured UTS (MPa)")
    return saveplot(fig,newplot())
def prepped_micro(source,alias,kind):
    src=file_record(EXP/source,kind,"Native experimental TIFF; 1% linear autocontrast for display; no image synthesis")
    im=Image.open(src).convert("L")
    # Do not crop scientific content / original scale bar; only ordinary display contrast normalization.
    im=ImageOps.autocontrast(im,cutoff=1)
    target=AUX/(kind+"_"+alias+"_native_display.png")
    im.save(target)
    return target

prs=Presentation()
prs.slide_width=Inches(13.333)
prs.slide_height=Inches(7.5)
def rect(sl,x,y,w,h,fill=WHITE,line=BORDER,round=False):
    s=sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if round else MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h))
    s.fill.solid();s.fill.fore_color.rgb=hexrgb(fill)
    s.line.color.rgb=hexrgb(line);s.line.width=Pt(.7)
    return s
def text(sl,x,y,w,h,value,size=16,color=TEXT,bold=False,align=None,va=MSO_ANCHOR.MIDDLE,margin=.04,link=None):
    shp=sl.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
    tf=shp.text_frame;tf.clear();tf.word_wrap=True
    tf.margin_left=Inches(margin);tf.margin_right=Inches(margin)
    tf.margin_top=Inches(.01);tf.margin_bottom=Inches(.01);tf.vertical_anchor=va
    p=tf.paragraphs[0];p.space_before=Pt(0);p.space_after=Pt(0)
    if align is not None:p.alignment=align
    run=p.add_run();run.text=str(value);run.font.name="Microsoft YaHei";run.font.size=Pt(size);run.font.bold=bold;run.font.color.rgb=hexrgb(color)
    if link:run.hyperlink.address=link
    return shp
def slide(title,kicker,number,sub=None):
    sl=prs.slides.add_slide(prs.slide_layouts[6])
    sl.background.fill.solid();sl.background.fill.fore_color.rgb=hexrgb(BG)
    rect(sl,0,0,13.333,.12,fill=NAVY,line=NAVY)
    text(sl,.55,.28,11.7,.25,kicker,10,color="57738A",bold=True)
    text(sl,.55,.61,12.2,.52,title,24,color=NAVY,bold=True)
    if sub:text(sl,.56,1.12,12.0,.33,sub,10.5,color=MUTE)
    rect(sl,.52,7.18,12.28,.012,fill="DAE3ED",line="DAE3ED")
    text(sl,.56,7.21,10,.16,"HEA_v7  |  source-verified research presentation  |  no AI-generated experimental imagery",7,color=MUTE)
    text(sl,12.2,7.18,.46,.20,str(number).zfill(2),8,color=MUTE,align=PP_ALIGN.RIGHT)
    return sl
def panel(sl,x,y,w,h,heading=None):
    rect(sl,x,y,w,h,fill=WHITE,line=BORDER,round=True)
    if heading:text(sl,x+.15,y+.10,w-.3,.32,heading,13.5,color=NAVY,bold=True)
def picture(sl,path,x,y,w,h,hyperlink=None):
    im=Image.open(path);iw,ih=im.size
    scale=min(w/iw,h/ih);tw=iw*scale;th=ih*scale
    ps=sl.shapes.add_picture(str(path),Inches(x+(w-tw)/2),Inches(y+(h-th)/2),width=Inches(tw),height=Inches(th))
    if hyperlink:
        try:ps.click_action.hyperlink.address=hyperlink
        except:pass
    return ps
def short(sl,x,y,w,s,source=None):
    text(sl,x,y,w,.40,s,9,color=MUTE,va=MSO_ANCHOR.TOP)
    if source:
        url="https://github.com/chenyifan030206-png/hea_v7/blob/3051ca2b90e9b0af4f4b2577fd0b5de53419c66d/"+source
        text(sl,x,y+.27,w,.20,"原始文件（单击打开）",8,color="2377AB",link=url)
def brand(sl,x,y,a):
    rect(sl,x,y,.40,.39,fill=COLORS[a],line=COLORS[a],round=True)
    text(sl,x+.03,y+.01,.32,.32,a,15,color=WHITE,bold=True,align=PP_ALIGN.CENTER)

# S01
s=slide("SHAP → 实际凝固组织 → 力学响应：A–D 的统一机制链","EVIDENCE-DRIVEN MECHANISM  /  REVIEW DECK",1,
       "所有曲线由冻结实验数据或审计指标绘制；显微图直接嵌入 exp 原始 TIFF 的非生成式显示版")
panel(s,.72,1.72,11.93,1.15)
text(s,1.0,1.89,11.35,.7,"一个共同问题：局部变形阻力能否转化为持续承载，还是被早期损伤所限制？",23,color=NAVY,bold=True,align=PP_ALIGN.CENTER)
steps=[("01","模型归因","Global SHAP"),("02","实际化学","EDS / transfer"),("03","组织状态","XRD + SEM"),("04","力学端点","HV + tension"),("05","损伤反馈","Fractography")]
for i,(n,a,b) in enumerate(steps):
    x=.69+2.55*i;panel(s,x,3.18,2.32,1.52)
    text(s,x+.14,3.32,.55,.36,n,18,color=COLORS[list(ALL)[i%4]],bold=True)
    text(s,x+.14,3.77,2.06,.35,a,15,bold=True)
    text(s,x+.14,4.18,2.06,.21,b,9,color=MUTE)
text(s,1.1,5.34,11.1,.74,"A：较高强度并保留塑性  ｜  B：最高局部硬度但早断  ｜  C：B→C局部扰动  ｜  D：延性主导",16,bold=True,align=PP_ALIGN.CENTER)
text(s,1.3,6.25,10.9,.35,"统一模型 = 局部强化 / 塑性协调 / 损伤局域化三者之间的竞争；不把 SHAP 解释为直接因果测量。",11,color=MUTE,align=PP_ALIGN.CENTER)

# S02
s=slide("完整逻辑链：两类证据沿同一机制问题汇合","LOGIC CHAIN / WHAT IS OBSERVED VS INFERRED",2)
labels=[
 ("模型描述符","Fig.7 / SHAP","预测敏感性"),
 ("实际化学状态","EDS","可见元素分布"),
 ("凝固相及亚结构","XRD + SEM","相背景与胞柱形态"),
 ("力学过程","HV + tensile","局部阻力 / 持续承载"),
 ("破坏行为","SEM fracture","局部塑性 / 早期失效")]
for i,(a,b,c) in enumerate(labels):
    x=.55+i*2.57
    rect(s,x,2.04,2.30,1.37,fill=["E8F2FC","E9F6F3","F5F1EB","F2ECF8","FFF1F2"][i],line=BORDER,round=True)
    text(s,x+.1,2.2,2.08,.4,a,15,bold=True,align=PP_ALIGN.CENTER)
    text(s,x+.1,2.65,2.08,.25,b,10,color=MUTE,align=PP_ALIGN.CENTER)
    text(s,x+.1,3.04,2.08,.19,c,8.5,color=MUTE,align=PP_ALIGN.CENTER)
    if i<4:text(s,x+2.34,2.55,.23,.3,"→",18,color="59718F",bold=True,align=PP_ALIGN.CENTER)
rect(s,.62,4.00,12.05,1.23,fill=WHITE,line=BORDER,round=True)
text(s,.9,4.16,11.5,.3,"解释层：固溶/胞状界面可能提高阻力；组织协调影响屈服后承载；局部损伤可能截断塑性过程。",15,color=NAVY,bold=True)
text(s,.9,4.60,11.2,.25,"支持性文献：[R1] 原子失配理论  [R3] 快凝溶质分配  [R4,R7] 胞状层级  [R5,R6] 变形与损伤条件",10,color=MUTE)
text(s,.79,5.66,11.8,.58,"证据界限：当前没有 A–D 直接测得的位错密度、HDI 应力或 B2 相体积分数；不能将胞间反差命名为脆性相。",12,color="B34953",bold=True)

# S03
s=slide("六个任务的真实 SHAP 贡献：重要描述符不完全相同","FIGURE 7 / FROZEN GLOBAL FEATURE ATTRIBUTION",3,"六项分别使用自己的模型输出尺度，mean|SHAP| 不跨任务比较；图面 (c)=UTS、(d)=YS。")
panel(s,.55,1.61,12.23,5.04)
picture(s,make_shap(),.73,1.76,11.87,4.61)
short(s,.65,6.67,11.9,"核验范围：60条显示排名；预测归因 ≠ A–D 的样件级局部 SHAP。理论桥：[R1]、相标签解释边界：[R2]。")

# S04
s=slide("四种名义成分与局部扰动：先确认输入角色","NOMINAL CHEMISTRY / CANDIDATE ROLE",4)
panel(s,.65,1.65,7.15,4.96,"名义成分（at.%）")
cols=["Fe","Co","Ni","Cr","Al","Ti"]
for j,v in enumerate(["合金"]+cols):text(s,.9+j*.94,2.27,.80,.32,v,13,color=MUTE,bold=True,align=PP_ALIGN.CENTER)
for i,a in enumerate(ALL):
    y=2.77+i*.75;brand(s,.90,y,a)
    for j,cv in enumerate(ALL[a]["comp"]):text(s,1.84+j*.94,y,.80,.34,str(cv),17,color=NAVY,bold=True,align=PP_ALIGN.CENTER)
    rect(s,.84,y+.48,6.5,.012,fill=BORDER,line=BORDER)
panel(s,8.03,1.65,4.66,4.96,"冻结候选角色")
for i,a in enumerate(ALL):
    y=2.25+i*.73
    brand(s,8.26,y,a)
    text(s,8.84,y,3.5,.34,f"T1 {ALL[a]['T1']:.3f}     T3 {ALL[a]['T3']:.3f}",14,bold=True)
text(s,8.34,5.48,4.1,.62,"B→C：仅名义 Fe25Co19 → Fe24Co20；Ti=6 at.% 均相同。实际局部 EDS 仍需配准。",11,color=MUTE)
text(s,.85,6.76,11.8,.2,"T1/T3为模型筛选分数，而非预测的 HV 或延伸率数值。",9,color=MUTE)

# S05
s=slide("XRD：四条原始曲线的 FCC 型主峰窗口","EXPERIMENTAL DIFFRACTION / ORIGINAL UXD",5,"每条曲线只做独立强度归一化及竖向显示偏移，2θ位置来自原始 .uxd，无相峰拟合替换。")
panel(s,.6,1.67,12.14,4.40)
picture(s,make_xrd(),.75,1.81,11.85,4.08)
text(s,.92,6.24,11.4,.45,"A/B：已有 FCC 型三峰拟合；FWHM均值 A 0.1279°、B 0.2516°（未经仪器展宽校正）。C/D：原始UXD已同步，但样件配准及全峰精修尚待核实。",10.2,color=MUTE)
text(s,.9,6.73,11.6,.18,"注：FCC 型主峰不证明不存在低含量 B2/Laves，也不能直接换算位错密度。[R3]",8.5,color="B34953")

# S06
s=slide("原始中间层 SEM：四组凝固组织的横向证据","MICROSTRUCTURE / NATIVE TIFFs FROM exp",6,
       "下方四图均由真实 exp TIFF 直接进行 1% 线性对比度显示调整，未使用生成式图像。")
for i,a in enumerate(ALL):
    x=.56+i*3.20;panel(s,x,1.75,3.03,4.75)
    brand(s,x+.13,1.90,a)
    # Native full-field field-of-view, including embedded instrument annotation
    img=prepped_micro(SEM_PATHS[a],a,"SEM")
    picture(s,img,x+.15,2.39,2.73,2.05,
        hyperlink="https://github.com/chenyifan030206-png/hea_v7/blob/3051ca2b90e9b0af4f4b2577fd0b5de53419c66d/manuscript/latex/exp/"+SEM_PATHS[a])
    text(s,x+.15,4.63,2.7,.27,"200× · original SEM field",9.5,color=MUTE,align=PP_ALIGN.CENTER)
    msg={"A":"A1：中间层位置已有审计；胞状—柱状并存。","B":"B1：中间层位置已有审计；胞间对比更显著。","C":"C2：后期SEM视场；层位/物理试样链待配准。","D":"D2：后期SEM视场；层位/物理试样链待配准。"}[a]
    text(s,x+.13,5.04,2.76,.70,msg,10,color=TEXT,va=MSO_ANCHOR.TOP)
text(s,.75,6.64,11.7,.36,"这些原图显示凝固组织形态；看不到的位错密度、相名称及应变场不能由黑白反差直接确定。[R3,R4,R7]",10,color=MUTE)

# S07
s=slide("EDS：先比较局部元素信号，再讨论成分转移","MEASURED EDS / INSTRUMENT COUNTS vs Wt.%",7,
       "10月 B/C/D 的 M1 为各局部视场六元素归一 Wt.%；7月 A/B 线扫为 X-ray counts。两个层级不可混为 at.%。")
panel(s,.56,1.65,6.12,4.61,"B/C/D M1 原生 EDS 质量百分数")
picture(s,make_eds_comp(),.75,2.06,5.76,3.72)
panel(s,6.85,1.65,5.86,4.61,"A/B 原始 EDS 线扫（计数，不代表浓度）")
picture(s,make_eds_lines(),7.08,2.06,5.4,3.72)
rect(s,.67,6.40,12.03,.43,fill="FFF3EA",line="F6DDC3",round=True)
text(s,.87,6.46,11.5,.29,"B 与 C 名义 Ti 均 6 at.%，局部 M1 区域 Ti 分别 7.95 和 4.44 Wt%；不能直接称作整体偏析系数或 Fe→Co 的唯一因果后果。[R3]",9.5,color="9C572A")

# S08
s=slide("显微硬度：局部变形阻力与宏观拉伸并非同一指标","HARDNESS / TEN-POINT AUDIT AND MEAN-ONLY GATES",8,
       "A/B 以登记的10点重绘；C/D 原始10点与 SD 尚未闭合，严格只显示已确认的汇总均值。")
panel(s,.65,1.72,12.0,4.74,"HV0.2：实测点和报告汇总")
picture(s,make_hardness(),.89,2.18,11.40,3.97)
text(s,.80,6.59,11.8,.36,"A: 376.77 ± 8.98 (10点，空间对应待闭合)  B: 472.60 ± 3.19 (10点)  C: 399.92 (均值)  D: 288.44 (均值)",10.6,color=MUTE)
text(s,.8,6.96,11.9,.17,"压痕点是样件内局部测量，不是额外合金样本；硬度不直接决定最终 UTS/断裂延伸率。",8.1,color=MUTE)

# S09
s=slide("拉伸：四条真实仪器导出曲线与同版终值","MEASURED TENSILE RESPONSE / JIANGXI EXPORT",9,
       "工程应力—仪器数字应变曲线逐点绘制，不做拟合或虚构曲线；终值由同批仪器报告提供。")
panel(s,.55,1.67,8.18,4.97)
picture(s,make_tensile(),.70,1.90,7.86,4.45)
panel(s,8.92,1.67,3.85,4.97,"正式单次拉伸报告")
for i,a in enumerate(ALL):
    y=2.30+i*.82;brand(s,9.18,y,a)
    v=ALL[a]
    text(s,9.70,y-.02,2.75,.33,f"YS {v['YS']:.0f} / UTS {v['UTS']:.0f} MPa",11,bold=True)
    text(s,9.70,y+.30,2.75,.28,f"At {v['EL']:.2f}%  ·  εUTS {v['peak_strain']:.2f}%",9.5,color=MUTE)
text(s,.76,6.67,11.85,.28,"一组一件，n=4 个候选级实验点。UTS−Rp0.2 为承载增量，不等同于真实瞬时加工硬化率。",9.5,color=MUTE)

# S10
s=slide("断口原图：局部韧窝与宏观提前失效可以并存","FRACTOGRAPHY / ORIGINAL TIFFs FROM exp",10,
       "A/B 为9月11日断口高倍视场；C/D 为10月14日 CT/DT 候选断口，物理试样至拉伸件配准未闭合。")
for i,a in enumerate(ALL):
    x=.56+3.20*i;panel(s,x,1.81,3.02,4.65)
    brand(s,x+.14,1.96,a)
    img=prepped_micro(FRACTURE_PATHS[a],a,"FRACTURE")
    picture(s,img,x+.14,2.43,2.74,2.11,hyperlink="https://github.com/chenyifan030206-png/hea_v7/blob/3051ca2b90e9b0af4f4b2577fd0b5de53419c66d/manuscript/latex/exp/"+FRACTURE_PATHS[a])
    text(s,x+.15,4.68,2.72,.27,"original image · instrument annotation",8.4,color=MUTE,align=PP_ALIGN.CENTER)
    msg={"A":"局部韧窝/撕裂脊；不据此测算整体韧窝率。","B":"同样有局部韧窝；0.60%并不代表纯解理。","C":"CT候选断口；样件与物理断口关系待核。","D":"DT候选断口；需核物理试样与拍摄位置。"}[a]
    text(s,x+.13,5.05,2.76,.75,msg,9.8,va=MSO_ANCHOR.TOP)
text(s,.77,6.71,11.75,.26,"断口说明局部形貌，不直接给出裂纹萌生时刻、原始孔隙率或脆性相身份。[R5]",9.5,color=MUTE)

# S11
s=slide("同一机制下的四种状态：阻力、持续承载与损伤","FOUR VALIDATION ROLES / MEASURED CONTRASTS",11)
panel(s,.58,1.70,6.30,4.72,"强度—延性实测散点")
picture(s,make_tradeoff(),.78,2.22,5.94,4.02)
panel(s,7.05,1.70,5.70,4.72,"四组具体解释")
for i,(a,msg) in enumerate([
 ("B","硬度最高，但宏观塑性发展极短；检查损伤局域化和组织不连续。"),
 ("C","名义 Fe→Co 1 at.% 扰动；HV/YS 降、UTS/At 升，响应不同步。"),
 ("D","低局部阻力和低屈服与最高延伸率并存，塑性对照。"),
 ("A","UTS 最高且有明显塑性，综合比较对象。")]):
    y=2.22+i*.87;brand(s,7.29,y,a);text(s,7.86,y-.03,4.55,.69,msg,10.7,va=MSO_ANCHOR.TOP)
text(s,.87,6.67,11.67,.35,"T1 的排序 B>C>A>D 与 HV 一致；T3 的排序 D>A>C>B 与 At 一致。T2 及绝对强度并非完全一致。",10.5,color=MUTE)

# S12
s=slide("机制闭环：局部强化与塑性协调／损伤局域化的竞争","INTERPRETATION / EVIDENCE-BACKED, NOT UNIQUE CAUSAL PROOF",12)
blocks=[
 ("SHAP 描述符","模型层","相/尺寸/弹性敏感性","R1,R2"),
 ("实际成分","实验层","EDS局部元素信息","R3"),
 ("凝固层级","实验层","XRD/SEM胞柱结构","R3,R4,R7"),
 ("变形阻力","解释层","HV / Rp0.2 与障碍作用","R1,R4"),
 ("协调/损伤","解释层","持续承载 vs 早期失效","R5,R6"),
 ("断裂响应","实验层","UTS/At/断口","R4,R5")]
for i,(name,role,meaning,refs) in enumerate(blocks):
    x=.53+i*2.13
    rect(s,x,2.13,1.93,1.67,fill="E7F1FB" if role=="模型层" else ("EBF5F2" if role=="实验层" else "FFF1E9"),line=BORDER,round=True)
    text(s,x+.1,2.29,1.70,.35,name,15,bold=True,align=PP_ALIGN.CENTER)
    text(s,x+.10,2.81,1.69,.37,meaning,9.3,color=MUTE,align=PP_ALIGN.CENTER)
    text(s,x+.1,3.35,1.68,.23,role+" ["+refs+"]",8.6,color="63748C",align=PP_ALIGN.CENTER)
    if i<5:text(s,x+1.96,2.76,.18,.27,"→",16,bold=True,color="708197")
rect(s,.65,4.26,12.03,1.18,fill=WHITE,line=BORDER,round=True)
text(s,.92,4.42,11.5,.35,"统一的可检验解释：强化阻力提高，并不保证持续塑性承载；界面协调与损伤发展决定最终强塑性表现。",15,color=NAVY,bold=True)
text(s,.92,4.93,11.48,.27,"对应真实端点：B高HV早断；C在局部扰动后逐渐恢复持续承载；D最高延性；A获得最高UTS及明显延性。",10.4,color=MUTE)
text(s,.91,5.78,11.5,.52,"未闭合：A的10点压痕空间配准、C/D硬度逐点SD、部分样件/断口关系、C/D峰精修、A–D位错密度/局部应变场。",11,color="A64D4D",bold=True)

# S13
s=slide("独立文献证据：每一条外部论文只支持它真正测量的论点","HIGH-QUALITY ORIGINAL STUDIES / NON-DUPLICATE WITH PRE-4.3 REFERENCES",13,
       "依据 Codex CHAPTER_DOI_DEDUP.csv：下列 DOI 均未在 4.3 之前的正式章节被引用；仅精选高关联 L3/L4 证据。")
for i,(key,title,doi,grade,boundary) in enumerate(REFS):
    col=i%2;row=i//2;x=.65+6.25*col;y=1.73+1.22*row
    rect(s,x,y,5.94,1.09,fill=WHITE,line=BORDER,round=True)
    text(s,x+.12,y+.07,.65,.29,"["+key+"]",11,color="1B6D9D",bold=True)
    text(s,x+.83,y+.06,4.93,.34,title,10.4,bold=True,color=NAVY)
    text(s,x+.82,y+.45,4.93,.20,doi+"  |  "+grade,8.7,color="2774A7",link="https://doi.org/"+doi)
    text(s,x+.82,y+.69,4.93,.27,boundary,8.0,color=MUTE)
text(s,.72,6.80,11.85,.18,"外部实验中的位错密度 / HDI 应力 / B2 变形能力不能作为 A–D 的直接定量观察值。",8.4,color=MUTE)

# S14
s=slide("结论与剩余配准：完成机制讨论而不越过实验边界","CLOSURE / DATA AND WRITING GATES",14)
panel(s,.62,1.70,7.08,4.86,"可以进入论文 Results & Discussion 的结论")
for i,msg in enumerate([
 "① 六个ML任务关注不同物理特征家族，适合提出材料敏感性线索。",
 "② A–D成分与SEM/EDS/XRD显示不同实际材料状态，但相鉴定范围有差异。",
 "③ 局部硬度排序与最终UTS排序不同，必须区分初始阻力和持续承载。",
 "④ B/C名义1 at.% Fe→Co对照呈现HV/YS和UTS/At的反向响应。",
 "⑤ 所有样件共同接受“强化—协调—损伤局域化竞争”的机制检验。"
]):
    text(s,.86,2.24+i*.79,6.53,.56,msg,12.0,bold=i==4,va=MSO_ANCHOR.TOP)
panel(s,7.88,1.70,4.79,4.86,"证据需要保留的限度")
for i,msg in enumerate([
 "• 旧 Figure 7 的 UTS/YS (c,d) 图注需校正。",
 "• SEM/EDS/XRD 与拉伸物理试样关联仍有待核项。",
 "• C/D 10点HV和SD尚未完整追溯。",
 "• C/D XRD不能当作已经完成全峰精修。",
 "• 无A–D TEM、原位应变或HDI应力测量。",
 "• B存在局部韧窝，不能写作纯B2脆断。"
]):
    text(s,8.12,2.23+i*.63,4.36,.53,msg,10.8,color=TEXT,va=MSO_ANCHOR.TOP)
text(s,.85,6.73,11.5,.22,"本PPT为作者机制审阅材料，未修改任何正式 TeX、BibTeX、模型或实验原件；所有展示图源见随附manifest。",9,color=MUTE)

with (OUT/"SOURCE_MANIFEST.csv").open("w",encoding="utf-8-sig",newline="") as f:
    w=csv.writer(f);w.writerow(["slide","source_relpath","sha256","source_bytes","use"]);w.writerows(SOURCE)
(OUT/"REFERENCE_NOTES.json").write_text(json.dumps(
    [{"marker":r[0],"title":r[1],"doi":r[2],"level":r[3],"scope":r[4]} for r in REFS],ensure_ascii=False,indent=2),encoding="utf-8")
prs.save(str(PPT))
print(json.dumps({"presentation":str(PPT),"slide_count":len(prs.slides),
                  "native_sources_used":len(SOURCE),"bytes":PPT.stat().st_size},ensure_ascii=False))
