"""Geometry-based audit; records page regions, not image ink coverage."""
import csv
from pathlib import Path
import re
import sys

import pymupdf as fitz
from PIL import Image, ImageChops, ImageDraw


D=Path("drafts/condensed_20261209")
R=D/"revision_20261215"
Q=R/"R09_layout_v3"
V=R/"R09_layout_v2"
B=D/"build/review_400dpi_layout_v3"
O=D/"build/review_400dpi_layout_v2"
J="HEA_v7_review_400dpi_layout_v3"
K="HEA_v7_review_400dpi_layout_v2"
sys.path.insert(0,str(V))
import qa_layout as qa
qa.BASE="47784b0d99ac19c1340238624bc567b73d985b23"
TOP,BOTTOM=81,763


def rects(page):
    for block in page.get_text("dict",flags=fitz.TEXTFLAGS_DICT & ~fitz.TEXT_PRESERVE_IMAGES)["blocks"]:
        for line in block.get("lines",[]):
            s="".join(x["text"] for x in line["spans"]).strip()
            if s:
                yield fitz.Rect(line["bbox"]),s


def ranges(items):
    merged=[]
    for a,b in sorted(items):
        if merged and a<=merged[-1][1]+3:
            merged[-1][1]=max(b,merged[-1][1])
        else:
            merged.append([a,b])
    return merged


def geometry(path,ver,labels):
    result=[]
    with fitz.open(path) as doc:
        for p in doc:
            page=p.number+1
            figs=[n for k,(n,num) in labels.items() if k.startswith("fig:") and num==page]
            images=[fitz.Rect(x["bbox"]) for x in p.get_image_info()]
            lines=list(rects(p))
            caps=[]
            for img,n in zip(sorted(images,key=lambda x:(x.y0,x.x0)),figs):
                head=next((r for r,t in lines if re.match(rf"Fig\.\s*{n}\.",t) and r.y0>=img.y1-2),None)
                if head is not None:
                    caps.append(head)
                    end=head.y1
                    for r,t in sorted(lines,key=lambda x:x[0].y0):
                        if r.y0>=head.y1-2 and r.y0<=end+4 and r.height<=head.height+0.8 and abs(r.x0-head.x0)<5:
                            caps.append(r)
                            end=max(end,r.y1)
            page_number=next((round(r.y0,2) for r,s in lines if s==str(page) and r.y0>BOTTOM),"")
            mid=p.rect.width/2
            body=[r for r,s in lines if TOP-2<=r.y0<BOTTOM and r not in caps]
            table=any(k.startswith("tab:") and num==page for k,(n,num) in labels.items())
            floatonly=bool(images and not body and not table)
            if page==1: reason="frontmatter/title/abstract"
            elif floatonly: reason="dedicated full-width float"
            else: reason="column text / floats / natural section or page break"
            row=dict(version=ver,page=page,figures=";".join(figs),image_top=min((round(r.y0,2) for r in images),default=""),
                 image_bottom=max((round(r.y1,2) for r in images),default=""),caption_bottom=max((round(r.y1,2) for r in caps),default=""),
                 page_number_y=page_number,float_only=floatonly,reason=reason)
            row["top_extra"]=round(max(0,row["image_top"]-TOP),2) if images else ""
            for side,x0,x1 in [("left",36,mid-1),("right",mid+1,p.rect.width-36)]:
                text=[r for r in body if r.x0<x1 and r.x1>x0]
                row[side+"_text_start"]=min((round(r.y0,2) for r in text),default="")
                row[side+"_text_end"]=max((round(r.y1,2) for r in text),default="")
                occ=[(max(TOP,r.y0),min(BOTTOM,r.y1)) for r in [*text,*images,*caps]
                     if r.x0<x1 and r.x1>x0 and r.y0<BOTTOM and r.y1>TOP]
                merged=ranges(occ)
                row[side+"_unused_pt"]=round(BOTTOM-TOP-sum(b-a for a,b in merged),2)
                spans=[(TOP,TOP),*merged,(BOTTOM,BOTTOM)]
                row[side+"_longest_gap_pt"]=round(max(b[0]-a[1] for a,b in zip(spans,spans[1:])),2)
            result.append(row)
    return result


def canvas(assets):
    output=[]
    for row in assets:
        if row["figure"] not in ("main04","main07","main10","main11","main12","main13"):continue
        with Image.open(row["source"]) as img:
            original=img.size
            img.thumbnail((900,900))
            lay=Image.new("RGBA",img.size,"white")
            lay.alpha_composite(img.convert("RGBA"))
            box=ImageChops.difference(lay.convert("RGB"),Image.new("RGB",lay.size,"white")).getbbox()
            x,y,w,h=box
            output.append(dict(figure=row["figure"],source_width=original[0],source_height=original[1],
                approx_bbox_px=";".join(str(round(z*o/k)) for z,o,k in zip(box,original*2,lay.size*2)),
                bbox_canvas_fraction=round((w-x)*(h-y)/(lay.width*lay.height),5),
                display_pt_w=row["display_pt_w"],display_pt_h=row["display_pt_h"],crop="none"))
    qa.save(Q/"CANVAS_EXTENTS.csv",output)


