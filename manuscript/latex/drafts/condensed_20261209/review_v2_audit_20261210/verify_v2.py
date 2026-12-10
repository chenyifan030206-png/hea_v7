"""Capture protected hashes and verify the isolated V2 review build."""
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

AUDIT = Path(__file__).resolve().parent
DRAFT = AUDIT.parent
W = DRAFT.parents[3]
ORIGINAL = W.with_name("hea_v7")
L = ORIGINAL / "manuscript/latex"
REL = DRAFT.relative_to(W)
BASE = "0b9bcbf13b9557a5d840134dcebea8e2709fc77d"
OLD = DRAFT / "build/review_20261210"
OUT = DRAFT / "build/review_v2_20261210"
MAIN = "HEA_v7_condensed_review_V2_20261210"
SI = "HEA_v7_condensed_SI_V2_20261210"
STATUS = ["git", "status", "--porcelain=v1", "-z"]
HAN = re.compile(r"[\u3400-\u9fff]")


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, headers, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([headers, *rows])


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def protected():
    for row in read_csv(DRAFT / "DBCA_PROTECTED_HASHES.csv"):
        yield row["path"], ORIGINAL / row["path"]
    for root in (DRAFT / "sections", DRAFT / "supplementary_data"):
        for p in sorted(root.iterdir()):
            if p.is_file() and p.name != "05_conclusions.tex":
                yield f"review:{p.relative_to(DRAFT).as_posix()}", p
    for name in ("HEA_v7_condensed_review_20261210.pdf", "HEA_v7_condensed_SI_20261210.pdf"):
        yield f"review:build/review_20261210/{name}", OLD / name


def snapshot():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "author-status.before").write_bytes(subprocess.check_output(STATUS, cwd=ORIGINAL))
    write_csv(AUDIT / "PROTECTED_HASH_CHECK.csv", ["path", "before_sha256", "after_sha256"],
              [(key, sha(p), "") for key, p in protected()])


def source(path):
    return path.read_text(encoding="utf-8-sig")


def prior(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{REL.as_posix()}/{path}"],
                                   cwd=W).decode("utf-8").replace("\r\n", "\n")


def verify():
    current = dict(protected())
    before = read_csv(AUDIT / "PROTECTED_HASH_CHECK.csv")
    assert set(current) == {r["path"] for r in before}
    result = []
    for row in before:
        now = sha(current[row["path"]])
        assert now == row["before_sha256"], row["path"]
        result.append((row["path"], now, now))
    write_csv(AUDIT / "PROTECTED_HASH_CHECK.csv", before[0].keys(), result)
    assert subprocess.check_output(STATUS, cwd=ORIGINAL) == (OUT / "author-status.before").read_bytes()
    for filename, prefix, old_job, job in (
            ("main_elsevier.tex", "si-", "HEA_v7_condensed_SI_20261210", SI),
            ("supplementary_information.tex", "main-", "HEA_v7_condensed_review_20261210", MAIN)):
        assert source(DRAFT / filename) == prior(filename).replace(
            f"\\externaldocument[{prefix}]{{drafts/{DRAFT.name}/build/review_20261210/{old_job}}}",
            f"\\externaldocument[{prefix}]{{drafts/{DRAFT.name}/build/review_v2_20261210/{job}}}")
    approved = source(DRAFT / "chat_handoff_20261210/05_CONCLUSIONS_APPROVED.md").strip().split("\n\n")[1:]
    heading = "\\section{Conclusions}\n\\label{sec:conclusions}\n\n"
    tex = source(DRAFT / "sections/05_conclusions.tex")
    assert tex.startswith(heading)
    body = tex[len(heading):].strip()
    low = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
    body = re.sub(r"\\\(_\{([0-9.]+)\}\\\)", lambda m: m[1].translate(low), body)
    for a, b in ((r"\(R^2\)", "R²"), (r"\(\pm\)", "±"), (r"\%", "%"), ("~", " "),
                 (r"\hspace{0pt}", ""), ("Fe--Co--Ni--Cr--Al--Ti", "Fe–Co–Ni–Cr–Al–Ti")):
        body = body.replace(a, b)
    actual = body.split("\n\n")
    assert actual == approved and len(actual) == 5
    write_csv(AUDIT / "CONCLUSIONS_PARITY.csv", ["block", "approved_text", "normalized_tex", "result"],
              [(i, a, b, "EXACT") for i, (a, b) in enumerate(zip(approved, actual), 0)])
    print(f"{len(result)} protected file hashes and 5 conclusion blocks match")


def prose(s):
    s = re.sub(r"(?m)(?<!\\)%.*$", "", s)
    s = re.sub(r"(?s)\\begin\{(table\*?|figure\*?|equation\*?|align\*?)\}.*?\\end\{\1\}", "", s)
    s = re.sub(r"\\(?:section|subsection|subsubsection|caption|input|includegraphics|label|cite\w*|ref|eqref)\{[^{}]*\}", "", s)
    return re.sub(r"(?s)\\\(.*?\\\)|\$[^$]*\$", "", s)


