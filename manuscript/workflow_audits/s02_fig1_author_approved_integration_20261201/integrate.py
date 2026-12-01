"""Extract the two approved TeX blocks and verify the only source changes."""
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
LATEX = ROOT / "manuscript/latex"
BASE = "15b6bae04ac95c8ba6a272c75f63bd3080f2b9b0"
FIG = "manuscript/latex/figures/fig1/fig1.png"
PAIRS = [
    ("sections/02_collaborative_screening_framework.tex", "AUTHOR_APPROVED_SECTION02.tex"),
    ("figures/fig1/fig1_framework.tex", "AUTHOR_APPROVED_FIG1_CAPTION.tex"),
]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def digest(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def protected():
    old = OUT.parent / "abstract_formal_integration_20261126/ABSTRACT_V3_PROTECTED_HASH_CHECK.csv"
    excluded = {(LATEX / p).relative_to(ROOT).as_posix() for p, _ in PAIRS}
    with old.open(encoding="utf-8-sig") as handle:
        paths = {r["path"] for r in csv.DictReader(handle)}
    paths.update({FIG, "manuscript/latex/main_elsevier.tex"})
    return {p: digest(ROOT / p) for p in sorted(paths-excluded)}


def run(mode, temp, attachment=None):
    if mode == "apply":
        approved = re.findall(r"```latex\n(.*?)```", attachment.read_text(encoding="utf-8-sig"), re.S)
        assert len(approved) == 2 and len(approved[0].strip().split("\n\n")) == 7
        assert approved[1].count(r"\label{fig:framework}") == 1
        temp.mkdir(parents=True, exist_ok=True)
        with (temp / "before.csv").open("w", encoding="utf-8", newline="") as handle:
            csv.writer(handle).writerows(protected().items())
        for (path, audit), block in zip(PAIRS, approved):
            (temp / audit).write_bytes((LATEX / path).read_bytes())
            (OUT / audit).write_bytes(block.encode())
            (LATEX / path).write_bytes(block.encode())
        old = git("show", f"{BASE}:{FIG}")
        print("Previous reviewed Fig. 1 SHA-256:", hashlib.sha256(old).hexdigest())
        print("Current Fig. 1 SHA-256:", digest(ROOT / FIG))
        with Image.open(ROOT / FIG) as im:
            print("PNG size, DPI, aspect, bytes:", im.size, im.info.get("dpi"),
                  im.width/im.height, (ROOT / FIG).stat().st_size)
            im.thumbnail((1900, 1900))
            im.save(temp / "fig1_inspection.png")
    for path, audit in PAIRS:
        assert (LATEX / path).read_bytes() == (OUT / audit).read_bytes(), path
    with (temp / "before.csv").open(encoding="utf-8", newline="") as handle:
        before = dict(csv.reader(handle))
    after = protected()
    assert before == after
    with (OUT / "PROTECTED_HASHES.csv").open("w", encoding="utf-8", newline="") as handle:
        csv.writer(handle).writerows([("path", "sha256_before", "sha256_after"), *((p,h,after[p]) for p,h in before.items())])
    print(f"Both approved TeX blocks exact; {len(before)} input hashes unchanged.")


if __name__ == "__main__":
    run(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]) if len(sys.argv) > 3 else None)
