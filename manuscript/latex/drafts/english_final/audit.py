"""Compare locked source evidence and test the final English PDF builds."""
from collections import Counter
import csv
from decimal import Decimal
from pathlib import Path
import hashlib
import json
import re
import sys

from PIL import Image, ImageDraw

D=Path("drafts/english_final")
C=Path("drafts/condensed_20261209")
B=D/"build"
CN=C/"build/review_400dpi_text_v2"
warnings=[]


def read(path):
    return path.read_text(encoding="utf8")


def source(path):
    return re.sub(r"(?<!\\)%[^\n]*","",read(path))


def commands(text,cmd):
    return re.findall(r"\\(?:"+cmd+r")\{([^}]+)\}",text)


def no_caption(text):
    from integrate import endarg
    for m in reversed(list(re.finditer(r"\\caption\s*\{",text))):
        text=text[:m.end()]+text[endarg(text,m.end()):]
    return text


def tokens(text):
    text=re.sub(r"[\\](?:label|cite|eqref|ref|input|includegraphics|IfFileExists)\{[^}]*\}", "",no_caption(text))
    text=re.sub(r",(?=\d{3}\b)","",text.replace(r"\,", "").replace("{,}",""))
    return Counter(re.findall(r"(?<![A-Za-z\d])\d+(?:\.\d+)?",text))


def frozen_records(results):
    s=C/"supplementary_data"
    def rows(file):
        with file.open(encoding="utf-8-sig",newline="") as f:
            return list(csv.DictReader(f))
    pool=rows(s/"Data_S14_candidate_space.csv")
    assert len(pool)==75885 and sum(r["pareto_front_rank"]=="0" for r in pool)==978
    for r in rows(s/"Data_S5_validation_ranking.csv"):
        assert r["nominal_at_percent_string"] in results
        line=next(l for l in results.splitlines() if l.startswith(r["alloy"]+" & "))
        vals=[r[k] for k in ("O1_hardness_benefit","O2_strength_threshold","O3_ductility_safety",
                            "O4_phase_safety","O5_applicability_boundary")]
        assert line.split(" & ")[-5:]==[f"{float(x):.3f}"+(r" \\" if i==4 else "") for i,x in enumerate(vals)]
    s8=rows(s/"Data_S8_feature_optimization.csv")
    assert [round(float(r["optimized_value"]),3) for r in s8]==[.811,.943,.866,.860,.852,.932]
    assert float(s8[0]["fs0_value"])==.787
    s9=rows(s/"Data_S9_oof_performance.csv")
    assert round(float(next(r for r in s9 if r["metric"]=="micro_PR_AUC")["existing_csv_check"]),3)==.932
    mech={r["alloy"]:r for r in rows(s/"Data_S15_mechanical_properties.csv")}
    tensile=rows(Path("exp/tensile_authoritative_20261124/TENSILE_RESULTS.csv"))
    fields=("Rp02_MPa","UTS_MPa","EL_pct","specimen_count","UTS_minus_Rp02_MPa")
    for r in tensile:
        assert all(Decimal(r[k])==Decimal(mech[r["alloy"]][k]) for k in fields)
    b,c,a=(mech[k] for k in "BCA")
    def delta(field):
        return (100*(Decimal(c[field])/Decimal(b[field])-1)).quantize(Decimal(".01"))
    assert delta("HV0_2_mean")==Decimal("-14.82") and delta("UTS_MPa")==Decimal("21.02")
    assert [Decimal(a[k]) for k in ("Rp02_MPa","UTS_MPa","EL_pct","UTS_minus_Rp02_MPa","work_MJ_m3")]==[
        Decimal(k) for k in ("665.19","1040.35","26.61","375.16","246.34")]
    return {"candidate_rows":len(pool),"first_front":978,"mechanical_crosswalk":"four authorized samples, no new processing",
            "sources":["Data_S5","Data_S8","Data_S9","Data_S14","Data_S15","exp/tensile_authoritative_20261124/TENSILE_RESULTS.csv"]}


def patterns(text):
    return [re.sub(r"\s+","",m[0]) for m in re.finditer(
        r"\\begin\{(equation\*?|align\*?|table\*?|figure\*?)\}.*?\\end\{\1\}",
        no_caption(text),re.S)]