def chapter4(value):
    blocks = re.split(r"(?m)(?=^\\subsection\{)", value)[1:]
    assert len(blocks) == 5
    # Each relative anchor identifies the first paragraph of one alloy.
    markers = [r"(?m)^D 作为", r"(?m)^B 作为", r"(?m)^C 作为", r"(?m)^D、B 和 C 的组织及力学响应"]
    last = blocks[-1]
    found = [re.search(k, last) for k in markers]
    assert all(found), [k for k, v in zip(markers, found) if not v]
    bounds = [0, *(m.start() for m in found), len(last)]
    assert bounds == sorted(bounds)
    return blocks, [last[a:b] for a, b in zip(bounds, bounds[1:])]


def counts():
    def n(s):
        return len(HAN.findall(prose(s)))

    def abstract(s):
        return s.split(r"\begin{abstract}", 1)[1].split(r"\end{abstract}", 1)[0]

    names = sorted((DRAFT / "sections").glob("*.tex"))
    original = [source(L / "sections" / p.name) for p in names]
    new = [source(p) for p in names]
    data = [("Abstract", n(abstract(source(L / "main_elsevier.tex"))),
             n(abstract(source(DRAFT / "main_elsevier.tex"))))]
    data += [(str(i), n(o), n(v)) for i, (o, v) in enumerate(zip(original, new), 1)]
    data.append(("Chapters 1-5 prose", sum(n(o) for o in original), sum(n(v) for v in new)))
    (o4, o45), (v4, v45) = chapter4(original[3]), chapter4(new[3])
    data += [(f"4.{i}", n(o), n(v)) for i, (o, v) in enumerate(zip(o4, v4), 1)]
    data += [(f"4.5 {tag}", n(o), n(v)) for tag, o, v in zip(("overview", "D", "B", "C", "A"), o45, v45)]
    write_csv(AUDIT / "CONDENSATION_COUNTS.csv", ["scope", "formal_Han", "V2_Han", "V2_minus_formal", "change_pct"],
              [(k, a, b, b-a, f"{(b-a)*100/a:.2f}" if a else "") for k, a, b in data])


def science():
    d = DRAFT / "supplementary_data"
    models = read_csv(d / "Data_S8_feature_optimization.csv")
    assert [round(float(r["optimized_value"]), 3) for r in models] == [
        .811, .943, .866, .860, .852, .932]
    assert tuple(models[0][k] for k in ("feature_from", "feature_to", "fs0_value")) == ("180", "50", "0.787")
    pool = read_csv(d / "Data_S14_candidate_space.csv")
    assert len(pool) == 75885
    assert sum(r["pareto_front_rank"] == "0" for r in pool) == 978
    candidate = {r["alloy"]: r for r in read_csv(d / "Data_S5_validation_ranking.csv")}
    assert [candidate[a]["nominal_at_percent_string"] for a in "ABCD"] == [
        "Fe22Co21Ni32Cr16Al4Ti5", "Fe25Co19Ni23Cr23Al4Ti6", "Fe24Co20Ni23Cr23Al4Ti6", "Fe20Co16Ni34Cr24Al4Ti2"]
    b, c = (candidate[a]["nominal_at_percent_string"] for a in "BC")
    composition = lambda s: [int(n) for n in re.findall(r"\d+", s)]
    assert [y-x for x, y in zip(composition(b), composition(c))] == [-1, 1, 0, 0, 0, 0]
    m = {r["alloy"]: r for r in read_csv(d / "Data_S15_mechanical_properties.csv")}
    ranking = lambda data, key: "".join(sorted(data, key=lambda a: float(data[a][key]), reverse=True))
    assert ranking(m, "HV0_2_mean") == ranking(candidate, "O1_hardness_benefit") == "BCAD"
    assert ranking(m, "EL_pct") == ranking(candidate, "O3_ductility_safety") == "DACB"
    assert ranking(candidate, "O2_strength_threshold") == "CBAD"
    assert ranking(m, "Rp02_MPa") == "ABCD" and ranking(m, "UTS_MPa") == "ACBD"
    assert [float(m["B"][k]) for k in ("HV0_2_mean", "HV0_2_sample_SD", "UTS_minus_Rp02_MPa")] == [472.60, 3.19, 94.77]
    assert [float(m["C"][k]) for k in ("UTS_minus_Rp02_MPa", "UTS_MPa", "EL_pct")] == [318.59, 896.69, 8.69]
    assert [float(m["A"][k]) for k in ("Rp02_MPa", "UTS_MPa", "EL_pct")] == [665.19, 1040.35, 26.61]
    print("Six task metrics, nominal formulas, signed B-to-C change, 75,885 candidates, 978 rank-0 positions, and experimental scores pass")


if __name__ == "__main__":
    {"snapshot": snapshot, "verify": verify, "counts": counts, "science": science}[sys.argv[1]]()
