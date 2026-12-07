"""Compute only composition descriptors and raw-curve QA, never model outputs."""
import csv
import io
import math
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw
from research import BASE, LATEX, OUT, ROOT, digest, get, rows

els = ("Fe","Co","Ni","Cr","Al","Ti")
properties = ROOT/"src/hea_v7/element_props.py"
table = {el:[float(v) for v in re.search(r'ElementRecord\("'+el+r'", ([^\n)]+)\)', properties.read_text())[1].split(",")]
         for el in els}
aw = [table[e][1] for e in els]
dw = [w/a for w,a in zip((23.28,16,34.51,22.74,1.82,1.65),aw)]
comps = [
    ("A","nominal",(22,21,32,16,4,5),"Methods Table 4"),
    ("B","nominal",(25,19,23,23,4,6),"Methods Table 4"),
    ("D","nominal",(20,16,34,24,4,2),"Methods Table 4"),
    ("A","EDS Area387 Map1",(33.35,14.86,27.38,16.86,3.74,3.82),"A_FACT_LOCK.csv / Element.docx p.8"),
    ("B","EDS area",(29.32,16.65,18.22,23.76,4.08,7.97),"20261203/20261203/Element.docx"),
    ("D","EDS D2-X2",tuple(100*x/sum(dw) for x in dw),"D_COMPOSITION_FACT_LOCK.csv / D2-X2.docx"),
]
out=[]
for alloy, state, comp, source in comps:
    f = [c/sum(comp) for c in comp]
    mean = lambda idx: sum(w*table[e][idx] for w,e in zip(f,els))
    std = lambda idx: math.sqrt(sum(w*(table[e][idx]-mean(idx))**2 for w,e in zip(f,els)))
    out.append((alloy,state,*comp,std(2),std(11),std(6),100*std(2)/mean(2),mean(5),100*(f[4]+f[5]),
                100*(f[1]+f[2]),source,"Computed proxies; not SHAP rerun or measured local modulus"))
rows("B_DESCRIPTOR_COMPARISON.csv",("alloy","composition_basis",*els,"atomic_radius_weighted_std_pm",
     "shear_modulus_weighted_std_GPa","melting_point_weighted_std_K","size_mismatch_pct","VEC","Al_plus_Ti_at_pct",
     "Ni_plus_Co_at_pct","source","limits"),out)

tens = LATEX+"exp/tensile_authoritative_20261124/"
manifest = {v["path"]:v for v in csv.DictReader(io.StringIO(get(BASE,tens+"SOURCE_MANIFEST.csv").decode()))}
rpt = {v["alloy"]:v for v in csv.DictReader(io.StringIO(get(BASE,tens+"TENSILE_RESULTS.csv").decode()))}
import hashlib
r=[]
for alloy,v in rpt.items():
    fn=f"raw/{alloy}_1.csv"
    raw=get(BASE,tens+fn)
    assert hashlib.sha256(raw).hexdigest()==manifest[fn]["sha256"]
    curve=list(csv.reader(io.StringIO(raw.decode("gb18030"))))[2:]
    valid=[(float(row[3]),float(row[4])) for row in curve if len(row)>=5 and row[3] and row[4]]
    peak=max(valid,key=lambda p:p[1])
    r.append((alloy,len(valid),v["Rp02_MPa"],v["UTS_MPa"],v["EL_pct"],
              round(float(v["UTS_MPa"])-float(v["Rp02_MPa"]),2),*peak,*valid[-1],
              manifest[fn]["sha256"],BASE))
rows("B_TENSILE_CURVE_ANALYSIS.csv",("alloy","raw_points","report_Rp02_MPa","report_UTS_MPa","report_total_EL_pct",
     "report_UTS_minus_Rp02_MPa","raw_strain_at_peak_pct","raw_peak_MPa","last_strain_pct","last_stress_MPa","raw_sha256","commit"),r)
print(out)
print(r)

if len(sys.argv)>1:
    dst=Path(sys.argv[1]);dst.mkdir(parents=True,exist_ok=True)
    sources=sorted((ROOT/(LATEX+"exp/20261203")).glob("**/*.tif"))
    sources+=sorted((ROOT/(LATEX+"exp/20261014-DUAN")).glob("**/B2-*.tif"))
    sheet=Image.new("RGB",(1600,math.ceil(len(sources)/5)*253),"white")
    draw=ImageDraw.Draw(sheet)
    for n,p in enumerate(sources):
        im=Image.open(p).convert("RGB");im.thumbnail((315,225))
        x,y=(n%5)*320,(n//5)*253
        sheet.paste(im,(x,y+20));draw.text((x+4,y),p.name,fill="black")
    sheet.save(dst/"raw_contact.png")
