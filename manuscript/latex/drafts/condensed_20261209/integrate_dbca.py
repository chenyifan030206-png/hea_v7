"""Mechanical integration of the 2026-12-10 author handoff."""
import csv
import hashlib
from pathlib import Path
import re
import subprocess

D = Path(__file__).resolve().parent
W = D.parents[3]
L = W / "manuscript/latex"
O = W.with_name("hea_v7")
OLD = O / "manuscript/latex"
OUT = D / "build/review_20261210"
HAND = D / "chat_handoff_20261210"
BASE = "38a47b5432c3aa25815f95beae1b62035d4504e3"
MAIN = "HEA_v7_condensed_review_20261210"
SI = "HEA_v7_condensed_SI_20261210"
FIGS = dict(enumerate(("data_task_role", "feature_optimization_gain",
    "surrogate_oof_diagnostics", "shap_descriptor_attribution",
    "candidate_prioritization", "validation_evidence_heatmap",
    *(f"alloy_{a}_microstructure_fracture_eds" for a in "dbca")), 4))


def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def writecsv(name, keys, rows):
    with (D / name).open("w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([keys, *rows])


def protected_paths():
    base = OLD / "drafts/condensed_20261209/P1_PROTECTED_ARTIFACTS_CHECK.csv"
    with base.open(encoding="utf-8", newline="") as f:
        count = {O / r["path"] for r in csv.DictReader(f)}
    # All locally available tracked experiment and model files, in addition to P1 inventory.
    results = subprocess.check_output(["git", "ls-files", "-z", "--", "models", "data",
                                       "manuscript/latex/exp"], cwd=O)
    count |= {O / p for p in results.decode().split("\0") if p and (O / p).is_file()}
    return sorted(count)


def snapshot():
    OUT.mkdir(parents=True, exist_ok=True)
    for cwd, name in ((O, "orig"), (W, "review")):
        s = subprocess.check_output(["git", "status", "--porcelain=v1", "-z"], cwd=cwd)
        (OUT / f"{name}-start-status.txt").write_bytes(s.replace(b"\0", b"\n"))
    writecsv("DBCA_PROTECTED_HASHES.csv", ("path", "size", "mtime_ns", "before", "after"),
           [(p.relative_to(O).as_posix(), p.stat().st_size, p.stat().st_mtime_ns, sha(p), "")
            for p in protected_paths()])


def verify():
    path = D / "DBCA_PROTECTED_HASHES.csv"
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        p = O / r["path"]
        r["after"] = sha(p)
        assert r["after"] == r["before"], p
    writecsv(path.name, tuple(rows[0]), [tuple(r.values()) for r in rows])
    print(f"{len(rows)} protected SHA-256 matches")


def formatted(p, prefix=""):
    # Keep a per-match mapping, reversed immediately; independent checks also
    # compare the written TeX paragraphs to the audited LaTeX column.
    swaps = []
    def sub(pattern, repl):
        nonlocal p
        def one(m):
            new = repl(m)
            swaps.append((m[0], new))
            return new
        p = re.sub(pattern, one, p)
    original = p
    sub(r"\\(?=[~_])", lambda m: m[0])  # identity; explicit Markdown escapes below
    sub(r"\\~(?=\\cite)", lambda m: "~")
    sub(r"Fig\.\s*(1[0-3]|[4-9])\b", lambda m: rf"Fig.~\ref{{{prefix}fig:{FIGS[int(m[1])]}}}")
    sub(r"Table S1\b", lambda m: r"Table~\ref{tab:si_release}")
    sub(r"(?<!\\)%", lambda m: r"\%")
    low = str.maketrans("₀₁₂₃₄₅₆₇₈₉₋", "0123456789-")
    sub(r"(?:[A-Z][a-z]?[₀-₉]+){3,}", lambda m: r"\hspace{0pt}".join(
        rf"{el}\(_{{{n.translate(low)}}}\)" for el, n in re.findall(r"([A-Z][a-z]?)([₀-₉]+)", m[0])))
    sub(r"(HV|Rp|Rₚ)(₀\.₂)|([A-Za-z][0-9]*)([₀-₉₋]+(?:\.[₀-₉]+)?)",
        lambda m: (m[1].replace("ₚ", "p") + r"\(_{0.2}\)" if m[1] else
                   m[3] + rf"\(_{{{m[4].translate(low)}}}\)"))
    sub(r"μm|µm|m³|R²|±|σ|δ|(?<= )>(?= )", lambda m: {
        "μm":r"\(\mu\)m","µm":r"\(\mu\)m","m³":r"m\(^3\)","R²":r"\(R^2\)",
        "±":r"\(\pm\)","σ":r"\(\sigma\)","δ":r"\(\delta\)",">":r"\(>\)"}[m[0]])
    # Placeholders are inserted only for known typography. Check reversibility.
    reverse = p
    for a, b in reversed(list(dict.fromkeys(swaps))):
        reverse = reverse.replace(b, a) if a != b else reverse
    assert reverse.replace("µm", "μm").replace(r"\~\cite", r"~\cite") == original.replace("µm", "μm").replace(r"\~\cite", r"~\cite"), original[:100]
    return p


def main():
    f = D / "sections/04_results_discussion.tex"
    old = subprocess.check_output(["git","cat-file","blob",f"{BASE}:{f.relative_to(W).as_posix()}"],
                                  cwd=W).decode("utf-8").replace("\r\n", "\n")
    sections = re.split(r"(?m)(?=^\\subsection\{)", old)
    assert len(sections) == 6
    files = [
        "04_1_DATASET_COVERAGE", "04_2_MODEL_PERFORMANCE", "04_3_SHAP_ANALYSIS",
        "04_4_PARETO_SELECTION", "04_5_G_OVERVIEW", "04_5_D_ALLOY", "04_5_B_ALLOY",
        "04_5_C_ALLOY", "04_5_A_ALLOY",
    ]
    inventory, stats, updated = [], [], [sections[0]]
    for i, sec in enumerate(sections[1:]):
        blocks = re.findall(r"(?ms)^\\input\{figures/[^\n]+\}|^\\begin\{(?:table|figure)\*\}.*?^\\end\{(?:table|figure)\*\}", sec)
        groups = files[i:i+1] if i < 4 else files[4:]
        indices = [[0],[0,1],[0],[0,4]][i] if i < 4 else [0,1,1,1,1]
        assert len(blocks) == (len(indices))
        if i < 4:
            indices = [indices]
            blocks = [blocks]
        else:
            indices = [[j] for j in indices]
            blocks = [[b] for b in blocks]
        paragraphs = []
        for name, positions, wrappers in zip(groups, indices, blocks):
            parts = (HAND / f"{name}.md").read_text(encoding="utf-8").strip().split("\n\n")
            assert parts[0].startswith("# ") and parts[1].startswith("Status:")
            for j,p in enumerate(parts[2:]):
                t = formatted(p)
                paragraphs.append(t)
                inventory.append((name, j+1, p, t, "matched after format reversal"))
                paragraphs.extend(w for k,w in zip(positions, wrappers) if j == k)
        new = "\n".join(sec.splitlines()[:2]) + "\n\n" + "\n\n".join(paragraphs) + "\n\n"
        measure = lambda s: (len(re.findall(r"[\u3400-\u9fff]",s)),
                             sum(bool(re.search(r"[\u3400-\u9fff]", p)) for p in s.split("\n\n")))
        stats.append((f"4.{i+1}", *measure(sec), *measure(new)))
        updated.append(new)
    text = "".join(updated).rstrip() + "\n"
    assert len(inventory) == 66
    assert all(t in text.strip().split("\n\n") for _,_,_,t,_ in inventory)
    f.write_text(text, encoding="utf-8", newline="\n")
    writecsv("DBCA_PARAGRAPH_ALIGNMENT.csv", ("source","paragraph","approved","latex","status"), inventory)
    writecsv("DBCA_COUNTS.csv", ("scope","p1_han","p1_paragraphs","new_han","new_paragraphs"), stats)
    p = D / "main_elsevier.tex"
    s = p.read_text(encoding="utf-8")
    n, count = re.subn(r"(?m)^(\\externaldocument\[si-\])\{[^}]+\}",
                      lambda m: m[1] + f"{{drafts/{D.name}/build/{OUT.name}/{SI}}}", s)
    assert count == 1
    p.write_text(n, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    import sys
    {"snapshot": snapshot, "verify":verify, "main": main}[sys.argv[1]]()
