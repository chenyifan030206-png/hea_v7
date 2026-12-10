"""Append only approved scientific blocks to the standalone SI."""
from pathlib import Path
import re

from integrate_dbca import D, HAND, OUT, MAIN, OLD, formatted


def parts(name):
    s = (HAND / name).read_text(encoding="utf-8")
    return re.split(r"(?m)^## ", s)[1:]


def caption_and_rows(block):
    lines = block.strip().splitlines()
    assert len(lines) >= 3 and all(x.startswith("|") for x in lines)
    return [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in [lines[0], *lines[2:]]]


def table(caption, label, vals, fmt):
    # Table cells contain author handoff values; use the shared typography map.
    body = [r"\begin{table}[!htbp]", r"\centering", rf"\caption{{{caption}}}",
            rf"\label{{{label}}}", r"\small", rf"\begin{{tabular}}{{{fmt}}}", r"\toprule"]
    for i, line in enumerate(vals):
        body.append(" & ".join(formatted(c) for c in line) + r" \\")
        if i == 0:
            body.append(r"\midrule")
    body.extend([r"\bottomrule",r"\end{tabular}",r"\end{table}"])
    return "\n".join(body)


def convert(block):
    s = block.replace(r"\_", "_")
    # Word/Markdown forced-break markers following equation lines.
    s = re.sub(r"(?m)(?<!\\)\\$", "", s)
    s = re.sub(r",\\mathrm\{d\}", r"\\,\\mathrm{d}", s) if s.startswith(r"\begin{equation}") else s
    return formatted(s, "main-")


def body(section):
    return section.split("\n\n", 1)[1].strip().split("\n\n")


def main():
    main_sections = parts("SI_ADDENDUM.md")
    a, b, c, d = map(body, main_sections[:4])
    assert main_sections[0].startswith("S1.3") and main_sections[3].startswith("S3.6")
    # Turn the already-confirmed scientific paragraphs and tables into TeX.
    s1 = [r"\subsection{Additional statistics of dataset distributions}", *map(convert,a)]
    assert b[1].startswith("|") and b[4].startswith("|")
    s26 = [r"\subsection{Feature optimization and out-of-fold performance}",
           table("Feature optimization results for the six prediction tasks.", "tab:si_fig5_features",
                 caption_and_rows(b[1]), "lrrrrr"), convert(b[2]),
           table("Classification metrics of the selected mechanical-property surrogate models.", "tab:si_oof_mech",
                 caption_and_rows(b[4]), "lrrrrr"),
           convert(b[5].split("正式表号")[0])]
    s27 = [r"\subsection{SHAP calculation and descriptor attribution}"]
    for p in c:
        if p.startswith("|"):
            s27.append(table("Representative descriptors for the SHAP dependence analysis.",
                             "tab:si_shap_dependence", caption_and_rows(p),
                             r"lp{0.18\linewidth}p{0.17\linewidth}p{0.17\linewidth}p{0.17\linewidth}"))
        elif p.startswith(("Table S.", "现有补充图路径", "建议图注")):
            continue
        else:
            s27.append(convert(p))
    img = "figures/Sl/s4_3_phase_labelwise_shap/20260616/phase_risk_labelwise_shap_top10.png"
    assert (OLD / img).is_file()
    s27.append(rf"""\begin{{figure}}[!htbp]
\centering
\includegraphics[width=\linewidth,height=0.80\textheight,keepaspectratio]{{{img}}}
\caption{{Label-wise SHAP feature importance for the nine phase labels in the phase-risk surrogate model. The ten leading descriptors for each phase label are ranked according to their mean absolute SHAP values.}}
\label{{fig:si_phase_shap}}
\end{{figure}}""")
    s36 = [r"\subsection{Composition-space representation}", *map(convert,d)]

    g = parts("SI_S4_G_D_ADDENDUM.md")
    bc = parts("SI_S4_BCA_ADDENDUM.md")
    assert g[0].startswith("**S4.1") and bc[0].startswith("S4.3")
    sep = lambda p: next(x for x in p if x.startswith("|"))
    gd = caption_and_rows(sep(body(g[0])))
    comparison = caption_and_rows(sep(body(bc[1])))
    # S4.4 overlaps stress increment, peak strain, and energy. Keep unique rows.
    gd.extend(row for row in comparison[1:] if row[0].startswith(("Relative stress", "Stress increment between")))
    gd[0][0] = "Property"
    bca3 = body(bc[0])
    eds, desc = [caption_and_rows(x) for x in bca3 if x.startswith("|")]
    # Column headings and existing values come from the approved addendum.
    s4 = [r"\section{Supplementary experimental results and analysis}",r"\label{sec:si_experiment}",
          r"\subsection{Summary of mechanical properties}",
          table("Mechanical properties and tensile-response parameters of alloys A--D.",
                "tab:si_mechanical_combined", gd, r"p{0.53\linewidth}rrrr"),
          r"\subsection{Calculation of tensile-response parameters}"]
    s4.extend(convert(p) for p in body(g[1]) if not p.startswith(("这样，","需要注意")))
    s4.extend([r"\subsection{Elemental composition and derived material descriptors}",
          table("Measured elemental compositions and composition-derived descriptors.",
                "tab:si_actual_eds", eds, r"p{0.48\linewidth}rrr"),
          convert(next(p for p in bca3 if p.startswith("C暂不"))),
          table("Nominal composition descriptors for alloys B and C.",
                "tab:si_bc_descriptors", desc, "lrr"),
          r"\subsection{Comparative tensile-response analysis}"])
    s4.extend(convert(p) for p in body(bc[1]) if not p.startswith(("Table S.", "|", "该表集成时")))
    s4.append(r"四组合金的力学性能及派生参数汇总于 Table~\ref{tab:si_mechanical_combined}。")
    p = D / "supplementary_information.tex"
    s = p.read_text(encoding="utf-8")
    def insert(anchor, blocks):
        nonlocal s
        assert s.count(anchor) == 1, anchor
        s = s.replace(anchor, "\n\n".join(blocks) + "\n\n" + anchor)
    insert(r"\section{Descriptor construction and surrogate modelling}", s1)
    insert(r"\section{Multi-objective composition screening}", s26+s27)
    insert(r"\section*{Supplementary data files}", s36+s4)
    insert(r"\begin{document}", [r"\usepackage{xr}",
           rf"\externaldocument[main-]{{drafts/{D.name}/build/{OUT.name}/{MAIN}}}"])
    p.write_text(s, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
