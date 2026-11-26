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
BASE = "7aa24e5c41e1bc3d89275ef155e0b2880c7f78e6"
SPEC = ("f00a63db5817152d9a31eaef89560bb4746ff43b:"
        "manuscript/workflow_audits/validation_role_harmonization_20261126/"
        "ROLE_WORDING_PATCHES.json")
FILES = {"manuscript/latex/sections/04_results_discussion.tex"}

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

def inputs(active_only=False):
    prefix = "manuscript/latex/"
    candidates = {prefix + "main_elsevier.tex", prefix + "bib/references.bib"}
    for line in (ROOT / prefix / "main_elsevier.fls").read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("INPUT ./") and Path(line).suffix in {".tex", ".png", ".pdf", ".cls", ".sty", ".bst"}:
            candidates.add(prefix + line[8:])
    if active_only:
        return sorted(candidates - FILES)
    prior = OUT.parent / "s45_a_formal_integration_20261125" / "PROTECTED_HASH_CHECK.csv"
    with prior.open(encoding="utf-8-sig") as stream:
        candidates.update(row["path"] for row in csv.DictReader(stream))
    return sorted(path for path in candidates - FILES if (ROOT / path).is_file())

def main(mode):
    assert git("rev-parse", SPEC).decode().strip() == "0835dfb8b3805dfce9fa5de355c3636098a1b36e"
    payload = json.loads(git("show", SPEC))
    patches = payload["patches"]
    assert payload["baseline_commit"] == BASE
    assert [p["id"] for p in patches] == [f"R{i:02}" for i in range(1, 18)]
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
    key = next(iter(FILES))
    def table_values(data):
        table = re.findall(rb"(?m)^[ABCD] & Fe[^\n]+", data)
        assert len(table) == 4
        return [line.split(b" & ")[:3] + line.split(b" & ")[4:] for line in table]
    assert table_values(baselines[key]) == table_values(expected[key])
    if mode == "apply":
        for p in inputs(active_only=True):
            if p.startswith("manuscript/latex/") and "/exp/" not in p:
                assert git("hash-object", "--path=" + p, p).strip() == git("rev-parse", f"{BASE}:{p}").strip(), p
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
    print(f"17 exact replacements; {len(checked)} protected hashes matched; citation-key multiplicities unchanged.")

if __name__ == "__main__":
    main(sys.argv[1])
