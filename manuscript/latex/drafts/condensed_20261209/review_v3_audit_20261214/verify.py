"""Run with python -B from the independent checkout after the final build."""
from pathlib import Path
import re, subprocess, csv, hashlib
from PIL import Image, ImageDraw
import HEA_v7_V3_apply_locked as locked

audit = Path(__file__).resolve().parent
build = audit.parent / "build/review_v3_20261214"
def read(p):
    return p.read_text(encoding="utf8")

src = {f:subprocess.check_output(["git","show",locked.BASE+":"+locked.P+f]).decode().replace("\r\n","\n") for f in locked.FILES}
expected = locked.transform(src)
assert all(read(audit.parent/f)==v for f,v in expected.items())
print("Locked sources matched:",len(expected))
images=[]
equations=set()
with (audit/"LAYOUT.csv").open("w",encoding="utf8",newline="") as out:
    writer=csv.writer(out,lineterminator="\n")
    writer.writerow(["document","label","number","page"])
    for doc,nfig,ntab,pages in [("review",13,3,24),("SI",1,6,6)]:
        name="HEA_v7_condensed_"+doc+"_V3"
        aux=read(build/(name+".aux"))
        log=read(build/(name+".log"))
        assert not re.search(r"undefined|multiply defined|Missing character|Overfull|File .*not found|Fatal error|Package xr Warning",log,re.I)
        print(doc,log.count("Underfull"),log.count("Warning:"))
        for kind,count in [("fig",nfig),("tab",ntab),("eq",6 if doc=="review" else 0)]:
            matches=re.findall(r"\\newlabel\{("+kind+r":[^}]+)\}\{\{([^}]+)\}\{([^}]+)\}",aux)
            assert [m[1] for m in matches]==[("S" if doc=="SI" else "")+str(n+1) for n in range(count)]
            writer.writerows((doc,*m) for m in matches)
        if doc=="review":
            cited={k for c in re.findall(r"\\citation\{([^}]+)\}",aux) for k in c.split(",")}
            keys=re.findall(r"\\bibcite\{([^}]+)\}",aux)
            assert len(keys)==75 and set(keys)==cited
        pdf=build/(name+".pdf")
        txt=subprocess.check_output(["pdftotext","-enc","UTF-8","-layout",str(pdf),"-"]).decode()
        assert "??" not in txt and txt.count("\f")==pages
        (build/(name+".txt")).write_text(txt,encoding="utf8")
        print(doc, "numbered:", re.findall(r"\((S?\d+)\)\s*$",txt,re.M)[:35])
        shots=sorted(build.glob(name+"-*.jpg"))
        assert len(shots)==pages
        images.extend(shots)
        current=set()
        for file,tex in expected.items():
            if (file=="supplementary_information.tex")!=(doc=="SI"): continue
            for body in re.findall(r"\\begin\{(?:align|equation)\}(.*?)\\end\{(?:align|equation)\}",tex,re.S):
                current.add(re.sub(r"\s|&|\\label\{.*?\}","",body))
        assert not current.intersection(equations)
        equations.update(current)
for k in range(0,len(images),6):
    sheet=Image.new("RGB",(1080,1060),"lightgray")
    draw=ImageDraw.Draw(sheet)
    for i,f in enumerate(images[k:k+6]):
        im=Image.open(f)
        assert sum(im.convert("L").histogram()[:160])>1000,f
        im.thumbnail((350,495))
        x,y=(i%3)*360,(i//3)*530
        sheet.paste(im,(x,y+25))
        draw.text((x+8,y+5),f.stem.split("condensed_")[1],fill="black")
    sheet.save(build/("qa-%s.jpg"%(k//6+1)),quality=90)
for f in sorted(build.glob("*.pdf")):
    with f.open("rb") as stream:
        print(f.name,hashlib.file_digest(stream,"sha256").hexdigest())
