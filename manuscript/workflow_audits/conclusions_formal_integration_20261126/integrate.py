"""Copy pinned handoff files and mechanically integrate the approved conclusion."""
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
BASE = "475eae25bda66ccc3c1f435889cd3de455c6cfb9"
SOURCE = "79d5669bcd51044d0dada492c16919fad43b1e02"
STAGE = "manuscript/workflow_audits/conclusions_writing_20261126"
SKILL = "local_skills/hea-v7-conclusions-writing"
TEX = "manuscript/latex/sections/05_conclusions.tex"
STATUS = "AUTHOR_APPROVED_CURRENT_STAGE_INTEGRATED"
PENDING = "FINAL_REVIEW_PENDING_B_C"

def git(*args):
    return subprocess.check_output(["git", "-c", "http.sslBackend=openssl", *args], cwd=ROOT)

def sha(p):
    with (ROOT / p).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def rows(name, records):
    with (OUT / name).open("w", encoding="utf-8", newline="") as stream:
        csv.writer(stream).writerows(records)

def main(mode):
    spec = f"{SOURCE}:{STAGE}/CONCLUSIONS_REVIEW_DRAFT.md"
    assert git("rev-parse", spec).decode().strip() == "ae370372a0e1eb5f73fa9b294f88f5529fc859f5"
    approved = git("show", spec).decode().split("## 5. Conclusions\n", 1)[1].split("## 定稿前待补", 1)[0].strip()
    parts = approved.split("\n\n")
    assert len(parts) == 6
    assert all(p.startswith(f"（{i}）") for i, p in enumerate(parts[1:], 1))
    substitutions = {
        "R²": r"\(R^2\)", "T₁": r"\(T_1\)", "T₂": r"\(T_2\)", "T₃": r"\(T_3\)",
        "Fe₂₂Co₂₁Ni₃₂Cr₁₆Al₄Ti₅": r"Fe\(_{22}\)Co\(_{21}\)Ni\(_{32}\)Cr\(_{16}\)Al\(_4\)Ti\(_5\)",
        "%": r"\%", "±": r"\(\pm\)", "3.82–4.52": "3.82--4.52",
    }
    formatted = approved
    for old, new in substitutions.items():
        formatted = formatted.replace(old, new)
    base = git("show", f"{BASE}:{TEX}").replace(b"\r\n", b"\n")
    placeholder = rb"\placeholder{Draft after all evidence-bearing sections are complete.}"
    assert base.count(placeholder) == 1
    expected = base.replace(placeholder, formatted.encode())
    copies = git("ls-tree", "-r", "--name-only", SOURCE, "--", SKILL, STAGE).decode().splitlines()
    assert len(copies) == 6
    paths = {}
    for p in copies:
        paths[p] = git("show", f"{SOURCE}:{p}")
        assert mode != "apply" or not (ROOT/p).exists() or (ROOT/p).read_bytes() == paths[p], p
    latex = "manuscript/latex/"
    active = {latex+"main_elsevier.tex", latex+"bib/references.bib"}
    for line in (ROOT/latex/"main_elsevier.fls").read_text(errors="replace").splitlines():
        if line.startswith("INPUT ./") and Path(line).suffix in {".tex", ".png", ".pdf", ".cls", ".sty", ".bst"}:
            active.add(latex+line[8:])
    active.remove(TEX)
    prior = OUT.parent / "validation_role_formal_integration_20261126/PROTECTED_HASH_CHECK.csv"
    with prior.open(encoding="utf-8-sig") as stream:
        protected = sorted(active | {r["path"] for r in csv.DictReader(stream) if r["path"] != TEX})
    if mode == "apply":
        for p in active:
            assert git("hash-object", "--path="+p, p).strip() == git("rev-parse", f"{BASE}:{p}").strip(), p
        actual = (ROOT/TEX).read_bytes()
        assert actual.replace(b"\r\n", b"\n") == base
        rows("PROTECTED_BEFORE.csv", [("path", "sha256"), *((p,sha(p)) for p in protected)])
        for p, b in paths.items():
            (ROOT/p).parent.mkdir(parents=True, exist_ok=True)
            (ROOT/p).write_bytes(b)
        eol = b"\r\n" if b"\r\n" in actual else b"\n"
        (ROOT/TEX).write_bytes(actual.replace(placeholder, formatted.encode().replace(b"\n", eol)))
    actual = (ROOT/TEX).read_bytes().replace(b"\r\n", b"\n")
    assert actual == expected
    body = actual.decode().split(r"\label{sec:conclusions}", 1)[1].strip()
    for old, new in reversed(list(substitutions.items())):
        body = body.replace(new, old)
    assert body == approved
    for p, b in paths.items():
        assert (ROOT/p).read_bytes() == b, p
    with (OUT/"PROTECTED_BEFORE.csv").open(encoding="utf-8") as stream:
        checks = [(r["path"],r["sha256"],sha(r["path"])) for r in csv.DictReader(stream)]
    assert all(before == after for _, before, after in checks)
    rows("PROTECTED_HASH_CHECK.csv", [("path","sha256_before","sha256_after","status"),
                                     *((p,b,a,"MATCH") for p,b,a in checks)])
    print(f"Overview 1/1; conclusions 5/5; exact verbal parity; 6 exact imports; {len(checks)} protected hashes matched")

if __name__ == "__main__":
    main(sys.argv[1])
