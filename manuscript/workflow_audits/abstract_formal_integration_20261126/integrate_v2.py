"""Copy pinned handoff files and mechanically integrate the approved abstract."""
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
BASE = "02e19a9b1582cfe1bc2053ce5e7cbb157e7cb57d"
SOURCE = "eaffec33a6645e5aae0fd04c367f8d037ea175f8"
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
    spec = f"{SOURCE}:{STAGE}/ABSTRACT_APPROVED_20261126_ZH_V2.md"
    assert git("rev-parse", spec).decode().strip() == "39ed7e64ab43a8988b6b4bd8e803e56f666406ee"
    approved = git("show", spec).decode().split("## Abstract\n", 1)[1].strip()
    assert approved.count("。") == 10 and approved.endswith("。") and "\n" not in approved and "\\cite" not in approved
    substitutions = {
        "R²": r"\(R^2\)",
        "Fe₂₂Co₂₁Ni₃₂Cr₁₆Al₄Ti₅": r"Fe\(_{22}\)Co\(_{21}\)Ni\(_{32}\)Cr\(_{16}\)Al\(_4\)Ti\(_5\)",
        "%": r"\%",
    }
    formatted = approved
    for old, new in substitutions.items():
        formatted = formatted.replace(old, new)
    base = git("show", f"{BASE}:{TEX}").replace(b"\r\n", b"\n")
    placeholder = base.split(rb"\begin{abstract}", 1)[1].split(rb"\end{abstract}", 1)[0].strip().removeprefix(b"%% Text of abstract").strip()
    assert placeholder.startswith("激光熔覆".encode())
    assert base.count(placeholder) == 1
    expected = base.replace(placeholder, formatted.encode())
    copies = [spec.split(":", 1)[1]]
    paths = {}
    for p in copies:
        paths[p] = git("show", f"{SOURCE}:{p}")
        assert mode != "apply" or not (ROOT/p).exists() or (ROOT/p).read_bytes() == paths[p], p
    latex = "manuscript/latex/"
    active = {latex+"main_elsevier.tex", latex+"bib/references.bib"}
    recorder = ROOT/latex/"main_elsevier.fls"
    for line in (recorder.read_text(errors="replace").splitlines() if recorder.exists() else []):
        if line.startswith("INPUT ./") and Path(line).suffix in {".tex", ".png", ".pdf", ".cls", ".sty", ".bst"}:
            active.add(latex+line[8:])
    active.remove(TEX)
    prior = OUT.parent / "abstract_formal_integration_20261126/PROTECTED_HASH_CHECK.csv"
    with prior.open(encoding="utf-8-sig") as stream:
        protected = sorted(active | {r["path"] for r in csv.DictReader(stream) if r["path"] != TEX}
                           | {"README.md", "manuscript/README.md"}
                           | {p.relative_to(ROOT).as_posix()
                              for name in ("abstract-writing", "conclusions-writing", "s45-composition-mechanism")
                              for p in (ROOT/f"local_skills/hea-v7-{name}").rglob("*") if p.is_file()})
    if mode == "apply":
        for p in active:
            assert git("hash-object", "--path="+p, p).strip() == git("rev-parse", f"{BASE}:{p}").strip(), p
        actual = (ROOT/TEX).read_bytes()
        assert actual.replace(b"\r\n", b"\n") == base
        rows("ABSTRACT_V2_PROTECTED_BEFORE.csv", [("path", "sha256"), *((p,sha(p)) for p in protected)])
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
    with (OUT/"ABSTRACT_V2_PROTECTED_BEFORE.csv").open(encoding="utf-8") as stream:
        checks = [(r["path"],r["sha256"],sha(r["path"])) for r in csv.DictReader(stream)]
    assert all(before == after for _, before, after in checks)
    rows("ABSTRACT_V2_PROTECTED_HASH_CHECK.csv", [("path","sha256_before","sha256_after","status"),
                                     *((p,b,a,"MATCH") for p,b,a in checks)])
    print(f"Abstract 10/10; exact verbal parity; V2 exact import; {len(checks)} protected hashes matched")

if __name__ == "__main__":
    main(sys.argv[1])