def static():
    result={}
    for f in ("sections/01_introduction.tex","sections/03_materials_methods.tex","sections/04_results_discussion.tex",
              "sections/05_conclusions.tex","supplementary_information.tex"):
        old,new=source(C/f),source(D/f)
        assert not re.search(r"[\u3400-\u9fff]",new),f
        assert sorted(commands(old,"cite"))==sorted(commands(new,"cite")),f
        assert sorted(commands(old,"label"))==sorted(commands(new,"label")),f
        structural=patterns(old)==patterns(new)
        assert structural,f
        a,b=tokens(old),tokens(new)
        result[f]={"display_block_parity":structural,"citation_multiset_parity":True,
                   "numeric_only_cn":dict(a-b),"numeric_only_en":dict(b-a),
                   "subsections":len(commands(new,"subsection"))}
        # The SI translates prose in order; math and numbers are stronger than just token parity.
        if f.startswith("supplementary"):
            math=r"(?<!\\)\$(.*?)(?<!\\)\$|\\\((.*?)\\\)"
            assert re.findall(math,no_caption(old),re.S)==re.findall(math,no_caption(new),re.S)
    intro=source(D/"sections/01_introduction.tex")
    payload=re.sub(r"^\\(?:section|label)\{[^}]+\}\s*","",intro,flags=re.M)
    assert len(re.split(r"\n\s*\n",payload.strip()))==6
    methods=source(D/"sections/03_materials_methods.tex")
    results=source(D/"sections/04_results_discussion.tex")
    con=source(D/"sections/05_conclusions.tex")
    si=source(D/"supplementary_information.tex")
    abstract=source(D/"abstract_approved.tex")
    assert abstract.strip() in source(D/"main_elsevier.tex")
    assert len(commands(methods,"subsection"))==6 and len(commands(results,"subsection"))==5
    assert len(commands(si,"section"))==5 and len(commands(si,"subsection"))==18
    assert re.findall(r"^\(([1-4])\)",con,re.M)==list("1234")
    for number,p in [
        ("0.787",abstract+con),("0.811",abstract+con),("0.852",abstract),("0.943",abstract),
        ("75,885",abstract),("978",results+con),("0.932",results+con),("14.82",abstract),
        ("21.02",abstract),("0.60",abstract),("8.69",abstract),("665.19",results+abstract),
        ("1040.35",results+abstract),("26.61",results+abstract),("375.16",results),("246.34",results),
        ("20260509",si),("20260510",si),("20260514",si),
        ("Fe22Co21Ni32Cr16Al4Ti5",results),("Fe25Co19Ni23Cr23Al4Ti6",results),
        ("Fe24Co20Ni23Cr23Al4Ti6",results),("Fe20Co16Ni34Cr24Al4Ti2",results)]:
        assert number in p,number
    result["frozen_records"]=frozen_records(results)
    return result


def sha(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def compile_audit(cn):
    final={}
    all_shots=[]
    for name,prev,nfig,ntab,nrefs in [
        ("HEA_v7_english","HEA_v7_review_400dpi_layout_v3_text_v2",13,3,49),
        ("HEA_v7_english_SI","HEA_v7_SI_400dpi_layout_v3_text_v2",2,6,5)]:
        aux=read(B/(name+".aux"))
        srcaux=read(cn/(prev+".aux"))
        log=read(B/(name+".log"))
        assert not re.search(r"undefined|multiply defined|Missing character|Fatal error|Package xr Warning",log,re.I)
        cite=lambda s: re.findall(r"^\\bibcite\{([^}]+)\}",s,re.M)
        assert cite(aux)==cite(srcaux) and len(cite(aux))==nrefs
        labels=re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}",aux,re.M)
        assert len({k for k,_,_ in labels})==len(labels)
        assert sum(k.startswith("fig:") for k,_,_ in labels)==nfig
        assert sum(k.startswith("tab:") for k,_,_ in labels)==ntab
        def images(directory,job):
            return [l.split()[3:5]+l.split()[12:14] for l in read(directory/(job+".images")).splitlines()
                    if re.match(r"\s*\d+\s+\d+\s+image\s+",l)]
        im=images(B,name)
        assert im==images(cn,prev) and len(im)==nfig and all(x[-2:]==["400","400"] for x in im)
        txt=read(B/(name+".txt"))
        assert "??" not in txt and not re.search(r"[\u3400-\u9fff]",txt)
        pdf=B/(name+".pdf")
        pages=txt.count("\f")
        shots=sorted(B.glob(name+"-*.jpg"))
        assert len(shots)==pages
        all_shots.extend(shots)
        final[name]=dict(pages=pages,bytes=pdf.stat().st_size,sha256=sha(pdf),references=nrefs,
            figure_table_positions=[x for x in labels if x[0].startswith(("tab:","fig:"))],
            overfull=[l for l in log.splitlines() if "Overfull" in l], underfull=log.count("Underfull"))
    for i in range(0,len(all_shots),6):
        sheet=Image.new("RGB",(1230,1190),"#ddd")
        for j,p in enumerate(all_shots[i:i+6]):
            im=Image.open(p)
            im.thumbnail((400,565))
            x,y=(j%3)*410,(j//3)*595
            ImageDraw.Draw(sheet).text((x+5,y+4),p.stem,fill="black")
            sheet.paste(im,(x,y+21))
        sheet.save(B/f"qa-{i//6+1}.jpg",quality=90)
    return final


if __name__=="__main__":
    data={"static":static()}
    if len(sys.argv)>1:
        data["build"]=compile_audit(Path(sys.argv[1])/CN)
    print(json.dumps(data,indent=2))
    if "build" in data:
        (D/"FINAL_QA.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf8")
