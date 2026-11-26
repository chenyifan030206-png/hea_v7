"""Commit the approved Abstract V2 delta without touching the working index."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from integrate_v2 import BASE, OUT, ROOT, STAGE, TEX

BRANCH = "refs/heads/codex/abstract-formal-integration-20261126"
LOG = "manuscript/PROJECT_HANDOFF_LOG.md"

def prepare(pdf):
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp)/"index"))
        def git(*args, data=None):
            return subprocess.check_output(["git", *args], cwd=ROOT, env=env, input=data)
        assert git("rev-parse", BRANCH).decode().strip() == BASE
        git("read-tree", BASE)
        base_log = git("show", f"{BASE}:{LOG}")
        marker = b"## 14. Recent action log"
        assert base_log.count(marker) == 1
        end = base_log.index(b"\n", base_log.index(marker)) + 1
        note, = [x for x in (ROOT/LOG).read_bytes().splitlines()
                 if x.startswith(b"- 2026-11-26: AUTHOR_APPROVED_ABSTRACT_V2_INTEGRATED:")]
        oid = git("hash-object", "-w", "--stdin",
                  data=base_log[:end]+b"\n"+note+b"\n"+base_log[end:]).decode().strip()
        git("update-index", "--add", "--cacheinfo", "100644", oid, LOG)
        stage = [TEX, "manuscript/latex/main_elsevier.pdf", STAGE+"/ABSTRACT_APPROVED_20261126_ZH_V2.md"]
        audit = sorted(p.relative_to(ROOT).as_posix() for p in OUT.iterdir() if p.is_file()
                       and (p.name.startswith(("ABSTRACT_V2_", "main_abstract_v2_qa."))
                            or p.name in {"integrate_v2.py", "prepare_review_v2.py"}))
        git("add", "-f", "--", stage[0], stage[2], *audit)
        pdf_oid = git("hash-object", "-w", "--path="+stage[1], str(pdf)).decode().strip()
        git("update-index", "--add", "--cacheinfo", "100644", pdf_oid, stage[1])
        assert set(git("diff", "--cached", "--name-only", BASE).decode().splitlines()) == set(stage+audit+[LOG])
        git("diff", "--cached", "--check", BASE, "--", TEX, LOG)
        tree = git("write-tree", "--missing-ok").decode().strip()
        sha = git("commit-tree", tree, "-p", BASE, "-m", "manuscript: replace Abstract with author-approved V2").decode().strip()
        git("update-ref", BRANCH, sha, BASE)
        print(sha)

if __name__ == "__main__":
    prepare(Path(sys.argv[1]))
