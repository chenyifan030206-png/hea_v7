"""Create only the V4 and audit diff on the approved parent in a private index."""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from integrate import BASE, MAIN, OUT, ROOT, apply


def main():
    log = "manuscript/PROJECT_HANDOFF_LOG.md"
    ref = "refs/heads/codex/abstract-v4-author-final-20261209"
    with TemporaryDirectory() as d:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(d) / "index"))

        def git(*args, data=None):
            return subprocess.check_output(["git", *args], cwd=ROOT, env=env, input=data)

        norm = lambda b: b.replace(b"\r\n", b"\n")
        author = (OUT / "ABSTRACT_V4_APPROVED_ZH.md").read_text(encoding="utf-8").split("\n\n", 1)[1].strip()
        expected = apply(git("cat-file", "blob", f"{BASE}:{MAIN}"), author)
        assert norm((ROOT / MAIN).read_bytes()) == norm(expected)
        git("read-tree", BASE)
        files = {MAIN} | {p.relative_to(ROOT).as_posix() for p in OUT.iterdir()
                          if p.is_file() and p.suffix in (".md", ".csv", ".py", ".log")}
        git("add", "-f", "--", *sorted(files))
        old = git("cat-file", "blob", f"{BASE}:{log}")
        marker = b"## 14. Recent action log"
        assert old.count(marker) == 1
        offset = old.index(b"\n", old.index(marker)) + 1
        eol = b"\r\n" if old[offset - 2:offset] == b"\r\n" else b"\n"
        if old[offset:].startswith(eol):
            offset += len(eol)
        note, = (line for line in (ROOT / log).read_bytes().splitlines()
                 if line.startswith(b"- 2026-12-09: AUTHOR_APPROVED_ABSTRACT_V4_INTEGRATED"))
        oid = git("hash-object", "-w", "--stdin",
                  data=old[:offset] + note + eol * 2 + old[offset:]).decode().strip()
        git("update-index", "--cacheinfo", "100644", oid, log)
        assert set(git("diff", "--cached", "--name-only", BASE).decode().splitlines()) == files | {log}
        git("diff", "--cached", "--check", BASE, "--", *(p for p in files | {log} if not p.endswith(".log")))
        tree = git("write-tree", "--missing-ok").decode().strip()
        commit = git("commit-tree", tree, "-p", BASE, "-m", "manuscript: integrate author-approved Abstract V4").decode().strip()
        git("update-ref", ref, commit, "0" * 40)
        print(commit)


if __name__ == "__main__":
    main()
