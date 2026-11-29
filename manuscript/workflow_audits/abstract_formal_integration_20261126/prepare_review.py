"""Stage only the Abstract delta in a temporary Git index."""
import os
import subprocess
import tempfile
from pathlib import Path

from integrate import BASE, OUT, ROOT, SKILL, SOURCE, STAGE, TEX

BRANCH = "refs/heads/codex/abstract-formal-integration-20261126"

def prepare():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp)/"index"))
        def git(*args, data=None):
            return subprocess.check_output(["git", *args], cwd=ROOT, env=env, input=data)
        def stage(p, b):
            oid = git("hash-object", "-w", "--stdin", data=b).decode().strip()
            git("update-index", "--add", "--cacheinfo", "100644", oid, p)
        git("read-tree", BASE)
        copied = git("ls-tree", "-r", "--name-only", SOURCE, "--", SKILL, STAGE).decode().splitlines()
        for p in copied:
            stage(p, (ROOT/p).read_bytes())
        docs = ["README.md", "manuscript/README.md", "manuscript/PROJECT_HANDOFF_LOG.md"]
        for p in docs[:2]:
            local = (ROOT/p).read_bytes().replace(b"\r\n", b"\n")
            start = local.index(b"## Abstract writing skill")
            end = local.find(b"\n## ", start + 1)
            section = (local[start:] if end < 0 else local[start:end]).rstrip()
            base = git("show", f"{BASE}:{p}")
            stage(p, base + (b"\n" if base.endswith(b"\n") else b"\n\n") + section + b"\n")
        p = docs[2]
        base = git("show", f"{BASE}:{p}")
        marker = b"## 14. Recent action log"
        assert base.count(marker) == 1
        end = base.index(b"\n", base.index(marker))+1
        note, = [x for x in (ROOT/p).read_bytes().splitlines()
                 if x.startswith(b"- 2026-11-26: AUTHOR_APPROVED_CURRENT_STAGE_INTEGRATED: Backfilled the approved Chinese Abstract")]
        stage(p, base[:end]+b"\n"+note+b"\n"+base[end:])
        other = [TEX, "manuscript/latex/main_elsevier.pdf"]
        audit = sorted(p.relative_to(ROOT).as_posix() for p in OUT.iterdir() if p.is_file())
        git("add", "-f", "--", *other, *audit)
        actual = set(git("diff", "--cached", "--name-only", BASE).decode().splitlines())
        assert actual == set(other+audit+copied+docs)
        git("diff", "--cached", "--check", BASE, "--", *docs, TEX)
        tree = git("write-tree", "--missing-ok").decode().strip()
        sha = git("commit-tree", tree, "-p", BASE, "-m", "manuscript: integrate approved Abstract and register writing skill").decode().strip()
        git("update-ref", BRANCH, sha, "0"*40)
        print(sha)

if __name__ == "__main__":
    prepare()
