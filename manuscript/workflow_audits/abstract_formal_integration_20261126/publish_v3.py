"""Install the checked PDF and make a scoped PR commit using a private index."""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from integrate_v3 import AUDIT, BASE, MAIN, PDF, ROOT, STYLE, V3, sha

BRANCH = "refs/heads/codex/abstract-formal-integration-20261126"
LOG = "manuscript/PROJECT_HANDOFF_LOG.md"
pdf = Path(sys.argv[1]).resolve()
pdf_sha = sha(pdf)
assert pdf_sha in (AUDIT / "ABSTRACT_V3_BUILD_CHECK.md").read_text(encoding="utf-8")

def install_pdf():
    formal = ROOT / PDF
    if sha(formal) != pdf_sha:
        with tempfile.TemporaryDirectory() as tmp:
            pending = Path(tmp) / formal.name
            shutil.copyfile(pdf, pending)
            os.replace(pending, formal)
    assert sha(formal) == pdf_sha
    print(f"Local formal PDF SHA-256: {pdf_sha}")


if "--install-only" in sys.argv:
    install_pdf()
    sys.exit(0)

with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / "index"))

    def git(*args, data=None):
        return subprocess.check_output(["git", "-c", "http.proxy=", "-c", "http.sslBackend=openssl", *args],
                                       input=data, cwd=ROOT, env=env).decode("utf-8")

    assert git("rev-parse", BRANCH).strip() == BASE
    git("read-tree", BASE)
    prefix = "manuscript/latex/"
    active = {prefix + line[8:] for line in pdf.with_suffix(".fls").read_text(encoding="utf-8").splitlines()
              if line.startswith("INPUT ./") and Path(line).suffix in {".tex", ".png", ".pdf", ".jpg", ".bib", ".cls", ".sty", ".bst"}}
    active = (active | {STYLE, prefix + "bib/references.bib"}) - {MAIN}
    for p in sorted(active):
        assert git("hash-object", "--path=" + p, p).strip() == git("rev-parse", f"{BASE}:{p}").strip(), p
    print(f"{len(active)} compiled protected inputs match the PR parent.", flush=True)
    marker = b"## 14. Recent action log"
    old_log = git("show", f"{BASE}:{LOG}").encode()
    assert old_log.count(marker) == 1
    end = old_log.index(b"\n", old_log.index(marker)) + 1
    note, = [line for line in (ROOT / LOG).read_bytes().splitlines()
             if line.startswith(b"- 2026-11-27: AUTHOR_REQUESTED_ABSTRACT_V3_INTEGRATED:")]
    log_oid = git("hash-object", "-w", "--stdin",
                  data=old_log[:end] + b"\n" + note + b"\n" + old_log[end:]).strip()
    git("update-index", "--add", "--cacheinfo", "100644", log_oid, LOG)
    audits = sorted(p.relative_to(ROOT).as_posix() for p in AUDIT.iterdir() if p.is_file()
                    and (p.name.startswith(("ABSTRACT_V3_", "main_abstract_v3_qa."))
                         or p.name in {"integrate_v3.py", "verify_v3_pdf.py", "publish_v3.py"}))
    git("add", "-f", "--", MAIN, V3, *audits)
    oid = git("hash-object", "-w", "--path=" + PDF, str(pdf)).strip()
    assert f"oid sha256:{pdf_sha}" in git("cat-file", "-p", oid)
    git("update-index", "--add", "--cacheinfo", "100644", oid, PDF)
    assert set(git("diff", "--cached", "--name-only", BASE).splitlines()) == {MAIN, V3, LOG, PDF, *audits}
    git("diff", "--cached", "--check", BASE, "--", MAIN, V3, LOG)

    if "--defer-local-install" not in sys.argv:
        install_pdf()
    tree = git("write-tree", "--missing-ok").strip()
    commit = git("commit-tree", tree, "-p", BASE, "-m", "manuscript: integrate author-approved Abstract V3").strip()
    git("update-ref", BRANCH, commit, BASE)
    print(f"QA PDF SHA-256: {pdf_sha}\nCommit: {commit}")
