"""Assemble exact pinned translations with label-keyed captions."""
import csv
import json
from pathlib import Path
import re
import subprocess

ROOT=Path(__file__).resolve().parents[4]
L=Path("manuscript/latex")
CN=L/"drafts/condensed_20261209"
OUT=L/"drafts/english_final"
TR=L/"drafts/english_translation"
BASE="39d7e0d5639596a597c328e692441282575266b4"
REV="749f3e328d1a460556bd422c80b2d39027cdbeb7"
D="drafts/english_final"
rows=[]


def git(*a):
    return subprocess.check_output(["git",*a],cwd=ROOT).decode("utf8")


def get(path,rev=REV,destination="",status="approved"):
    key=f"{rev}:{path.as_posix()}"
    data=git("show",key)
    rows.append([path.as_posix(),rev,git("rev-parse",key).strip(),status,str(destination)])
    return data


def write(p,s):
    p=ROOT/OUT/p
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(s.encode("utf8"))


SECTIONS={
    "01_introduction":["01_introduction/final_candidate_v3_en.tex"],
    "03_materials_methods":["02_framework/approved_en.tex","03_methods/02_2_to_02_3_approved_en.tex","03_methods/02_4_to_02_6_approved_en.tex"],
    "04_results_discussion":["04_results_discussion/"+f+"_approved_en.tex" for f in
        ("03_1_to_03_3","03_4","03_5_overview_D","03_5_B_C","03_5_A_synthesis")],
    "05_conclusions":["05_conclusions/approved_en.tex"]
}
F="06_figures_tables_si/"


def endarg(s,start):
    depth=1
    for i in range(start,len(s)):
        if s[i] in "{}" and s[i-1]!="\\":
            depth+=1 if s[i]=="{" else -1
            if not depth:return i
    raise ValueError("Unclosed caption")


def main():
    registry=json.loads(get(TR/(F+"caption_approved_v2.json"),destination="active figure/table captions"))
    caps={r["label"]:r["candidate_caption_tex"] for r in registry["captions"]}
    assert len(caps)==24
    used=[]
    block=r"\\begin\{(figure\*?|table\*?)\}.*?\\end\{\1\}"

    def apply(s):
        def do(m):
            t=m[0]
            label=re.search(r"\\label\{([^}]+)\}",t)[1]
            a=re.search(r"\\caption\s*\{",t).end()
            b=endarg(t,a)
            used.append(label)
            return t[:a]+caps[label]+t[b:]
        return re.sub(block,do,s,flags=re.S)

    def inputs(s):
        def use(m):
            path=L/(m[1]+".tex")
            if path.name in ("graphics400.tex","float_layout.tex"):return m[0]
            dest="figures/"+path.name
            data=(get(TR/(F+"figS2_approved_wrapper.tex"),destination=dest)
                  if path.name=="fig7_supplementary_original.tex" else get(path,BASE,dest,"locked geometry"))
            write(dest,apply(data))
            return rf"\input{{{D}/{dest[:-4]}}}"
        return re.sub(r"^\\input\{([^}]+)\}",use,s,flags=re.M)

    for dst,parts in SECTIONS.items():
        dest=f"sections/{dst}.tex"
        text="\n\n".join(get(TR/src,destination=dest,status="integration candidate, not line-approved"
                   if dst=="01_introduction" else "approved").strip() for src in parts)+"\n"
        write(dest,inputs(apply(text)))
    si=get(TR/(F+"supplementary_information_en.tex"),destination="supplementary_information.tex",status="complete; delegated review")
    si=re.sub(r"\\externaldocument\[main-\]\{[^}]+\}",lambda m:rf"\externaldocument[main-]{{{D}/build/HEA_v7_english}}",si)
    si=si.replace(r"\input{drafts/condensed_20261209/revision_20261215/R09_integration/graphics400}",
          "\\def\\Rgraphicmap{"+D+"/assets/map-si.tex}\n"+r"\input{drafts/condensed_20261209/revision_20261215/R09_integration/graphics400}")
    write("supplementary_information.tex",inputs(apply(si)))
    text=get(CN/"main_elsevier.tex",BASE,"main_elsevier.tex","locked skeleton")
    abstract=(ROOT/OUT/"abstract_approved.tex").read_text(encoding="utf8").strip()
    rows.append(["author task attachment, 2026-12-16","n/a","n/a","approved verbatim","abstract_approved.tex"])
    text=re.sub(r"\\begin\{abstract\}.*?\\end\{abstract\}",lambda m:abstract,text,flags=re.S)
    text=re.sub(r"\\begin\{keyword\}.*?\\end\{keyword\}",lambda m:
        "\\begin{keyword}\nHigh-entropy alloys \\sep Machine learning \\sep Laser cladding \\sep Multi-objective screening \\sep 316L stainless steel\n\\end{keyword}",text,flags=re.S)
    text=re.sub(r"%%Graphical abstract.*?\\fi\s*", "",text,flags=re.S)
    text=re.sub(r"\\externaldocument\[si-\]\{[^}]+\}",lambda m:rf"\externaldocument[si-]{{{D}/build/HEA_v7_english_SI}}",text)
    text=text.replace("drafts/condensed_20261209/sections",D+"/sections")
    text=text.replace("drafts/condensed_20261209/assets_400dpi/graphics_map_layout_v5.tex",D+"/assets/map-main.tex")
    text=text.replace("styles/elsevier_frontmatter_layout",D+"/frontmatter_layout")
    text=text.replace("pdfauthor={Author placeholder}","pdfauthor={Xiaojin Miao}")
    title=re.search(r"^\\title\{(.*)\}",text,re.M)[1]
    text=text.replace("pdftitle={Title placeholder}","pdftitle={"+title+"}")
    write("main_elsevier.tex",re.sub(r"^(%%[^\n]*?)[ \t]+$",r"\1",text,flags=re.M))
    write("frontmatter_layout.tex",get(L/"styles/elsevier_frontmatter_layout.tex",BASE,"frontmatter_layout.tex","English keyword label only").replace("关键词：","Keywords:"))
    assert sorted(used)==sorted(caps),used
    with (ROOT/OUT/"SOURCE_MAPPING.tsv").open("w",encoding="utf8",newline="") as f:
        w=csv.writer(f,delimiter="\t");w.writerow(["source","commit","blob","status","destination"]);w.writerows(rows)


if __name__=="__main__":
    main()
