"""Stage only the author integration on a separate index and branch."""
import os
from pathlib import Path
import subprocess
import tempfile

from integrate import BASE, BIB, OUT, RES, ROOT, git


REF = "refs/heads/codex/s45-dbca-author-final-20261209"
LOG = "manuscript/PROJECT_HANDOFF_LOG.md"


def main():
    with tempfile.TemporaryDirectory() as temp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(temp) / "index"))

        def stage(*args, data=None):
            return subprocess.check_output(["git", *args], cwd=ROOT, env=env, input=data)

        stage("read-tree", BASE)
        files = {p.relative_to(ROOT).as_posix() for p in [RES, BIB, *(
            f for f in OUT.iterdir() if f.is_file() and f.suffix in {".md", ".csv", ".log", ".py"}
        )]}
        stage("add", "-f", "--", *sorted(files))
        original = git("cat-file", "blob", f"{BASE}:{LOG}")
        marker = b"## 14. Recent action log"
        assert original.count(marker) == 1
        offset = original.index(b"\n", original.index(marker)) + 1
        eol = b"\r\n" if original[offset - 2:offset] == b"\r\n" else b"\n"
        if original[offset:].startswith(eol):
            offset += len(eol)
        note, = (l for l in (ROOT / LOG).read_bytes().splitlines()
                 if l.startswith(b"- 2026-12-09: S4.5 DBCA author-final"))
        oid = stage("hash-object", "-w", "--stdin",
                    data=original[:offset] + note + eol * 2 + original[offset:]).decode().strip()
        stage("update-index", "--cacheinfo", "100644", oid, LOG)
        changed = set(stage("diff", "--cached", "--name-only", BASE).decode().splitlines())
        assert changed == files | {LOG}, changed
        stage("diff", "--cached", "--check", BASE, "--", *(p for p in changed if not p.endswith(".log")))
        tree = stage("write-tree", "--missing-ok").decode().strip()
        commit = stage("commit-tree", tree, "-p", BASE, "-m",
                       "manuscript: integrate author-final Section 4.5 mechanisms").decode().strip()
        stage("update-ref", REF, commit, "0" * 40)
        print(commit)


if __name__ == "__main__":
    main()
