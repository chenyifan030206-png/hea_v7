"""Apply the approved P1 Word sections to the independent LaTeX copy."""
import csv
from hashlib import sha256
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile
import xml.etree.ElementTree as ET

D = Path(__file__).resolve().parent
L = D.parents[1]
R = L.parents[1]
WORD = L / "\u4f18\u5316.docx"
FILES = (D / "sections")
H = "7dee4d05c30db952679df6ebaf89174300e7ea9a092954a808b867b94e45e28a"


def digest(p):
    with p.open("rb") as f:
        return __import__("hashlib").file_digest(f, "sha256").hexdigest()


def rows(name, header, data):
    with (D / name).open("w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([header, *data])


def protected():
    paths = [L / p for p in ("main_elsevier.tex", "main_elsevier.pdf", "bib/references.bib")]
    paths += sorted((L / "sections").glob("*.tex"))
    paths += sorted(p for p in (L / "figures").rglob("*") if p.is_file())
    paths += sorted((L / "styles").glob("*.tex"))
    paths += [WORD, R / "reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv",
              R / "reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_scores.csv"]
    return {p.relative_to(R).as_posix(): (p.stat().st_size, p.stat().st_mtime_ns, digest(p)) for p in paths}


def verify():
    with (D / "P1_PROTECTED_ARTIFACTS_CHECK.csv").open(encoding="utf-8", newline="") as f:
        old = {r["path"]: r["sha256_before"] for r in csv.DictReader(f)}
    after = protected()
    assert set(after) == set(old)
    assert all(x[2] == old[p] for p, x in after.items())
    rows("P1_PROTECTED_ARTIFACTS_CHECK.csv", ("path", "size", "mtime_ns", "sha256_before", "sha256_after"),
         [(p, *after[p][:2], h, after[p][2]) for p, h in old.items()])
    print(len(old), "protected hashes unchanged")


def main():
    assert digest(WORD) == H
    with ZipFile(WORD) as z:
        tree = ET.fromstring(z.read("word/document.xml"))
    paragraphs = ["".join(t.text or "" for t in p.findall(".//{*}t")).strip()
                  for p in tree.findall("{*}body/{*}p")]
    paragraphs = [p for p in paragraphs if p]
    assert len(paragraphs) == 15
    before = protected()
    rows("P1_PROTECTED_ARTIFACTS_CHECK.csv", ("path", "size", "mtime_ns", "sha256_before", "sha256_after"),
         [(p, *entry, "") for p, entry in before.items()])
    s = subprocess.check_output(["git", "status", "--porcelain=v1", "-z"], cwd=R)
    (D / "build" / "p1_worktree_status_before.txt").write_bytes(s.replace(b"\x00", b"\n"))
    mapping = [
        ("Fig. 1", r"Fig.~\ref{fig:framework}"), ("Fig. 2", r"Fig.~\ref{fig:descriptor_feature}"),
        ("Table 1", r"Table~\ref{tab:task_releases}"),
        ("4.4节候选成分表", r"第~\ref{subsec:candidate_prioritization}~节候选成分表（表~\ref{tab:validation_compositions}）"),
        *[(f"T{c}", rf"$T_{i}$") for i, c in enumerate("₁₂₃₄₅", 1)],
        ("L1₂", r"L1$_2$"), ("HV₀.₂", r"HV$_{0.2}$"), ("Rp₀.₂", r"$R_{p0.2}$"),
        ("Fe–Co–Ni–Cr–Al–Ti", "Fe--Co--Ni--Cr--Al--Ti"), ("Ω", r"$\Omega$"),
        ("200 × 200 × 5 mm", r"$200\times200\times5$~mm"), ("Cu Kα", r"Cu K$\alpha$"),
        ("2θ", r"$2\theta$"), ("10°–90°", r"$10^\circ$--$90^\circ$"), ("0.01945°", r"$0.01945^\circ$"),
        ("0.2%", r"0.2\%"),
    ]
    pars = []
    for text in paragraphs:
        t = text
        for old, new in mapping:
            t = t.replace(old, new)
        r = t
        for old, new in reversed(mapping):
            r = r.replace(new, old)
        assert r == text
        pars.append(t)
    rows("P1_WORD_PARITY.csv", ("id", "word", "latex", "reversed_match"),
         [(i, p, t, "yes") for i, (p, t) in enumerate(zip(paragraphs, pars), 1)])

    two = FILES / "02_collaborative_screening_framework.tex"
    old2 = two.read_text(encoding="utf-8")
    methods = FILES / "03_materials_methods.tex"
    old3 = methods.read_text(encoding="utf-8")
    sections = re.split(r"(?m)(?=^\\subsection\{)", old3)
    assert len(sections) == 6
    def intro(text):
        return "\n".join(text.splitlines()[:2]) + "\n\n"
    def wrapper(text):
        return re.search(r"(?m)^\\input\{figures/[^}]+\}", text)[0]
    def nums(text, count):
        return [list(map(str.strip, line[:-2].split("&"))) for line in text.splitlines()
                if line.endswith(r"\\") and line.count("&") == count]
    oldtask = nums(sections[1], 4)[1:]
    oldmodel = nums(re.search(r"(?ms)^\\begin\{table\*\}.*?^\\end\{table\*\}", sections[3])[0], 4)[1:]
    assert len(oldtask) == len(oldmodel) == 6
    table_rows = []
    for a, b in zip(oldtask, oldmodel):
        assert a[0] == b[0] and a[1] == b[2]
        model, par = b[4].split(",", 1)
        table_rows.append(" & ".join((a[0], a[1], a[2], b[3], model, par.strip())) + r" \\")
    tbl = r"""\begin{table*}[!t]
\centering
\caption{Task releases and selected surrogate model configurations.}
\label{tab:task_releases}
\small
\setlength{\tabcolsep}{4pt}
\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}lrp{0.19\textwidth}rp{0.17\textwidth}p{0.25\textwidth}@{}}
\toprule
Task & Records & Target definition & Selected features & Selected model & Key parameters \\
\midrule
""" + "\n".join(table_rows) + r"""
\bottomrule
\end{tabular*}
\end{table*}"""
    next2 = intro(old2) + pars[0] + "\n\n" + wrapper(old2) + "\n\n" + pars[1] + "\n"
    s31 = intro(sections[1]) + "\n\n".join(pars[2:4] + [tbl]) + "\n\n"
    s32 = intro(sections[2]) + "\n\n".join([pars[4], wrapper(sections[2]), *pars[5:10],
        r"六项任务的 Spearman 相关性组图见 Supplementary Fig.~\ref{si-fig:si_spearman}。"]) + "\n\n"
    # Previous condensed approvals are not available: retain the baseline prose.
    s33 = re.sub(r"(?ms)^\\begin\{table\*\}.*?^\\end\{table\*\}\s*", "", sections[3])
    s33 = s33.replace(r"\ref{tab:frozen_surrogate_models}", r"\ref{tab:task_releases}")
    s33 = s33.rstrip() + "\n\n常规评价公式及模型配置亦见 Supplementary Information S2。\n\n"
    s34 = sections[4]
    s34 = s34.replace("按照新的加权响应与式~\\eqref{eq:vc_penalty} 的固定惩罚项计算扰动评分", r"按照新的加权响应与固定惩罚项 $P_i^{\mathrm{sens}}=0.12C_i+p_{\mathrm{AD},i}+0.10I_{\mathrm{gate},i}$ 计算扰动评分")
    s34 = s34.replace(r"T_{k,i}-P_i,", r"T_{k,i}-P_i^{\mathrm{sens}},")
    assert r"T_{k,i}-P_i^{\mathrm{sens}}" in s34
    s34 = s34.replace("计算相兼容性得分。", r"计算相兼容性得分，其中 $q_{\mathrm{phase}}=0.45p_{\mathrm{B2}}+0.35p_{\mathrm{Laves}}+0.20p_\sigma$。", 1)
    s34 = s34.replace("其他未分类状态赋值为 0.40。", r"其他未分类状态赋值为 0.40。$T_5$ 采用冻结候选记录的上游适用域状态，未针对 316L 重新计算。", 1)
    s34 = s34.rstrip() + "\n\n候选空间、剖面与排序细节见 Supplementary Information S3，代表性候选综合排序的定义见 S3.5。\n\n"
    s35 = intro(sections[5]) + "\n\n".join(pars[10:]) + "\n"
    next3 = sections[0] + s31 + s32 + s33 + s34 + s35
    main_file = D / "main_elsevier.tex"
    main = main_file.read_text(encoding="utf-8")
    front = r"""\author[inst1,inst2]{Xiaojin Miao\corref{cor1}}
\ead{miaoxiaojin126@126.com}
\affiliation[inst1]{organization={School of Mechanical Engineering, Jiangnan University},
  addressline={No.1800, Lihu Avenue},city={Wuxi City},state={Jiangsu},postcode={214122},country={PR China}}
\affiliation[inst2]{organization={Jiangsu Key Laboratory of Advanced Food Manufacturing Equipment and Technology (Jiangnan University)},
  country={PR China}}
\cortext[cor1]{Corresponding author at: School of Mechanical Engineering, Jiangnan University,
  No.1800, Lihu Avenue, Wuxi City, Jiangsu, 214122, PR China.}

"""
    newmain, n = re.subn(r"(?ms)^\\author\[inst1\]\{Author placeholder\}.*?(?=^%% Abstract)", lambda m: front, main)
    assert n == 1
    newmain = newmain.replace(r"\begin{document}", r"""\usepackage{xr}
\externaldocument[si-]{drafts/condensed_20261209/build/review_p1_20261210/HEA_v7_Supplementary_Information_P1_20261210}
\begin{document}""", 1)
    for path, data in ((two, next2), (methods, next3), (main_file, newmain)):
        path.write_text(data, encoding="utf-8", newline="\n")
    measurements = [("2", old2, next2), *zip(("3.1","3.2","3.3","3.4","3.5"), sections[1:], (s31,s32,s33,s34,s35))]
    rows("P1_WORD_COUNT_COMPARISON.csv", ("scope","before_han_in_source","after_han_in_source"),
        [(k, len(re.findall(r"[\u3400-\u9fff]",a)), len(re.findall(r"[\u3400-\u9fff]",b))) for k,a,b in measurements])
    for name, expected_count in (("Data_S1_element_properties.csv",55),("Data_S2_selected_features.csv",652),
                                 ("Data_S4_fig3_benchmark.csv",45),("Data_S5_validation_ranking.csv",4)):
        with (D / "supplementary_data" / name).open(encoding="utf-8-sig",newline="") as f:
            assert len(list(csv.DictReader(f))) == expected_count, name
    verify()


if __name__ == "__main__":
    import sys
    verify() if "--verify" in sys.argv else main()
