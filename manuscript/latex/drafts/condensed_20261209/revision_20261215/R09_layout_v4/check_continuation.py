"""Verify prose and 400 DPI parity, and measure the recovered column space."""
from pathlib import Path
import re
import sys
from PIL import Image, ImageDraw

D=Path("drafts/condensed_20261209")
R=D/"revision_20261215"
Q=R/"R09_layout_v4"
B=D/"build/review_400dpi_layout_v4"
V=D/"build/review_400dpi_layout_v3"
sys.path.insert(0,str(R/"R09_layout_v3"))
from qa_layout_v3 import qa, geometry
qa.BASE="1bf7b2104f91f4afe93709b8d8e0c9eb20b2f7ef"


def job(v,si=False):
    return ("HEA_v7_SI_400dpi" if si else "HEA_v7_review_400dpi")+f"_layout_v{v}"


def read(p,name,ext):
    return qa.read(p/(name+ext))


for name in ("main_elsevier.tex","supplementary_information.tex","sections/04_results_discussion.tex"):
    p=D/name
    before,after=qa.baseline(p),qa.read(p)
    def strip(s):
        return qa.prose(re.sub(r"^\\externaldocument.*$","",s,flags=re.M))
    assert strip(before)==strip(after)
    def floats(s):
        return re.findall(r"\\begin\{(?:table|figure)\*?\}.*?\\end\{(?:table|figure)\*?\}",s,re.S)
    assert floats(before)==floats(after)

for si in (False,True):
    prev,new=job(3,si),job(4,si)
    before,after=read(V,prev,".aux"),read(B,new,".aux")
    assert re.findall(r"^\\bibcite.*$",before,re.M)==re.findall(r"^\\bibcite.*$",after,re.M)
    log=read(B,new,".log")
    assert not re.search(r"undefined|multiply defined|Missing character|Overfull|Fatal error",log,re.I)
    def assets(path,name):
        return [tuple(s.split()[3:5]+s.split()[12:14]) for s in read(path,name,".images").splitlines()
                if re.match(r"\s*\d+\s+\d+\s+image\s+",s)]
    assert assets(V,prev)==assets(B,new)

v3,v4=job(3),job(4)
before,after=[geometry(path/(name+".pdf"),ver,qa.output_labels(read(path,name,".aux")))
              for path,name,ver in [(V,v3,"V3"),(B,v4,"V4")]]
qa.save(Q/"PAGE_SPACE_UTILIZATION.csv",before+after)
print("p10 longest gaps", [(rows[9]["left_longest_gap_pt"],rows[9]["right_longest_gap_pt"]) for rows in (before,after)])
pages=qa.output_labels(read(B,v4,".aux"))
print("placements",[(k,p) for k,p in pages.items() if k.startswith(("fig:","tab:","sec:conclusions"))])
for n in range(0,len(after),6):
    sheet=Image.new("RGB",(1230,1190),"#ddd")
    for j,i in enumerate(range(n,min(n+6,len(after)))):
        im=Image.open(B/f"page-{i+1:02}.jpg")
        im.thumbnail((400,565))
        x,y=(j%3)*410,(j//3)*595
        ImageDraw.Draw(sheet).text((x+5,y+4),str(i+1),fill="black")
        sheet.paste(im,(x,y+21))
    sheet.save(B/f"qa-{n//6+1}.jpg",quality=90)
