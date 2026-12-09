"""Integrate the hash-pinned Word paragraphs; preserve non-4.5 bytes."""
import csv
import hashlib
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET
from zipfile import ZipFile

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
BASE = "d021a9dd002388cbf724c25de74d1f5224414bcd"
LATEX = ROOT / "manuscript/latex"
RES = LATEX / "sections/04_results_discussion.tex"
BIB = LATEX / "bib/references.bib"
DOCX = LATEX / "mechanism.docx"
DOC_HASH = "c138d43076b7972ea6a3f8217e073a3f18d69f31ea723a204a19dc0f6c70cb4c"
WANG = r"""@article{Wang2018_Hierarchical316L,
  author = {Wang, Y. Morris and Voisin, Thomas and McKeown, Joseph T. and Ye, Jianchao
    and Calta, Nicholas P. and Li, Zan and Zeng, Zhi and Zhang, Yin and Chen, Wen
    and Roehling, Tien Tran and Ott, Ryan T. and Santala, Melissa K. and Depond, Philip J.
    and Matthews, Manyalibo J. and Hamza, Alex V. and Zhu, Ting},
  title = {Additively manufactured hierarchical stainless steels with high strength and ductility},
  journal = {Nature Materials},
  year = {2018},
  volume = {17},
  pages = {63--71},
  doi = {10.1038/nmat5021}
}"""
LABELS = {9: "fig:validation_evidence_heatmap"}
LABELS.update({i: f"fig:alloy_{a}_microstructure_fracture_eds" for i, a in enumerate("dbca", 10)})
KEYS = r"\\cite\{([^}]+)\}"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def table(name, header, rows):
    with (OUT / name).open("w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([header, *rows])


def exact(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


def main():
    assert sha(DOCX) == DOC_HASH
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    with ZipFile(DOCX) as z:
        document = ET.fromstring(z.read("word/document.xml"))
    assert not any(document.findall(f".//w:{n}", ns) for n in ("vertAlign", "ins", "del", "tbl"))
    paragraphs = ["".join(t.text or "" for t in p.findall(".//w:t", ns)).strip()
                  for p in document.findall("w:body/w:p", ns)]
    title, *source = [p for p in paragraphs if p]
    assert title == "4.5 Experimental validation and strength–ductility mechanisms"
    groups = ["overview"] * 7 + ["D"] * 9 + ["B"] * 9 + ["C"] * 11 + ["A"] * 9
    source_keys = re.findall(KEYS, "\n".join(source))
    assert len(source) == 45 and len(source_keys) == 29 and len(set(source_keys)) == 25
    scientific = source.copy()
    scientific[27] = exact(
        source[27],
        r"凝固末期液相含量的演化。~\cite{PartiallyMeltedPowder2023_DED}",
        "凝固末期液相含量的演化。在相同的激光熔覆工艺条件下，当粉末颗粒吸收的热量及其在高温熔池中的停留时间不足以使颗粒完全熔化时，"
        r"残留的固态组织能够为后续凝固提供异质形核位置，并参与新生枝晶与原有柱状枝晶之间的竞争生长~\cite{PartiallyMeltedPowder2023_DED}。",
    )
    scientific[33] = exact(
        source[33], "拉应力的增加能够加速塑性变形过程中的微孔扩展",
        "较高的应力三轴度能够促进塑性变形过程中的微孔扩展",
    )
    assert "63.52 MPa" in scientific[32]
    assert re.findall(KEYS, "\n".join(scientific)) == source_keys

    data = RES.read_bytes()
    bib = BIB.read_bytes()
    for path, raw in [(RES, data), (BIB, bib)]:
        name = path.relative_to(ROOT).as_posix()
        assert git("hash-object", f"--path={name}", name).strip() == git("rev-parse", f"{BASE}:{name}").strip()
    eol = "\r\n" if b"\r\n" in data else "\n"
    old = data.decode("utf-8").replace("\r\n", "\n")
    head, section = old.split(r"\subsection{Experimental validation and strength--ductility mechanisms}" + "\n")
    head += r"\subsection{Experimental validation and strength--ductility mechanisms}" + "\n"
    label = section.splitlines()[0]
    assert label == r"\label{subsec:composition-transfer-phase-constitution}"
    assert not re.search(r"(?m)^\\(?:subsection|section)\{", section)
    figs = re.findall(r"(?ms)^\\begin\{figure\*\}.*?^\\end\{figure\*\}", section)
    assert len(figs) == 4
    img_paths = re.findall(r"\\includegraphics\[[^\]]+\]\{([^}]+)\}", "\n".join(figs))
    assert len(img_paths) == 4 and all((LATEX / p).is_file() for p in img_paths)
    assert all(rf"\label{{{LABELS[i]}}}" in fig for i, fig in zip(range(10, 14), figs))
    fig9, = re.findall(r"(?m)^\\input\{figures/fig9/[^}]+\}", section)

    def typeset(p):
        substitutions = []
        def sub(pattern, mapping):
            nonlocal p
            def record(m):
                result = mapping(m)
                substitutions.append((m[0], result))
                return result
            p = re.sub(pattern, record, p)
        sub(r"Fig\. (9|10|11|12|13)\b", lambda m: rf"Fig.~\ref{{{LABELS[int(m[1])]}}}")
        low = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
        def chem(m):
            return r"\hspace{0pt}".join(f"{x}\\(_{{{n.translate(low)}}}\\)"
                       for x, n in re.findall(r"([A-Z][a-z]?)([₀-₉]+)", m[0]))
        sub(r"(?:[A-Z][a-z]?[₀-₉]+){2,}", chem)
        sub(r"Ti₀\.₁", lambda _: r"Ti\(_{0.1}\)")
        sub(r"T[₁-₅]", lambda m: rf"\(T_{m[0][1].translate(low)}\)")
        sub(r"\b(?:HV|Rp)0\.2\b", lambda m: m[0][:-3] + r"\(_{0.2}\)")
        sub(r"(?<!\\)%|±|μm|µm|m³|×|δ|σ|(?<=\d)–(?=\d)|(?<=\d)−(?=\d)|(?<= )>(?= )",
            lambda m: {"%": r"\%", "±": r"\(\pm\)", "μm": r"\(\mu\)m", "µm": r"\(\mu\)m",
                       "m³": r"m\(^3\)", "×": r"\(\times\)", "δ": r"\(\delta\)",
                       "σ": r"\(\sigma\)", "–": "--", "−": r"\(-\)", ">": r"\(>\)"}[m[0]])
        # Repeat substitutions of the same exact pair are reversed once.
        restored = p
        for before, after in reversed(list(dict.fromkeys(substitutions))):
            restored = restored.replace(after, before)
        assert restored.replace("µm", "μm") == original.replace("µm", "μm"), original
        return p

    converted = []
    for original in scientific:
        converted.append(typeset(original))
    assert re.findall(KEYS, "\n".join(converted)) == source_keys
    assert not re.search(r"Fig\. \d+|(?<!\\)%", "\n".join(converted))
    pattern = r"(?m)^@\w+\{\s*([^,\s]+)"
    bib_text = bib.decode("utf-8")
    base_keys = re.findall(pattern, bib_text)
    assert len(base_keys) == len(set(base_keys)) == 145
    assert set(source_keys) - set(base_keys) == {"Wang2018_Hierarchical316L"}
    assert "10.1038/nmat5021" not in bib_text.lower()
    assert r"\label{fig:validation_evidence_heatmap}" in (LATEX / "figures/fig9/fig9.tex").read_text(encoding="utf-8")
    # Insert each figure shortly after the start of its discussion.
    inserts = {1: fig9, 9: figs[0], 18: figs[1], 27: figs[2], 38: figs[3]}
    content = "\n\n".join(p + ("\n\n" + inserts[i] if i in inserts else "")
                          for i, p in enumerate(converted, 1))
    result = head + label + "\n\n" + content + "\n"
    assert result.startswith(head + label) and "TODO(S4.5" not in result
    protected_csv = OUT.with_name("s4_5_c_formal_integration_20261209") / "PROTECTED_HASH_CHECK.csv"
    with protected_csv.open(newline="", encoding="utf-8") as f:
        protected = {ROOT / row["path"] for row in csv.DictReader(f)} | {DOCX}
    before = {p: sha(p) for p in protected}
    RES.write_bytes(result.replace("\n", eol).encode())
    BIB.write_bytes(bib + b"\n\n" + WANG.encode() + b"\n")
    assert all(sha(p) == digest for p, digest in before.items())
    rows = []
    for i, (group, p, t) in enumerate(zip(groups, source, converted), 1):
        marker = f"P{i:02}"
        line = result[:result.index(t)].count("\n") + 1
        rows.append((marker, group, p, line, t, ";".join(re.findall(KEYS, p)),
                     "preserved", "preserved except authorized correction" if i in (28, 34) else "preserved",
                     i in (28, 34), "pass"))
    table("PARAGRAPH_ALIGNMENT.csv", ("id", "group", "word_paragraph", "tex_line", "tex_paragraph",
          "keys", "numerical_parity", "meaning", "authorized_science_edit", "status"), rows)
    table("PROTECTED_HASH_CHECK.csv", ("path", "before", "after"),
          [(p.relative_to(ROOT).as_posix(), d, sha(p)) for p, d in sorted(before.items())])
    print(f"45 paragraphs, {len(source_keys)} citations, {len(set(source_keys))} keys, {len(before)} hashes")


if __name__ == "__main__":
    main()
