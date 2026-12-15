"""Adjust float anchors only, on top of the preserved Layout V3 sources."""
from pathlib import Path
import re
import subprocess

ROOT=Path(__file__).resolve().parents[6]
P=Path("manuscript/latex/drafts/condensed_20261209")
BASE="1bf7b2104f91f4afe93709b8d8e0c9eb20b2f7ef"


def old(name):
    p=P/name
    return subprocess.check_output(["git","show",f"{BASE}:{p.as_posix()}"],cwd=ROOT).decode()


def write(name,text):
    (ROOT/P/name).write_bytes(text.encode())


def replace(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b)


def main():
    for f in ("main_elsevier.tex","supplementary_information.tex"):
        s=old(f)
        s=s.replace("review_400dpi_layout_v3/HEA_v7_", "review_400dpi_layout_v4/HEA_v7_")
        s=s.replace("_400dpi_layout_v3}", "_400dpi_layout_v4}")
        write(f,s)
    f="sections/04_results_discussion.tex"
    s=old(f)
    a="\\subsection{Pareto fronts and candidate selection}"
    s=replace(s,"\\FloatBarrier\n\n"+a,a)
    table=re.search(r"\\begin\{table\*\}.*?\\end\{table\*\}",s,re.S)[0]
    s=replace(s,table+"\n\n","")
    # Delay only the table's queue entry, not the surrounding argument.
    a="结合非支配排序、参考权重方案评分及权重扰动结果"
    s=replace(s,a,table+"\n\n"+a)
    write(f,s)


if __name__=="__main__":
    main()