def main():
    for f in ("main_elsevier.tex","sections/04_results_discussion.tex","sections/03_materials_methods.tex",
              "sections/01_introduction.tex","sections/05_conclusions.tex","supplementary_information.tex"):
        p=D/f
        was,now=qa.baseline(p),qa.read(p)
        def clean(s):
            return qa.prose(re.sub(r"^\\externaldocument.*$","",s,flags=re.M))
        assert clean(was)==clean(now),f
        def floats(s):
            return [re.sub(r"\[[^\]]+\]","[]",b,count=1) for b in
                    re.findall(r"\\begin\{(?:table|figure)\*?\}.*?\\end\{(?:table|figure)\*?\}",s,re.S)]
        assert floats(was)==floats(now),f
    oldaux,newaux=qa.read(O/(K+".aux")),qa.read(B/(J+".aux"))
    cite=lambda s: re.findall(r"^\\bibcite.*$",s,re.M)
    assert cite(oldaux)==cite(newaux) and len(cite(newaux))==49
    old,new=qa.output_labels(oldaux),qa.output_labels(newaux)
    assert {k:n for k,(n,p) in old.items()}=={k:n for k,(n,p) in new.items()}
    for j in (J,"HEA_v7_SI_400dpi_layout_v3"):
        log=qa.read(B/(j+".log"))
        assert not re.search(r"undefined|multiply defined|Missing character|Overfull|Fatal error",log,re.I)
        print(j, "underfull",log.count("Underfull"))
    assets=qa.rows(Q/"IMAGE_400DPI_MANIFEST.csv")
    v2={r["figure"]:r for r in qa.rows(V/"IMAGE_400DPI_MANIFEST.csv")}
    image_lines=[s.split() for s in qa.read(B/(J+".images")).splitlines() if re.match(r"\s*\d+\s+\d+\s+image\s+",s)]
    assert len(image_lines)==len(assets)==13
    for r,i in zip(assets,image_lines):
        assert [r["out_px_w"],r["out_px_h"]]==i[3:5] and all(392<=int(x)<=408 for x in i[12:14])
        assert r["sha256"]==v2[r["figure"]]["sha256"]
        r.update(pdf_page=i[0],actual_x_dpi=i[12],actual_y_dpi=i[13],
                 v2_cache="reused" if v2[r["figure"]]["asset"]==r["asset"] else "new_from_source")
    qa.save(Q/"IMAGE_400DPI_MANIFEST.csv",assets)
    canvas(assets)
    pages=qa.read(B/(J+".txt")).split("\f")
    rows=[]
    for prev in qa.rows(V/"FIGURE_TABLE_LAYOUT_COMPARISON.csv"):
        kind,n=prev["item"].split()
        prefix="fig:" if kind=="Fig" else "tab:"
        key=next(k for k,v in old.items() if k.startswith(prefix) and v[0]==n)
        start=qa.first_reference(pages,kind,int(n))
        r=assets[int(n)-1] if kind=="Fig" else {}
        rows.append(dict(item=prev["item"],section=prev["section"],v2_first=prev["new_first_ref"],v2_float=old[key][1],
            v2_lag=prev["new_lag"],v3_first=start,v3_float=new[key][1],v3_lag=new[key][1]-start,
            display_pt_w=r.get("display_pt_w",""),display_pt_h=r.get("display_pt_h",""),
            x_dpi=r.get("actual_x_dpi",""),y_dpi=r.get("actual_y_dpi","")))
    qa.save(Q/"FIGURE_TABLE_LAYOUT_COMPARISON.csv",rows)
    print("mean/max",sum(max(0,r["v3_lag"]) for r in rows[:13])/13,max(r["v3_lag"] for r in rows[:13]))
    previous=geometry(O/(K+".pdf"),"V2",old)
    current=geometry(B/(J+".pdf"),"V3",new)
    for row in previous+current:
        match=next((i for i in previous if row["figures"] and i["figures"]==row["figures"]),None)
        row["matched_v2_figure_page"]=match["page"] if match else ""
        row["top_extra_delta_pt"]=round(row["top_extra"]-match["top_extra"],2) if match and row["top_extra"]!="" else ""
    qa.save(Q/"PAGE_SPACE_UTILIZATION.csv",previous+current)
    files=[B/f"page-{i:02}.jpg" for i in range(1,len(current)+1)]
    for i in range(0,len(files),6):
        sheet=Image.new("RGB",(1230,1190),"#ddd")
        for j,f in enumerate(files[i:i+6]):
            im=Image.open(f)
            im.thumbnail((400,565))
            x,y=(j%3)*410,(j//3)*595
            ImageDraw.Draw(sheet).text((x+5,y+4),f.stem,fill="black")
            sheet.paste(im,(x,y+21))
        sheet.save(B/f"qa-{i//6+1}.jpg",quality=90)


if __name__=="__main__":
    main()
