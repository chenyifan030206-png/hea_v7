"""Replay layout-only changes from the verified R09 commit."""
from pathlib import Path
import re
import subprocess

BASE = "07d612ddf5dab6e8cdb88145cf49ef2f83d7ee8c"
ROOT = Path(__file__).resolve().parents[6]
P = Path("manuscript/latex/drafts/condensed_20261209")
D = "drafts/condensed_20261209"
Q = P / "revision_20261215/R09_layout_v2"
WR = D + "/revision_20261215/R09_layout_v2"


def orig(p):
    return subprocess.check_output(["git", "show", f"{BASE}:{p.as_posix()}"], cwd=ROOT).decode("utf8")


def write(p,s):
    (ROOT/p).write_bytes(s.encode("utf8"))


def once(s, old, new):
    assert s.count(old)==1, old
    return s.replace(old,new)


def move(s,block,anchor):
    s=once(s,block+"\n\n","")
    return once(s,anchor,block+"\n\n"+anchor)


def after_label(s,block,label):
    s=once(s,block+"\n\n","")
    a=f"\\label{{{label}}}\n\n"
    return once(s,a,a+block+"\n\n")


def guard(s,anchor):
    return once(s,"\n"+anchor,"\n\\FloatBarrier\n\n"+anchor)


def main():
    p=P/"main_elsevier.tex"
    s=orig(p)
    a=f"\\input{{{D}/revision_20261215/R09_integration/graphics400}}"
    s=once(s,a,f"\\input{{{WR}/float_layout}}\n"+a)
    for sec in ("04_results_discussion","05_conclusions"):
        s=guard(s,f"\\input{{{D}/sections/{sec}}}")
    write(p,s)
    p=P/"sections/03_materials_methods.tex"
    s=orig(p)
    for name, label in [("fig2_descriptor_feature","subsec:descriptor_feature"),
                        ("fig3_model_benchmark","subsec:surrogate_model")]:
        f=name[:4]
        old=f"figures/{f}/{name}"
        s=after_label(s,f"\\input{{{old}}}",label)
        s=once(s,old,f"{WR}/{f}")
        write(Q/(f+".tex"),re.sub(r"(\\begin\{figure\*?\})\[[^\]]+\]",
             r"\1[!htbp]" if f=="fig2" else r"\1[!tp]",orig(Path("manuscript/latex/"+old+".tex"))))
    table=re.search(r"\\begin\{table\*\}\[t\].*?\\label\{tab:vc_reference_profiles\}.*?\\end\{table\*\}",s,re.S)[0]
    s=move(s,table,"以 $T_1$--$T_4$ 为目标")
    s=once(s,table,table.replace("[t]","[!tp]",1))
    write(p,s)
    p=P/"sections/04_results_discussion.tex"
    s=orig(p)
    paths={4:"figures/fig4/fig4_data_task_role",5:"figures/fig5/fig5",
           6:D+"/revision_20261215/R09_integration/fig6",7:D+"/revision_20261215/R09_integration/fig7",
           8:"figures/fig8/fig8",9:"figures/fig9/fig9"}
    for n, label in {4:"subsec:data_task_role",5:"subsec:surrogate_performance",7:"subsec:shap_descriptor_attribution",
                     8:"subsec:candidate_prioritization",9:"subsec:composition-transfer-phase-constitution"}.items():
        s=after_label(s,f"\\input{{{paths[n]}}}",label)
    for n,path in paths.items():
        s=once(s,path,f"{WR}/fig{n}")
        f=orig(Path("manuscript/latex/"+path+".tex"))
        f=re.sub(r"(\\begin\{figure\*?\})\[[^\]]+\]",r"\1[!htbp]" if n==5 else r"\1[!tp]",f)
        if n==4: f=f.replace("0.85\\textheight","0.78\\textheight")
        if n==7: f=f.replace("0.82\\textheight","0.77\\textheight")
        write(Q/f"fig{n}.tex",f)
    s=s.replace(r"\begin{figure*}[!t]",r"\begin{figure*}[!tp]").replace(r"0.77\textheight",r"0.74\textheight")
    for heading in ("SHAP analysis","Pareto fronts and candidate selection",
                    "Experimental validation and strength--ductility mechanisms"):
        s=guard(s,f"\\subsection{{{heading}}}")
    for text in ("D 作为延性优先候选", "与 D 相比，综合排序最高的候选 B",
                 "C 在 B 的名义成分基础上", "兼顾强化与延性的候选 A"):
        s=guard(s,text)
    write(p,s)


if __name__ == "__main__":
    main()
