"""Apply the bounded layout update to the exact V2 sources."""
from pathlib import Path
import re
import subprocess

ROOT=Path(__file__).resolve().parents[6]
BASE="47784b0d99ac19c1340238624bc567b73d985b23"
D="drafts/condensed_20261209"
P=Path("manuscript/latex")/D
R="revision_20261215"
Q=P/R/"R09_layout_v3"


def old(p):
    return subprocess.check_output(["git","show",f"{BASE}:{p.as_posix()}"],cwd=ROOT).decode()


def get(s):
    return old(P/s)


def put(p,s):
    (ROOT/p).write_bytes(s.encode())


def once(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b)


def main():
    s=get("main_elsevier.tex")
    s=once(s,"R09_layout_v2/float_layout","R09_layout_v3/float_layout")
    s=once(s,"review_400dpi_20261215/HEA_v7_SI_400dpi","review_400dpi_layout_v3/HEA_v7_SI_400dpi_layout_v3")
    put(P/"main_elsevier.tex",s)
    s=get("supplementary_information.tex")
    put(P/"supplementary_information.tex",once(s,"review_400dpi_20261215/HEA_v7_review_400dpi",
        "review_400dpi_layout_v3/HEA_v7_review_400dpi_layout_v3"))
    s=get("sections/04_results_discussion.tex")
    keep="\\FloatBarrier\n\n\\subsection{Experimental validation"
    s=once(s,keep,"@@KEEP@@")
    assert s.count("\\FloatBarrier\n\n")==6
    s=s.replace("\\FloatBarrier\n\n","").replace("@@KEEP@@",keep)
    for n in (4,7,8):
        s=once(s,f"R09_layout_v2/fig{n}",f"R09_layout_v3/fig{n}")
        wrapper=get(f"{R}/R09_layout_v2/fig{n}.tex")
        put(Q/f"fig{n}.tex",once(wrapper,"[!tp]","[!t]"))
    table=re.search(r"\\begin\{table\*\}.*?\\end\{table\*\}",s,re.S)[0]
    s=once(s,table+"\n\n","")
    anchor=f"\\input{{{D}/{R}/R09_layout_v3/fig8}}"
    s=once(s,anchor,anchor+"\n\n"+table)
    for alloy,anchor in [("d","Fig.~\\ref{fig:validation_evidence_heatmap}(d) 显示"),
                         ("b","D 较低的实际 Ti 合金化水平"),("a","B 与 C 的硬度")]:
        block=next(x for x in re.findall(r"\\begin\{figure\*\}.*?\\end\{figure\*\}",s,re.S)
                   if f"fig:alloy_{alloy}_microstructure" in x)
        s=once(s,block+"\n\n","")
        s=once(s,anchor,block.replace("[!tp]","[!t]",1)+"\n\n"+anchor)
    for anchor in (r"\subsection{Pareto fronts and candidate selection}",):
        s=once(s,anchor,"\\FloatBarrier\n\n"+anchor)
    put(P/"sections/04_results_discussion.tex",s)


if __name__=="__main__":
    main()
