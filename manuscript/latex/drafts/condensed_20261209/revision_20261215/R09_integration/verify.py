"""Check actual embedded images and citations, and package local review sources."""
import csv
import hashlib
import re
import shutil
from pathlib import Path

from PIL import Image, ImageDraw

D = Path("drafts/condensed_20261209")
B = D / "build/review_400dpi_20261215"
Q = D / "revision_20261215/R09_integration"
PACKAGE = B / "source_package"
JOBS = {"main":"HEA_v7_review_400dpi", "si":"HEA_v7_SI_400dpi"}


def put(name, head, rows):
    with (Q/name).open("w",newline="",encoding="utf8") as f:
        w=csv.writer(f)
        w.writerow(head)
        w.writerows(rows)


def copy(p):
    q=PACKAGE/p
    q.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(p,q)


def main():
    photos=[]
    refs=[]
    labels=[]
    assets=list(csv.DictReader((Q/"IMAGE_400DPI_MANIFEST.csv").open(encoding="utf8")))
    for doc,job in JOBS.items():
        def read(ext):
            return (B/(job+ext)).read_text(encoding="utf8",errors="replace")
        aux=read(".aux")
        log=read(".log")
        problems=re.findall(r"^.*(?:undefined|multiply defined|Missing character|Overfull|Fatal error).*$", log, re.I|re.M)
        print(doc,"problems:",problems)
        print(doc,"underfull",log.count("Underfull"),"PDF bytes",(B/(job+".pdf")).stat().st_size)
        keys=re.findall(r"\\bibcite\{([^}]+)\}\{\{(\d+)\}",aux)
        assert set(k for k,_ in keys)=={k for g in re.findall(r"\\citation\{([^}]+)\}",aux) for k in g.split(",")}
        refs.extend((doc,k,n) for k,n in keys)
        nums=re.findall(r"\\newlabel\{((?:fig|tab|eq|sec|subsec):[^}]+)\}\{\{([^}]*)\}\{([^}]*)\}",aux)
        assert len({k for k,_,_ in nums})==len(nums)
        labels.extend((doc,*t) for t in nums)
        my_assets=[r for r in assets if r["document"]==doc]
        embedded=[s.split() for s in read(".images").splitlines() if re.match(r"\s*\d+\s+\d+\s+image\s+",s)]
        assert len(embedded)==len(my_assets),(doc,embedded)
        for asset,item in zip(my_assets,embedded):
            assert (asset["out_px_w"],asset["out_px_h"])==tuple(item[3:5]),(asset,item)
            asset.update(pdf_page=item[0],actual_x_dpi=item[12],actual_y_dpi=item[13])
        assert "??" not in read(".txt")
        shots=sorted(B.glob(job+"-*.png"))
        assert len(shots)==read(".txt").count("\f")
        photos.extend(shots)
        for line in read(".fls").splitlines():
            if not line.startswith("INPUT "):continue
            p=Path(line[6:])
            if not p.is_absolute() and p.is_file() and B not in p.parents and p.suffix.lower() not in (".aux",".out"):
                copy(p)
    for p in (D/"main_elsevier.tex",D/"supplementary_information.tex",Path("bib/references.bib"),
              D/"assets_400dpi/graphics_map.tex"):
        copy(p)
    (PACKAGE/B).mkdir(parents=True,exist_ok=True)
    put("CITATION_FINAL.csv",["document","key","number"],refs)
    put("LAYOUT.csv",["document","label","number","page"],labels)
    put("IMAGE_400DPI_MANIFEST.csv",list(assets[0]),[list(r.values()) for r in assets])
    print("Citations per document:",[(d,sum(row[0]==d for row in refs)) for d in JOBS])
    print("Unique citation keys:",len({r[1] for r in refs}))
    for i in range(0,len(photos),6):
        sheet=Image.new("RGB",(1230,1190),"#dddddd")
        for j,f in enumerate(photos[i:i+6]):
            im=Image.open(f).convert("RGB")
            im.thumbnail((400,565))
            x,y=(j%3)*410,(j//3)*595
            ImageDraw.Draw(sheet).text((x+5,y+4),f.stem,fill="black")
            sheet.paste(im,(x,y+21))
        sheet.save(B/f"qa-{i//6+1}.jpg",quality=90)
    for doc,job in JOBS.items():
        pdf=B/(job+".pdf")
        print(doc,len(list(B.glob(job+"-*.png"))),hashlib.sha256(pdf.read_bytes()).hexdigest())


if __name__=="__main__":
    main()
