"""Integrate and verify the exact V3 handoff without changing other TeX bytes."""
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

AUDIT = Path(__file__).resolve().parent
ROOT = AUDIT.parents[2]
BASE = "f3b53918fe73a242aa1ca48db9d122c662d78ecd"
SOURCE = "2495378253f66d187f8401cd9742b2131e9c399a"
BLOB = "a1b2962bba1c912f7e8a63cff3228234a61b09d2"
MAIN = "manuscript/latex/main_elsevier.tex"
STYLE = "manuscript/latex/styles/elsevier_frontmatter_layout.tex"
V3 = "manuscript/workflow_audits/abstract_writing_20261126/ABSTRACT_APPROVED_20261127_ZH_V3.md"
PDF = "manuscript/latex/main_elsevier.pdf"
BASE_PDF_SHA = "e012d5af14dec494d16e1deb1bed78e1dbf85087e933d3f361b3769d2972ce1b"
BASE_AUDIT = ROOT / "manuscript/workflow_audits/elsevier_frontmatter_layout_20261126"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def sha(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def normalize(data):
    return data.replace(b"\r\n", b"\n")


def parts(data):
    matches = list(re.finditer(rb"(?m)^([^%\r\n][^\r\n]*)(?=\r?\n\\end\{abstract\})", data))
    assert len(matches) == 1 and data[:matches[0].start()].count(rb"\begin{abstract}") == 1
    start, end = matches[0].span()
    return data[:start], data[start:end], data[end:]


def run(mode, qa):
    source_ref = f"{SOURCE}:{V3}"
    assert git("rev-parse", source_ref).decode().strip() == BLOB
    source = git("show", source_ref)
    approved = source.decode().split("\n## Abstract\n", 1)[1].strip()
    assert approved.count("。") == 7 and approved.endswith("。") and "\n" not in approved
    assert "micro PR-AUC为0.932" in approved and "macro" not in approved
    conversions = [
        ("R²", r"\(R^2\)"),
        ("Fe₂₂Co₂₁Ni₃₂Cr₁₆Al₄Ti₅", r"Fe\(_{22}\)Co\(_{21}\)Ni\(_{32}\)Cr\(_{16}\)Al\(_4\)Ti\(_5\)"),
        ("%", r"\%"),
    ]
    formatted = approved
    for plain, tex in conversions:
        formatted = formatted.replace(plain, tex)
    path = ROOT / MAIN
    original = path.read_bytes()
    before, text, after = parts(original)
    base = git("show", f"{BASE}:{MAIN}")
    if mode == "apply":
        assert normalize(original) == normalize(base), "Local main source differs from PR baseline"
        assert sha(ROOT / PDF) == BASE_PDF_SHA, "Local PDF differs from approved V2 baseline"
        qa.mkdir(parents=True, exist_ok=True)
        with (BASE_AUDIT / "PROTECTED_HASH_CHECK.csv").open(encoding="utf-8-sig") as handle:
            protected = {row["path"]: row["sha256_after"] for row in csv.DictReader(handle)}
        protected[STYLE] = sha(ROOT / STYLE)
        assert (ROOT / STYLE).read_bytes().replace(b"\r\n", b"\n") == normalize(git("show", f"{BASE}:{STYLE}"))
        assert all(sha(ROOT / p) == h for p, h in protected.items())
        with (qa / "protected_before.csv").open("w", encoding="utf-8", newline="") as handle:
            csv.writer(handle).writerows(sorted(protected.items()))
        assert not (ROOT / V3).exists() or (ROOT / V3).read_bytes() == source
        (ROOT / V3).write_bytes(source)
        (qa / "main_elsevier.before.tex").write_bytes(original)
        path.write_bytes(before + formatted.encode() + after)
    before2, text2, after2 = parts(path.read_bytes())
    orig_before, _, orig_after = parts((qa / "main_elsevier.before.tex").read_bytes())
    assert (before2, after2) == (orig_before, orig_after)
    restored = text2.decode()
    for plain, tex in reversed(conversions):
        restored = restored.replace(tex, plain)
    assert restored == approved
    assert (ROOT / V3).read_bytes() == source
    with (qa / "protected_before.csv").open(encoding="utf-8", newline="") as handle:
        checks = [(p, before, sha(ROOT / p)) for p, before in csv.reader(handle)]
    assert all(before == after for _, before, after in checks)
    with (AUDIT / "ABSTRACT_V3_PROTECTED_HASH_CHECK.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(("path", "sha256_before", "sha256_after", "status"))
        writer.writerows((*row, "MATCH") for row in checks)
    print(f"Exact approved V3 text, 7/7 sentences; all non-Abstract bytes identical; {len(checks)} protected hashes match.")


if __name__ == "__main__":
    run(sys.argv[1], Path(sys.argv[2]))
