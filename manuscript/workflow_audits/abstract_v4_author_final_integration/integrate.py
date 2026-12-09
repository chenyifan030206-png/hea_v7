"""Apply the exact author text and verify a reversible abstract-only edit."""
import csv
from hashlib import sha256
from pathlib import Path
import re
import subprocess

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
BASE = "4333522df1a19caa922c409e70b08d3908d929f4"
MAIN = "manuscript/latex/main_elsevier.tex"
RESULTS = "manuscript/latex/sections/04_results_discussion.tex"
MAPPING = (
    ("R²", r"\(R^2\)"),
    ("Fe–Co–Ni–Cr–Al–Ti", "Fe--Co--Ni--Cr--Al--Ti"),
    ("0.852–0.943", "0.852--0.943"),
    ("75,885", r"\(75{,}885\)"),
    ("HV₀.₂", r"HV\(_{0.2}\)"),
    ("Fe₂₂Co₂₁Ni₃₂Cr₁₆Al₄Ti₅", r"Fe\(_{22}\)\hspace{0pt}Co\(_{21}\)\hspace{0pt}Ni\(_{32}\)\hspace{0pt}Cr\(_{16}\)\hspace{0pt}Al\(_4\)\hspace{0pt}Ti\(_5\)"),
    ("1 at.", "1~at."),
    (" MPa", "~MPa"),
    (" HV", "~HV"),
    ("%", r"\%"),
)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def apply(raw, text):
    eol = b"\r\n" if b"\r\n" in raw else b"\n"
    pattern = rb"(\\begin\{abstract\}\r?\n%% Text of abstract\r?\n)(.*?)(\\end\{abstract\})"
    match, = re.finditer(pattern, raw, re.S)
    body = text
    for old, new in MAPPING:
        body = body.replace(old, new)
    plain = body
    for old, new in reversed(MAPPING):
        plain = plain.replace(new, old)
    assert plain == text and plain.count("。") == 9
    return raw[:match.start(2)] + body.encode() + eol + raw[match.end(2):]


def main():
    for p in (MAIN, RESULTS):
        assert git("hash-object", f"--path={p}", p).strip() == git("rev-parse", f"{BASE}:{p}").strip(), p
    p = ROOT / MAIN
    raw = p.read_bytes()
    text = (OUT / "ABSTRACT_V4_APPROVED_ZH.md").read_text(encoding="utf-8").split("\n\n", 1)[1].strip()
    expected = apply(raw, text)
    prior = OUT.with_name("s4_5_dbca_author_final_integration_20261209") / "PROTECTED_HASH_CHECK.csv"
    with prior.open(encoding="utf-8", newline="") as f:
        paths = {r["path"] for r in csv.DictReader(f)}
    paths.update(x.relative_to(ROOT).as_posix() for x in (ROOT / "manuscript/latex/sections").glob("*.tex"))
    paths.update(x.relative_to(ROOT).as_posix() for x in (ROOT / "local_skills/hea-v7-abstract-writing").rglob("*") if x.is_file())
    paths.update(("manuscript/latex/bib/references.bib", "manuscript/latex/styles/elsevier_frontmatter_layout.tex",
                  "reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv",
                  "reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_scores.csv"))
    paths -= {MAIN, "manuscript/latex/main_elsevier.pdf"}
    before = {x: sha256((ROOT / x).read_bytes()).hexdigest() for x in sorted(paths)}
    p.write_bytes(expected)
    assert p.read_bytes() == expected
    with (OUT / "PROTECTED_HASH_CHECK.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(("path", "before_sha256", "after_sha256"))
        for name, old in before.items():
            new = sha256((ROOT / name).read_bytes()).hexdigest()
            assert new == old, name
            w.writerow((name, old, new))
    print(f"9/9 exact sentences; {len(before)} unchanged hashes")


if __name__ == "__main__":
    main()
