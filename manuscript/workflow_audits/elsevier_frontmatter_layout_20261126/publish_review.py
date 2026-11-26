"""Use the approved PR parent and a private index, not the dirty working index."""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AUDIT = Path(__file__).resolve().parent
ROOT = AUDIT.parents[2]
BASE = "65c6edf5f027cc094276bf11609f0a4aca343331"
BRANCH = "refs/heads/codex/abstract-formal-integration-20261126"
PREFIX = "manuscript/latex/"
PDF = PREFIX + "main_elsevier.pdf"
MAIN = PREFIX + "main_elsevier.tex"
STYLE = PREFIX + "styles/elsevier_frontmatter_layout.tex"
LOG = "manuscript/PROJECT_HANDOFF_LOG.md"
RULES = "manuscript/latex_build_rules.md"
pdf = Path(sys.argv[1]).resolve()


def sha(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


with tempfile.TemporaryDirectory() as temp:
    env = dict(os.environ, GIT_INDEX_FILE=str(Path(temp) / "index"))

    def git(*args, data=None):
        return subprocess.check_output(["git", "-c", "http.sslBackend=openssl", *args],
                                       input=data, cwd=ROOT, env=env).decode("utf-8")

    assert git("rev-parse", BRANCH).strip() == BASE
    git("read-tree", BASE)
    active = {PREFIX + s[8:] for s in pdf.with_suffix(".fls").read_text(encoding="utf-8").splitlines()
              if s.startswith("INPUT ./") and Path(s).suffix in {".tex", ".png", ".pdf", ".jpg", ".bib", ".cls", ".sty", ".bst"}}
    active -= {MAIN, STYLE}
    active.add(PREFIX + "bib/references.bib")
    for p in sorted(active):
        assert git("hash-object", "--path=" + p, p).strip() == git("rev-parse", f"{BASE}:{p}").strip(), p
    print(f"{len(active)} compiled protected inputs match the PR parent.", flush=True)

    marker = b"## 14. Recent action log"
    old_log = git("show", f"{BASE}:{LOG}").encode()
    assert old_log.count(marker) == 1
    offset = old_log.index(b"\n", old_log.index(marker)) + 1
    note, = [line for line in (ROOT / LOG).read_bytes().splitlines()
             if line.startswith(b"- 2026-11-26: FRONTMATTER_LAYOUT_UPDATED:")]
    oid = git("hash-object", "-w", "--stdin",
              data=old_log[:offset] + b"\n" + note + b"\n" + old_log[offset:]).strip()
    git("update-index", "--add", "--cacheinfo", "100644", oid, LOG)
    audits = sorted(p.relative_to(ROOT).as_posix() for p in AUDIT.iterdir() if p.is_file())
    git("add", "-f", "--", MAIN, STYLE, RULES, *audits)
    doc_delta = git("diff", "--cached", "--numstat", BASE, "--", RULES).strip().split()
    assert len(doc_delta) == 3 and doc_delta[1] == "0", doc_delta
    pdf_sha = sha(pdf)
    oid = git("hash-object", "-w", "--path=" + PDF, str(pdf)).strip()
    assert f"oid sha256:{pdf_sha}" in git("cat-file", "-p", oid)
    git("update-index", "--add", "--cacheinfo", "100644", oid, PDF)
    names = git("diff", "--cached", "--name-only", BASE).splitlines()
    assert set(names) == {MAIN, STYLE, RULES, LOG, PDF, *audits}, names
    git("diff", "--cached", "--check", BASE, "--", MAIN, STYLE, RULES, LOG)

    formal = ROOT / PDF
    if sha(formal) != pdf_sha:
        pending = Path(temp) / formal.name
        shutil.copyfile(pdf, pending)
        os.replace(pending, formal)
    assert sha(formal) == pdf_sha
    tree = git("write-tree", "--missing-ok").strip()
    commit = git("commit-tree", tree, "-p", BASE, "-m", "manuscript: split Elsevier first-page abstract and keywords").strip()
    git("update-ref", BRANCH, commit, BASE)
    print(f"Local formal PDF SHA-256: {pdf_sha}\nCommit: {commit}")
