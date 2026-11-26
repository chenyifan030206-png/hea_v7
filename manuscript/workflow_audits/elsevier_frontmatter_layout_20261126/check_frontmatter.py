"""Check approved text and protected inputs; generate the real-content smoke fixture."""
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
LATEX = ROOT / "manuscript/latex"
BASE = "65c6edf5f027cc094276bf11609f0a4aca343331"
MAIN = "manuscript/latex/main_elsevier.tex"
TMP = Path(sys.argv[2])


def digest(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def block(text, name):
    return re.search(r"\\begin\{" + name + r"\}.*?\\end\{" + name + r"\}", text, re.S)[0]


mode = sys.argv[1]
actual = (ROOT / MAIN).read_text(encoding="utf-8")
base = subprocess.check_output(["git", "show", f"{BASE}:{MAIN}"], cwd=ROOT).decode()
restored = actual.replace("\\input{styles/elsevier_frontmatter_layout}\n", "")
restored = restored.replace("\\ifdefined\\HEAEnableFrontmatterPrelims\n", "")
restored = restored.replace("\\end{highlights}\n\\fi\n", "\\end{highlights}\n")
keywords = r"高熵合金 \sep{} 机器学习 \sep{} 激光熔覆 \sep{} 多目标筛选 \sep{} 316L不锈钢"
assert actual.count(keywords) == 1
restored = restored.replace(keywords, r"high-entropy alloy \sep{} machine learning \sep{} laser cladding \sep{} multi-objective screening \sep{} 316L stainless steel")
assert restored == base.replace("\r\n", "\n")
body = block(actual, "abstract").splitlines()[2]
for old, new in [(r"\(R^2\)", "R²"), (r"Fe\(_{22}\)Co\(_{21}\)Ni\(_{32}\)Cr\(_{16}\)Al\(_4\)Ti\(_5\)", "Fe₂₂Co₂₁Ni₃₂Cr₁₆Al₄Ti₅"), (r"\%", "%")]:
    body = body.replace(old, new)
approved = (OUT.parent / "abstract_writing_20261126/ABSTRACT_APPROVED_20261126_ZH_V2.md").read_text(encoding="utf-8").split("## Abstract\n", 1)[1].strip()
assert approved == body and body.count("。") == 10

if mode == "prepare":
    TMP.mkdir(parents=True, exist_ok=True)
    prior = OUT.parent / "abstract_formal_integration_20261126/ABSTRACT_V2_PROTECTED_HASH_CHECK.csv"
    with prior.open(encoding="utf-8-sig") as handle:
        paths = {row["path"] for row in csv.DictReader(handle)}
    paths.update((p.relative_to(ROOT).as_posix() for p in (LATEX / "sections").glob("*.tex")))
    paths.difference_update({MAIN, "manuscript/latex/main_elsevier.pdf"})
    with (TMP / "before.csv").open("w", encoding="utf-8", newline="") as handle:
        csv.writer(handle).writerows((path, digest(ROOT / path)) for path in sorted(paths))
    fixture = actual.split(r"\journal", 1)[0] + r"""
\begin{document}
\begin{frontmatter}
\title{Title placeholder}
\author{Author placeholder}
""" + block(actual, "abstract") + "\n" + block(actual, "keyword") + r"""
\end{frontmatter}
\section{Introduction}
Two-column test.\par
\newpage
Right-column test.
\end{document}
"""
    for name, prefix in [("smoke_split", ""), ("smoke_native", "\\def\\HEAStandardFrontmatter{}\n")]:
        (TMP / (name + ".tex")).write_text(prefix + fixture, encoding="utf-8")
    print("Exact V2 parity and approved keyword order; recovery fixture ready.")
else:
    with (TMP / "before.csv").open(encoding="utf-8", newline="") as handle:
        rows = [(p, before, digest(ROOT / p)) for p, before in csv.reader(handle)]
    assert all(a == b for _, a, b in rows)
    with (OUT / "PROTECTED_HASH_CHECK.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["path", "sha256_before", "sha256_after", "status"])
        writer.writerows((*row, "MATCH") for row in rows)
    print(f"Abstract 10/10; 5/5 keywords; {len(rows)} protected hashes match.")
