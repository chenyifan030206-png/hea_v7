"""Stage only B scope on an isolated index; omit unapproved raster/PDF assets."""
import os
import subprocess
import tempfile
from pathlib import Path
from integrate import BASE, BIB, HANDOFF, OUT, RES, ROOT, SKILL, blob, git

temp=Path(__import__("sys").argv[1])
branch="refs/heads/codex/s45-b-approved-integration-20261208"
log="manuscript/PROJECT_HANDOFF_LOG.md"
with tempfile.TemporaryDirectory() as td:
    env=dict(os.environ,GIT_INDEX_FILE=str(Path(td)/"index"))
    def stage(*args,data=None):
        return subprocess.check_output(["git",*args],cwd=ROOT,env=env,input=data)
    norm=lambda z:z.replace(b"\r\n",b"\n")
    src=[p.relative_to(ROOT).as_posix() for p in (RES,BIB)]
    for p,n in zip(src,("results.before","references.before")):
        assert norm((temp/n).read_bytes())==norm(blob(BASE,p)),p
    stage("read-tree",BASE)
    allowed=set()
    for s in git("ls-tree","-r",HANDOFF,"--",SKILL).decode().splitlines():
        desc,path=s.split("\t")
        mode,_,oid=desc.split()
        assert norm((ROOT/path).read_bytes())==norm(blob(HANDOFF,path)),path
        stage("update-index","--add","--cacheinfo",mode,oid,path)
        allowed.add(path)
    data=blob(BASE,log)
    marker=b"## 14. Recent action log"
    assert data.count(marker)==1
    offset=data.index(b"\n",data.index(marker))+1
    note,=[line for line in (ROOT/log).read_bytes().splitlines()
           if line.startswith(b"- 2026-12-08: AUTHOR_TEXT_INTEGRATED / FIGURE_QA_PENDING.")]
    oid=stage("hash-object","-w","--stdin",data=data[:offset]+b"\n"+note+b"\n"+data[offset:]).decode().strip()
    stage("update-index","--cacheinfo","100644",oid,log)
    audits={p.relative_to(ROOT).as_posix() for p in OUT.iterdir() if p.is_file() and p.suffix not in {".pdf",".png"}}
    stage("add","-f","--",*sorted(set(src)|audits))
    assert set(stage("diff","--cached","--name-only",BASE).decode().splitlines())==set(src)|audits|allowed|{log}
    stage("diff","--cached","--check",BASE,"--",*src,log)
    tree=stage("write-tree","--missing-ok").decode().strip()
    commit=stage("commit-tree",tree,"-p",BASE,"-m","manuscript: integrate author-approved Alloy B mechanism").decode().strip()
    stage("update-ref",branch,commit,"0"*40)
    print(commit)
