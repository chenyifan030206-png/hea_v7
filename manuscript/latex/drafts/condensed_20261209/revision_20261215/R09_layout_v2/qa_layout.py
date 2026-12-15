"""Audit anchors, text parity, cache reuse, and effective DPI from final PDFs."""
import csv
from pathlib import Path
import re
import subprocess

from PIL import Image, ImageDraw

D = Path("drafts/condensed_20261209")
R = D/"revision_20261215"
Q = R/"R09_layout_v2"
B = D/"build/review_400dpi_layout_v2"
V = D/"build/review_400dpi_20261215"
OLD = "HEA_v7_review_400dpi"
NEW = OLD+"_layout_v2"
BASE = "07d612ddf5dab6e8cdb88145cf49ef2f83d7ee8c"


def read(p):
    return p.read_text(encoding="utf8")


def rows(p):
    with p.open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))


def save(p, data):
    with p.open("w",encoding="utf8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]))
        w.writeheader()
        w.writerows(data)


def baseline(p):
    return subprocess.check_output(["git","show",f"{BASE}:manuscript/latex/{p.as_posix()}"]).decode()


def prose(s):
    s=re.sub(r"\\begin\{(?:table|figure)\*?\}.*?\\end\{(?:table|figure)\*?\}", "", s, flags=re.S)
    s=re.sub(r"\\input\{[^}]+\}|\\FloatBarrier", "", s)
    return "\n".join(line for line in s.splitlines() if line.strip())


def output_labels(aux):
    return {key:(n,int(p)) for key,n,p in re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}",aux)}


def first_reference(pages, kind, n):
    name=r"(?:\bTable|表)" if kind=="Table" else r"\bFig\.?"
    token=rf"{name}\s+{n}(?![\d.])"
    for i,page in enumerate(pages,1):
        if re.search(token,page):
            return i
    raise ValueError((kind,n))


def main():
    for filename in ("sections/03_materials_methods.tex","sections/04_results_discussion.tex","main_elsevier.tex"):
        p=D/filename
        old,new=baseline(p),read(p)
        assert prose(old)==prose(new),filename
        def blocks(t):
            return [re.sub(r"\[[^\]]+\]","[]",b,count=1).replace(r"0.77\textheight",r"0.74\textheight")
                    for b in re.findall(r"\\begin\{(?:table|figure)\*?\}.*?\\end\{(?:table|figure)\*?\}",t,re.S)]
        assert blocks(old)==blocks(new),filename
    for f in ("supplementary_information.tex","sections/01_introduction.tex","sections/05_conclusions.tex"):
        assert read(D/f)==baseline(D/f),f
    oldaux,newaux=(read(path/(job+".aux")) for path,job in ((V,OLD),(B,NEW)))
    assert re.findall(r"^\\bibcite.*$",oldaux,re.M)==re.findall(r"^\\bibcite.*$",newaux,re.M)
    old,new=output_labels(oldaux),output_labels(newaux)
    assert {k:n for k,(n,p) in old.items()}=={k:n for k,(n,p) in new.items()}
    log=read(B/(NEW+".log"))
    assert not re.search(r"undefined|multiply defined|Missing character|Overfull|Fatal error",log,re.I)
    base_pages=read(V/(OLD+".txt")).split("\f")
    new_pages=read(B/(NEW+".txt")).split("\f")
    assert "??" not in "".join(new_pages)
    old_assets={r["figure"]:r for r in rows(R/"R09_integration/IMAGE_400DPI_MANIFEST.csv")}
    new_assets=rows(Q/"IMAGE_400DPI_MANIFEST.csv")
    images=[s.split() for s in read(B/"pdfimages.txt").splitlines() if re.match(r"\s*\d+\s+\d+\s+image\s+",s)]
    assert len(images)==len(new_assets)==13
    for r,i in zip(new_assets,images):
        assert [r["out_px_w"],r["out_px_h"]]==i[3:5]
        assert 392<=int(i[12])<=408 and 392<=int(i[13])<=408
        prior=old_assets[r["figure"]]
        assert prior["sha256"]==r["sha256"]
        r.update(pdf_page=i[0],actual_x_dpi=i[12],actual_y_dpi=i[13],
                 v1_cache="reused" if r["asset"]==prior["asset"] else "new_from_source")
    save(Q/"IMAGE_400DPI_MANIFEST.csv",new_assets)
    mapping={("Fig",n):sec for n,sec in enumerate(
        ("2.1","2.3","2.4","3.1","3.2","3.2","3.3","3.4","3.5 overview","3.5 D","3.5 B","3.5 C","3.5 A"),1)}
    mapping.update({("Table",1):"2.2",("Table",2):"2.5",("Table",3):"3.4"})
    output=[]
    for (kind,n),section in mapping.items():
        prefix="fig:" if kind=="Fig" else "tab:"
        key=next(k for k,v in old.items() if k.startswith(prefix) and v[0]==str(n))
        a,c=first_reference(base_pages,kind,n),first_reference(new_pages,kind,n)
        before,after=old[key][1],new[key][1]
        g=new_assets[n-1] if kind=="Fig" else {}
        output.append(dict(item=f"{kind} {n}",section=section,old_first_ref=a,old_float_page=before,
            old_lag=before-a,new_first_ref=c,new_float_page=after,new_lag=after-c,
            display_pt_w=g.get("display_pt_w",""),display_pt_h=g.get("display_pt_h",""),
            actual_x_dpi=g.get("actual_x_dpi",""),actual_y_dpi=g.get("actual_y_dpi","")))
    save(Q/"FIGURE_TABLE_LAYOUT_COMPARISON.csv",output)
    print("Figure means:",[sum(max(0,item[key]) for item in output[:13])/13 for key in ("old_lag","new_lag")])
    print("Figure max delay:",max(item["new_lag"] for item in output[:13]))
    print("Underfull:",log.count("Underfull"),"pages:",len(new_pages)-1)
    thumbs=sorted(B.glob("page-*.jpg"))
    assert len(thumbs)==len(new_pages)-1
    for i in range(0,len(thumbs),6):
        sheet=Image.new("RGB",(1230,1190),"#dddddd")
        for j,f in enumerate(thumbs[i:i+6]):
            im=Image.open(f)
            im.thumbnail((400,565))
            x,y=(j%3)*410,(j//3)*595
            ImageDraw.Draw(sheet).text((x+6,y+5),f.stem,fill="black")
            sheet.paste(im,(x,y+21))
        sheet.save(B/f"qa-{i//6+1}.jpg",quality=90)


if __name__=="__main__":
    main()
