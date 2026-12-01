"""Create the scoped review commit without changing the checked-out branch/index."""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from integrate import BASE, FIG, LATEX, OUT, PAIRS, ROOT, digest

BRANCH = "refs/heads/codex/s02-fig1-author-approved-integration-20261201"
PDF = "manuscript/latex/main_elsevier.pdf"
LOG = "manuscript/PROJECT_HANDOFF_LOG.md"
pdf = Path(sys.argv[1])


def install():
    dst = ROOT / PDF
    with tempfile.TemporaryDirectory(dir=LATEX) as temp:
        candidate = Path(temp) / dst.name
        shutil.copyfile(pdf, candidate)
        os.replace(candidate, dst)
    assert digest(dst) == digest(pdf)


if "--install-only" in sys.argv:
    install()
    sys.exit(0)

with tempfile.TemporaryDirectory() as temp:
    env = dict(os.environ, GIT_INDEX_FILE=str(Path(temp) / "index"))

    def git(*args, data=None):
        return subprocess.check_output(["git", "-c", "http.proxy=", "-c", "http.sslBackend=openssl", *args],
                                       cwd=ROOT, env=env, input=data)

    tex = {(LATEX / p).relative_to(ROOT).as_posix() for p, _ in PAIRS}
    active = {"manuscript/latex/" + line[8:] for line in pdf.with_suffix(".fls").read_text(encoding="utf-8").splitlines()
              if line.startswith("INPUT ./") and Path(line).suffix in {".tex", ".bib", ".png", ".pdf", ".jpg", ".sty", ".cls", ".bst"}}
    active |= {"manuscript/latex/main_elsevier.tex", "manuscript/latex/bib/references.bib"}
    mismatch = [p for p in sorted(active - tex - {FIG})
                if git("hash-object", "--path=" + p, p).strip() != git("rev-parse", f"{BASE}:{p}").strip()]
    if mismatch:
        print("Baseline mismatches:", *mismatch, sep="\n", flush=True)
        assert "--source-only" in sys.argv
    print(f"{len(active - tex - {FIG})} compiled dependencies match reviewed parent.", flush=True)
    git("read-tree", BASE)
    old = git("show", f"{BASE}:{LOG}")
    marker = b"## 14. Recent action log"
    assert old.count(marker) == 1
    end = old.index(b"\n", old.index(marker)) + 1
    note, = [line for line in (ROOT / LOG).read_bytes().splitlines()
             if line.startswith(b"- 2026-12-01: AUTHOR_APPROVED_FORMAL_INTEGRATION: Section 2")]
    log_oid = git("hash-object", "-w", "--stdin", data=old[:end] + b"\n" + note + b"\n" + old[end:]).decode().strip()
    git("update-index", "--add", "--cacheinfo", "100644", log_oid, LOG)
    audits = {p.relative_to(ROOT).as_posix() for p in OUT.iterdir() if p.is_file()}
    git("add", "-f", "--", FIG, *sorted(tex | audits))
    outputs = set()
    if not mismatch:
        oid = git("hash-object", "-w", "--path=" + PDF, str(pdf)).decode().strip()
        assert f"oid sha256:{digest(pdf)}".encode() in git("cat-file", "-p", oid)
        git("update-index", "--add", "--cacheinfo", "100644", oid, PDF)
        outputs.add(PDF)
    changed = set(git("diff", "--cached", "--name-only", BASE).decode().splitlines())
    assert changed == tex | audits | {FIG, LOG} | outputs
    git("diff", "--cached", "--check", BASE, "--", *sorted(tex), LOG)
    tree = git("write-tree", "--missing-ok").decode().strip()
    commit = git("commit-tree", tree, "-p", BASE, "-m", "manuscript: integrate approved Section 2 and Figure 1").decode().strip()
    git("update-ref", BRANCH, commit, "0"*40)
    print(commit)
