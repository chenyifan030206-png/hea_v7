"""Install local PDF and publish only the title/caption review delta."""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from integrate import BASE, FIG_PATHS, LATEX, OUT, ROOT, SKILL, hashpath

pdf = Path(sys.argv[1])
assert hashpath(pdf) == "806bf6c5a4db8229f0838885e09ed48bd7cdf9b4c059147ded9349fb81311cb9"
branch = "refs/heads/codex/title-heading-caption-integration-20261201"

def install():
    formal = LATEX / "main_elsevier.pdf"
    with tempfile.TemporaryDirectory(dir=LATEX) as tmp:
        candidate = Path(tmp) / formal.name
        shutil.copyfile(pdf, candidate)
        os.replace(candidate, formal)
    assert hashpath(formal) == hashpath(pdf)
    print("Local formal PDF updated.")

if "--install" in sys.argv:
    install()
    sys.exit(0)

with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / "index"))
    def git(*args, data=None):
        return subprocess.check_output(["git", *args], cwd=ROOT, env=env, input=data)

    git("read-tree", BASE)
    special = {p: (OUT / ("." + p.replace("/", "-") + ".pr")).read_bytes().replace(b"\r\n", b"\n")
               for p in ("README.md", "manuscript/README.md")}
    log = "manuscript/PROJECT_HANDOFF_LOG.md"
    old = git("show", f"{BASE}:{log}")
    marker = b"## 14. Recent action log"
    assert old.count(marker) == 1
    point = old.index(b"\n", old.index(marker))+1
    note, = [s for s in (ROOT / log).read_bytes().splitlines()
             if s.startswith(b"- 2026-12-01: AUTHOR_APPROVED_TITLE_HEADING_CAPTION_INTEGRATION.")]
    special[log] = old[:point] + b"\n" + note + b"\n" + old[point:]
    for p, content in special.items():
        oid = git("hash-object", "-w", "--stdin", data=content).decode().strip()
        git("update-index", "--add", "--cacheinfo", "100644", oid, p)
    prefix = "manuscript/latex/"
    tex = {prefix + p for p in ["main_elsevier.tex", "sections/02_collaborative_screening_framework.tex",
                               "sections/03_materials_methods.tex", "sections/04_results_discussion.tex",
                               *("figures/" + p + ".tex" for p in FIG_PATHS)]}
    plans = {prefix + "planning/" + p for p in ("final_figure_table_plan_vc_mainline.md",
             "final_manuscript_framework_vc_mainline.md", "final_section_title_map_vc_mainline.md")}
    skill = {SKILL + "/SKILL.md", SKILL + "/references/manuscript_proposals.md"}
    audits = {p.relative_to(ROOT).as_posix() for p in OUT.iterdir()
              if p.is_file() and not p.name.startswith(".") and p.name != "PDF_CONTACT_SHEET.png"}
    git("add", "-f", "--", *sorted(tex | plans | skill | audits))
    changed = set(git("diff", "--cached", "--name-only", BASE).decode().splitlines())
    assert changed == tex | plans | skill | audits | set(special)
    for line in git("diff", "--cached", "--unified=0", BASE, "--", *sorted(tex)).splitlines():
        if line.startswith((b"+", b"-")) and not line.startswith((b"+++", b"---")):
            assert line[1:].lstrip(b"\xef\xbb\xbf \t").startswith(
                (b"\\title{", b"\\section{", b"\\subsection{", b"\\caption{")), line
    try:
        git("diff", "--cached", "--check", BASE, "--", *sorted(tex | plans | skill | set(special)))
    except subprocess.CalledProcessError as error:
        print(error.output.decode("utf-8", errors="replace"))
        raise
    tree = git("write-tree", "--missing-ok").decode().strip()
    sha = git("commit-tree", tree, "-p", BASE, "-m", "manuscript: integrate approved title, headings and figure captions").decode().strip()
    git("update-ref", branch, sha, "0"*40)
    print(sha)
