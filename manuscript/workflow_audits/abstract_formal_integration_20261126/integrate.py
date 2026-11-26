"""Copy pinned handoff files and mechanically integrate the approved abstract."""
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
BASE = "7179ae9fa61236004e87ce29e100e86e1c87eeff"
SOURCE = "06b89a0027d0fada90bd06f9ae274d553a1498da"
STAGE = "manuscript/workflow_audits/abstract_writing_20261126"
SKILL = "local_skills/hea-v7-abstract-writing"
TEX = "manuscript/latex/main_elsevier.tex"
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
    spec = f"{SOURCE}:{STAGE}/ABSTRACT_APPROVED_20261126_ZH.md"
    assert git("rev-parse", spec).decode().strip() == "aee05efdcc0b2b2bd93e9fcd17f6ad49082f02a9"
    approved = git("show", spec).decode().split("## Abstract\n", 1)[1].strip()
    assert "\n" not in approved and "\\cite" not in approved
    substitutions = {
        "R²": r"\(R^2\)",
        "Fe₂₂Co₂₁Ni₃₂Cr₁₆Al₄Ti₅": r"Fe\(_{22}\)Co\(_{21}\)Ni\(_{32}\)Cr\(_{16}\)Al\(_4\)Ti\(_5\)",
        "%": r"\%",
    }
    formatted = approved
    for old, new in substitutions.items():
        formatted = formatted.replace(old, new)
    base = git("show", f"{BASE}:{TEX}").replace(b"\r\n", b"\n")
    placeholder = rb"\placeholder{Abstract will be drafted after all core sections are complete.}"
    assert base.count(placeholder) == 1
    expected = base.replace(placeholder, formatted.encode())
    copies = git("ls-tree", "-r", "--name-only", SOURCE, "--", SKILL, STAGE).decode().splitlines()
    assert len(copies) == 8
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
    prior = OUT.parent / "conclusions_formal_integration_20261126/PROTECTED_HASH_CHECK.csv"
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
    body = actual.decode().split(r"\begin{abstract}", 1)[1].split(r"\end{abstract}", 1)[0].removeprefix("\n%% Text of abstract\n").strip()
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
    print(f"Abstract 1/1; exact verbal parity; 8 exact imports; {len(checks)} protected hashes matched")

if __name__ == "__main__":
    main(sys.argv[1])
