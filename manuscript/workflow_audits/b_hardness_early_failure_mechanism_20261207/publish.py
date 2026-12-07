"""Commit only audited research and the pinned skill to a new branch."""
import os
import subprocess
import tempfile
from pathlib import Path
from research import BASE, OUT, ROOT, SKILL, git, verify

prefix="local_skills/hea-v7-s45-composition-mechanism"
branch="refs/heads/codex/b-hardness-early-failure-research-20261207"
log="manuscript/PROJECT_HANDOFF_LOG.md"
verify()
with tempfile.TemporaryDirectory() as tmp:
    env=dict(os.environ,GIT_INDEX_FILE=str(Path(tmp)/"index"))
    def stage(*args,data=None):
        return subprocess.check_output(["git",*args],cwd=ROOT,env=env,input=data)
    stage("read-tree",BASE)
    skill=set()
    for line in git("ls-tree","-r",SKILL,"--",prefix).decode().splitlines():
        meta,p=line.split("\t")
        mode,_,oid=meta.split()
        assert git("hash-object","--path="+p,p).decode().strip()==oid,p
        stage("update-index","--add","--cacheinfo",mode,oid,p)
        skill.add(p)
    assert len(skill)==6
    old=git("show",f"{BASE}:{log}")
    marker=b"## 14. Recent action log"
    assert old.count(marker)==1
    end=old.index(b"\n",old.index(marker))+1
    note,=[v for v in (ROOT/log).read_bytes().splitlines()
           if v.startswith(b"- 2026-12-07: PENDING_SPECIFIC_EVIDENCE. Alloy B research only")]
    oid=stage("hash-object","-w","--stdin",data=old[:end]+b"\n"+note+b"\n"+old[end:]).decode().strip()
    stage("update-index","--cacheinfo","100644",oid,log)
    audits={p.relative_to(ROOT).as_posix() for p in OUT.iterdir() if p.is_file()}
    stage("add","-f","--",*sorted(audits))
    assert set(stage("diff","--cached","--name-only",BASE).decode().splitlines())==audits|skill|{log}
    stage("diff","--cached","--check",BASE,"--",log)
    tree=stage("write-tree","--missing-ok").decode().strip()
    sha=stage("commit-tree",tree,"-p",BASE,"-m","research: audit Alloy B hardness and early tensile failure evidence").decode().strip()
    stage("update-ref",branch,sha,"0"*40)
    print(sha)
