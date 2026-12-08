"""Install the verified local PDF and fast-forward the existing review branch."""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from integrate import BIB, INTRO, LATEX, OUT, RESULTS, ROOT, sha

BASE = "de2fee6b653a8f1d300d8493cd0469b32258c2a2"
BRANCH = "refs/heads/codex/title-heading-caption-integration-20261201"
temp = Path(sys.argv[1])
pdf = temp / "main_miao_qa.pdf"
assert sha(pdf) == "1555cde3ea94fe3d11e63b77099145f2a0c52719477c8451740a9af8803e51f3"

if "--install" in sys.argv:
    with tempfile.TemporaryDirectory(dir=LATEX) as tmp:
        pending = Path(tmp) / pdf.name
        shutil.copyfile(pdf, pending)
        os.replace(pending, LATEX / "main_elsevier.pdf")
    assert sha(LATEX / "main_elsevier.pdf") == sha(pdf)
    print("Local formal PDF verified.")
    sys.exit(0)

with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / "index"))
    def git(*a, data=None):
        return subprocess.check_output(["git", *a], cwd=ROOT, env=env, input=data)
    assert git("rev-parse", BRANCH).decode().strip() == BASE
    sources = {p.relative_to(ROOT).as_posix() for p in (INTRO,RESULTS,BIB)}
    for path in sources:
        before = temp / (Path(path).name + ".before")
        assert before.read_bytes().replace(b"\r\n",b"\n") == git("show", f"{BASE}:{path}").replace(b"\r\n",b"\n"), path
    git("read-tree", BASE)
    log = "manuscript/PROJECT_HANDOFF_LOG.md"
    old = git("show", f"{BASE}:{log}")
    marker = b"## 14. Recent action log"
    assert old.count(marker)==1
    pos = old.index(b"\n",old.index(marker))+1
    line, = [v for v in (ROOT/log).read_bytes().splitlines()
             if v.startswith(b"- 2026-12-02: MIAO_LITERATURE_INTEGRATED_REVIEW_REQUIRED.")]
    oid = git("hash-object","-w","--stdin",data=old[:pos]+b"\n"+line+b"\n"+old[pos:]).decode().strip()
    git("update-index","--cacheinfo","100644",oid,log)
    audits = {p.relative_to(ROOT).as_posix() for p in OUT.iterdir() if p.is_file()}
    git("add","-f","--",*sorted(sources|audits))
    assert set(git("diff","--cached","--name-only",BASE).decode().splitlines()) == sources | audits | {log}
    try:
        git("diff","--cached","--check",BASE,"--",*sorted(sources|{log}))
    except subprocess.CalledProcessError as exc:
        print(exc.output.decode(errors="replace"))
        raise
    tree = git("write-tree","--missing-ok").decode().strip()
    commit = git("commit-tree",tree,"-p",BASE,"-m","manuscript: integrate six author-approved literature sources").decode().strip()
    git("update-ref",BRANCH,commit,BASE)
    print(commit)
