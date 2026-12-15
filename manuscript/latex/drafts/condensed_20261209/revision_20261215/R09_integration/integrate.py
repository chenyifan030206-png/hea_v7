"""Assemble the pinned R09 manuscript in the isolated checkout only."""
import csv
import hashlib
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[6]
P = Path("manuscript/latex/drafts/condensed_20261209")
R = P / "revision_20261215"
Q = R / "R09_integration"
A = "ab23f76b7c3cb1ce0222afa01245522f671d06c9"
C = "050b7baab0bd62b624eec6a6cdf5443d97e6c2a0"
I = "dbe0d2de569372314154963e43c5b3a2b4df69d7"
D = "drafts/condensed_20261209"
T = D + "/revision_20261215/R09_integration"
B = D + "/build/review_400dpi_20261215"
manifest = []


def git(command, ref):
    return subprocess.check_output(["git", command, ref], cwd=ROOT)


def blob(ref, path):
    key = f"{ref}:{path.as_posix()}"
    b = git("show", key)
    manifest.append((ref, path.as_posix(), git("rev-parse", key).decode().strip(),
                     hashlib.sha256(b).hexdigest()))
    return b.decode("utf8")


def get(name, ref=A):
    return blob(ref, R / name)


def replace(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new)


def write(path, s):
    (ROOT / path).write_bytes(s.encode("utf8"))


def main():
    assert git("rev-parse", "HEAD").decode().strip() == A
    blob(I, Q / "CODEX_INTEGRATE_R01_R07_BUILD_400DPI.md")
    m = blob(A, P / "main_elsevier.tex")
    old = re.findall(r"\\begin\{abstract\}.*?\\end\{abstract\}", m, re.S)
    assert len(old) == 1
    m = replace(m, old[0], get("R01_abstract/APPROVED_ABSTRACT.tex").strip())
    m = replace(m, "\\input{" + D + "/sections/02_collaborative_screening_framework}\n", "")
    m = m.replace(D+"/build/review_v3_20261214/HEA_v7_condensed_SI_V3", B+"/HEA_v7_SI_400dpi")
    header = get("R02_section_structure/APPROVED_METHODS_HEADER.tex").strip()
    methods = "\n\n".join([header, get("R02_section_structure/APPROVED_FRAMEWORK.tex").strip(),
                            get("R03_methods/APPROVED_METHODS_BODY.tex").strip()]) + "\n"
    prefix = "R07_references/"
    res = get(prefix+"PROPOSED_RESULTS_DISCUSSION_R05_R07.tex", C)
    frozen = get("R06_discussion/APPROVED_SECTION_3_5.tex").strip()
    boundary = frozen.splitlines()[0]
    assert res[res.index(boundary):].strip() == frozen, "STOP: R06 mechanism text differs"
    old43 = get("R04_figures_6_7/APPROVED_SECTIONS_3_2_3_3.tex")
    import difflib
    start = res.index(r"\subsection{Model performance}")
    end = res.index(r"\subsection{Pareto fronts")
    write(Q / "R04_TO_R07.diff", "".join(difflib.unified_diff(old43.strip().splitlines(True),
          res[start:end].strip().splitlines(True), fromfile="R04", tofile="R07")))
    figures = "R04_figures_6_7/figure_wrappers/"
    for fig in ("fig6", "fig7"):
        res = replace(res, f"\\input{{figures/{fig}/{fig}}}", f"\\input{{{T}/{fig}}}")
        write(Q / (fig+".tex"), replace(get(figures+fig+".tex"),
              f"figures/{fig}/{fig}.png", f"{D}/assets_400dpi/source/{fig}.png"))
    for alloy in ("B", "C"):
        path = f"figures/sem/{alloy}/{alloy.lower()}combo.png"
        assert res.count(path) == 2
        res = res.replace("\\IfFileExists{"+path, "\\Rfileexists{"+path)
        res = res.replace(path, f"{D}/assets_400dpi/source/{alloy.lower()}combo.png")
    si = blob(A, P / "supplementary_information.tex").replace(
        D+"/build/review_v3_20261214/HEA_v7_condensed_review_V3", B+"/HEA_v7_review_400dpi")
    for name, anchor in [("S2_candidate_models", r"\subsection{Model-family sensitivity check}"),
                         ("S3_pareto_definition", r"\subsection{Weight perturbation and ranking stability}")]:
        si = replace(si, anchor, get("R03_methods/SI_additions/"+name+".tex").strip()+"\n\n"+anchor)
    shap = get(prefix+"PROPOSED_SI_SHAP_R07.tex", C).strip()
    shap = replace(shap, r"\input{figures/fig7/fig7_supplementary_original}",
                   f"\\input{{{T}/fig7_supplementary_original}}")
    f = get(figures+"fig7_supplementary_original.tex")
    f = replace(f, "figures/fig7/fig7_supplementary_original.png",
                D+"/revision_20261215/R04_figures_6_7/SI_figures/fig7_original.png")
    write(Q/"fig7_supplementary_original.tex",f)
    si = replace(si, r"\end{document}", "\n\n".join(
        [get("R03_methods/SI_additions/S4_mechanical_calculations.tex").strip(), shap,
         "\\bibliographystyle{elsarticle-num}\n\\bibliography{bib/references}", r"\end{document}"]))
    for name, value in [("main_elsevier.tex", m), ("supplementary_information.tex", si),
                        ("sections/03_materials_methods.tex", methods), ("sections/04_results_discussion.tex", res)]:
        if name in ("main_elsevier.tex", "supplementary_information.tex"):
            value = replace(value, "\n\\begin{document}\n", f"\n\\input{{{T}/graphics400}}\n\\begin{{document}}\n")
        write(P/name,value)
    with (ROOT/Q/"INPUT_MANIFEST.csv").open("w",newline="",encoding="utf8") as f:
        w = csv.writer(f)
        w.writerow(["commit","source","blob","sha256"])
        w.writerows(manifest)


if __name__ == "__main__":
    main()
