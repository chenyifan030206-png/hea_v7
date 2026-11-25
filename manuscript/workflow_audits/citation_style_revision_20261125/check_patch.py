"""Apply the pinned sentence patches and verify the exact manuscript delta."""
import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
BASE = "49f3fed26166d66001f93460cc894746036158f2"
SPEC = ("0d5762140035e5d75479c74d3b2661d7bc7f5f00:"
        "manuscript/workflow_audits/academic_terminology_citation_20261125/"
        "APPROVED_CITATION_PATCHES_20261125.json")
FILES = {"manuscript/latex/sections/03_materials_methods.tex",
         "manuscript/latex/sections/04_results_discussion.tex"}

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)

def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def normalized(b):
    return b.replace(b"\r\n", b"\n")

def rows(name, header, entries):
    with (OUT / name).open("w", encoding="utf-8", newline="") as stream:
        w = csv.writer(stream)
        w.writerow(header)
        w.writerows(entries)

def inputs():
    prefix = "manuscript/latex/"
    candidates = {prefix + "main_elsevier.tex", prefix + "bib/references.bib"}
    for line in (ROOT / prefix / "main_elsevier.fls").read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("INPUT ./") and Path(line).suffix in {".tex", ".png", ".pdf", ".cls", ".sty", ".bst"}:
            candidates.add(prefix + line[8:])
    prior = OUT.parent / "s45_a_formal_integration_20261125" / "PROTECTED_HASH_CHECK.csv"
    with prior.open(encoding="utf-8-sig") as stream:
        candidates.update(row["path"] for row in csv.DictReader(stream))
    return sorted(path for path in candidates - FILES if (ROOT / path).is_file())

def main(mode):
    assert git("rev-parse", SPEC).decode().strip() == "d1f41eb1b6b6b9d68371cc19750158cbe6b9d352"
    payload = json.loads(git("show", SPEC))
    patches = payload["patches"]
    assert payload["baseline_commit"] == BASE
    assert [p["id"] for p in patches] == [f"C{i:02}" for i in range(1, 8)]
    assert {p["path"] for p in patches} == FILES
    baselines = {p: normalized(git("show", f"{BASE}:{p}")) for p in FILES}
    expected = baselines.copy()
    raw = {p: (ROOT / p).read_bytes() for p in FILES}
    audit = []
    for p in patches:
        path = p["path"]
        old, new = (p[k].encode("utf-8") for k in ("old", "new"))
        assert baselines[path].count(old) == 1 and expected[path].count(old) == 1, p["id"]
        assert baselines[path][:baselines[path].index(old)].count(b"\n") + 1 == p["line"]
        assert raw[path].count(old) == 1 or mode == "verify", p["id"]
        expected[path] = expected[path].replace(old, new, 1)
        if mode == "apply":
            raw[path] = raw[path].replace(old, new, 1)
        audit.append((p["id"], path, p["line"], 1, 1, "exact match"))
    def keys(data):
        return Counter(k.strip() for group in re.findall(rb"\\cite\{([^}]+)\}", data) for k in group.split(b","))
    assert all(keys(baselines[p]) == keys(expected[p]) for p in FILES)
    results = next(p for p in FILES if p.endswith("04_results_discussion.tex"))
    anchor = "A 在四组实验合金中表现出最佳的综合强塑性匹配".encode()
    assert baselines[results].split(anchor)[1] == expected[results].split(anchor)[1]
    before = OUT / "PROTECTED_BEFORE.csv"
    if mode == "apply":
        assert not before.exists()
        for p in FILES:
            assert normalized((ROOT / p).read_bytes()) == baselines[p]
            assert normalized(raw[p]) == expected[p]
        rows(before.name, ["path", "sha256"], ((p, sha(ROOT / p)) for p in inputs()))
        for p in FILES:
            (ROOT / p).write_bytes(raw[p])
    for p in FILES:
        assert normalized((ROOT / p).read_bytes()) == expected[p]
    for p in patches:
        assert expected[p["path"]].count(p["new"].encode()) == 1
    rows("PATCH_EXECUTION_RECORD.csv", ["id", "path", "baseline_line", "old_in_baseline", "new_after", "status"], audit)
    with before.open(encoding="utf-8") as stream:
        checked = [(r["path"], r["sha256"], sha(ROOT / r["path"])) for r in csv.DictReader(stream)]
    assert all(b == a for _, b, a in checked)
    rows("PROTECTED_HASH_CHECK.csv", ["path", "sha256_before", "sha256_after", "status"],
         ((p, b, a, "MATCH") for p, b, a in checked))
    print(f"7 exact replacements; {len(checked)} protected hashes matched; citation-key multiplicities unchanged.")

if __name__ == "__main__":
    main(sys.argv[1])
