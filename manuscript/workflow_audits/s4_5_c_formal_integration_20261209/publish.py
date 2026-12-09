"""Create the C-only stacked commit without touching the author's Git index."""

import os
from pathlib import Path
import subprocess
import tempfile

from integrate import AUDIT, BASE, BIB, INPUT, RESULTS, ROOT, SKILLS, SKILL_FILES, blob


BRANCH = "refs/heads/codex/s45-c-approved-integration-20261209"
LOG = Path("manuscript/PROJECT_HANDOFF_LOG.md")


def main():
    with tempfile.TemporaryDirectory() as folder:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(folder) / "index"))

        def git(*args, data=None):
            return subprocess.check_output(["git", *args], cwd=ROOT, env=env, input=data)

        git("read-tree", BASE)
        files = {RESULTS, BIB, *(SKILLS / s for s in SKILL_FILES)}
        files.update(
            path.relative_to(ROOT)
            for path in INPUT.iterdir()
            if path.name in {"README.md", "C_APPROVED_ZH.md", "C_NEW_REFERENCES.bib"}
        )
        files.update(
            path.relative_to(ROOT)
            for path in AUDIT.iterdir()
            if path.is_file() and path.suffix in {".md", ".csv", ".py", ".log"}
        )
        git("add", "-f", "--", *sorted(p.as_posix() for p in files))
        base_log = blob(BASE, LOG)
        marker = b"## 14. Recent action log"
        assert base_log.count(marker) == 1
        offset = base_log.index(b"\n", base_log.index(marker)) + 1
        eol = b"\r\n" if base_log[offset - 2:offset] == b"\r\n" else b"\n"
        note, = (
            line for line in (ROOT / LOG).read_bytes().splitlines()
            if line.startswith(b"- 2026-12-09: S4.5 C AUTHOR_TEXT_INTEGRATED")
        )
        assert note not in base_log
        if base_log[offset:].startswith(eol):
            offset += len(eol)
        oid = git("hash-object", "-w", "--stdin", data=base_log[:offset] + note + eol * 2
                  + base_log[offset:]).decode().strip()
        git("update-index", "--cacheinfo", "100644", oid, LOG.as_posix())
        actual = set(git("diff", "--cached", "--name-only", BASE).decode().splitlines())
        assert actual == {p.as_posix() for p in files | {LOG}}, actual
        git("diff", "--cached", "--check", BASE, "--", RESULTS.as_posix(), BIB.as_posix(), LOG.as_posix())
        tree = git("write-tree", "--missing-ok").decode().strip()
        commit = git("commit-tree", tree, "-p", BASE, "-m",
                     "manuscript: integrate author-approved Alloy C and fix formula wrapping").decode().strip()
        git("update-ref", BRANCH, commit, "0" * 40)
        print(commit)


if __name__ == "__main__":
    main()
