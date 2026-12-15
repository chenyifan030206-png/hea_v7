"""Check pages, bibliographies and image PPI against the pinned layout PDF."""
from pathlib import Path
import re
from PIL import Image, ImageDraw

D=Path("drafts/condensed_20261209/build")
V=D/"review_400dpi_layout_v5"
B=D/"review_400dpi_text_v2"


def read(p,name,ext):
    return (p/(name+ext)).read_text(encoding="utf8")


def items(p,name):
    aux=read(p,name,".aux")
    cites=re.findall(r"^\\bibcite.*$",aux,re.M)
    labels=re.findall(r"^\\newlabel\{((?:fig|tab|eq|subsec|sec):[^}]+)\}\{\{([^}]+)\}\{([^}]+)\}",aux,re.M)
    assert len({k for k,n,page in labels})==len(labels)
    imgs=[s.split() for s in read(p,name,".images").splitlines()
          if re.match(r"\s*\d+\s+\d+\s+image\s+",s)]
    return cites,labels,[r[:1]+r[3:5]+r[12:14] for r in imgs]


for family,refs,imgs in (("review",49,13),("SI",5,2)):
    root=f"HEA_v7_{family}_400dpi"
    old,new=root+"_layout_v5",root+"_layout_v3_text_v2"
    cites,labels,images=items(B,new)
    oldcites,oldlabels,oldimages=items(V,old)
    assert (oldcites,oldimages)==(cites,images)
    assert {k:n for k,n,p in oldlabels}=={k:n for k,n,p in labels}
    assert [(k,p) for k,n,p in oldlabels if k.startswith(("fig:","tab:"))]==[
        (k,p) for k,n,p in labels if k.startswith(("fig:","tab:"))]
    assert len(cites)==refs and len(images)==imgs and all(r[-2:]==["400","400"] for r in images)
    log=read(B,new,".log")
    assert not re.search(r"undefined|multiply defined|Missing character|Overfull|Fatal error|not found.*(png|pdf)",log,re.I)
    txt=read(B,new,".txt")
    assert "??" not in txt
    print(family,len(cites),len(images),txt.count("\f"),"underfull",log.count("Underfull"))
pages=sorted(B.glob("final-page-*.jpg"))
assert len(pages)==19
for i in range(0,len(pages),6):
    sheet=Image.new("RGB",(1230,1190),"#ddd")
    for j,p in enumerate(pages[i:i+6]):
        im=Image.open(p)
        im.thumbnail((400,565))
        x,y=(j%3)*410,(j//3)*595
        ImageDraw.Draw(sheet).text((x+5,y+4),p.stem,fill="black")
        sheet.paste(im,(x,y+21))
    sheet.save(B/f"qa-text-{i//6+1}.jpg",quality=90)
