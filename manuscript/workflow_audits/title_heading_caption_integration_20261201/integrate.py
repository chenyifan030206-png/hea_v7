"""Apply only approved title, heading and figure-caption fields."""
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
LATEX = ROOT / "manuscript/latex"
BASE = "3f79917519b7680274115fb1813c824bb326e221"
SKILL = "local_skills/hea-v7-title-caption-writing"
TITLE = "Machine learning-assisted multi-objective composition design of laser-clad Fe–Co–Ni–Cr–Al–Ti alloys for strength–ductility synergy"
CN = "面向强塑性协同的 Fe–Co–Ni–Cr–Al–Ti 激光熔覆合金机器学习辅助多目标成分设计。"
FIG_PATHS = ["fig1/fig1_framework", "fig2/fig2_descriptor_feature", "fig3/fig3_model_benchmark",
             "fig4/fig4_data_task_role", "fig5/fig5", "fig6/fig6", "fig7/fig7", "fig8/fig8", "fig9/fig9"]
SECTION_FILES = sorted((LATEX / "sections").glob("0[1-5]_*.tex"))
HEADS = re.compile(rb"(?m)^(?:\xef\xbb\xbf)?\\(?:sub)?section\{([^{}]+)\}")
CAPS = re.compile(rb"(?m)^[ \t]*\\caption\{([^\r\n]*)\}[ \t]*\r?$")
TITLE_RE = re.compile(rb"(?m)^\\title\{([^{}]+)\}")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def hashpath(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def rows(name, header, records):
    with (OUT / name).open("w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([header, *records])


def words(tex):
    tex = re.sub(r"\\tau\s*", "τ", tex)
    tex = re.sub(r"\\pm", "±", tex)
    tex = tex.replace(r"\(", "").replace(r"\)", "")
    tex = re.sub(r"\\(?:mathrm|text|textit)\b", "", tex)
    tex = tex.translate(str.maketrans("", "", "${}"))
    return sum(any(c.isalnum() for c in token) for token in tex.split())


def apply(attachment, previous_fls):
    approved = attachment.read_text(encoding="utf-8-sig")
    headings = re.findall(r"(?m)^\|\s*(\d(?:\.\d)?)\s*\|\s*([^|]+?)\s*\|", approved)
    captions = re.findall(r"(?m)^\\caption\{(.*)\}$", approved)
    assert len(captions) == 11 and len(headings) == 15
    before = {}
    after = {}
    changes = []

    def patch(path, pattern, replacements, predicate=lambda m, data: True):
        original = after.get(path, path.read_bytes())
        before.setdefault(path, original)
        matches = [m for m in pattern.finditer(original) if predicate(m, original)]
        assert len(matches) == len(replacements), path
        for m, new in reversed(list(zip(matches, replacements))):
            original = original[:m.start(1)] + new.encode() + original[m.end(1):]
        after[path] = original
        return [m[1].decode() for m in matches]

    cursor = 0
    for f, n in zip(SECTION_FILES, (1, 1, 6, 6, 1)):
        chosen = headings[cursor:cursor+n]
        prev = patch(f, HEADS, [t.replace("–", "--") for _, t in chosen])
        changes += [(nr, old, new) for (nr, new), old in zip(chosen, prev)]
        cursor += n
    patch(LATEX / "main_elsevier.tex", TITLE_RE, [TITLE.replace("–", "--")])
    f3 = LATEX / f"figures/{FIG_PATHS[2]}.tex"
    abbreviations = CAPS.search(f3.read_bytes())[1].decode().split(" RF, random forest;", 1)[1]
    captions[2] += " RF, random forest;" + abbreviations
    old_caps = [patch(LATEX / f"figures/{name}.tex", CAPS, [c])[0] for name, c in zip(FIG_PATHS, captions)]
    old_caps += patch(SECTION_FILES[3], CAPS, captions[9:],
                      lambda m, data: re.match(rb"\r?\n\\label\{fig:alloy_[da]_microstructure_fracture_eds\}", data[m.end():]))
    protected = set()
    for line in previous_fls.read_text(encoding="utf-8").splitlines():
        if line.startswith("INPUT ./"):
            p = LATEX / line[8:]
            if p.suffix in {".tex", ".png", ".pdf", ".jpg", ".sty", ".bib"}:
                protected.add(p)
    protected |= {LATEX / "bib/references.bib", *SECTION_FILES}
    digest = {p: hashpath(p) for p in protected - set(after)}
    for p, data in after.items():
        p.write_bytes(data)
    for p, h in digest.items():
        assert hashpath(p) == h
    # Mask only the authorized fields, leaving every other byte for comparison.
    for p, old in before.items():
        def mask(data):
            data = TITLE_RE.sub(rb"\\title{<title>}", data)
            data = HEADS.sub(lambda m: m[0].replace(m[1], b"<heading>"), data)
            return CAPS.sub(lambda m: m[0].replace(m[1], b"<caption>")
                            if b"\\label{fig:alloy_" in data[m.end():m.end()+45] or p.parent.parent.name == "figures"
                            else m[0], data)
        assert mask(old) == mask(p.read_bytes()), p
    rows("SECTION_HEADING_CHANGE_MAP.csv", ("section", "old", "approved"), changes)
    info = ["workflow; T1–T4 and separate T5", "O1–O5 and pruning thresholds",
            "selection scores, colors, phase metric and abbreviation key", "coverage bands, cutoffs, phase co-occurrence",
            "FS0, gain, descriptor counts and metrics", "OOF and six task panels", "feature importance and dependence",
            "three panels, outlines and coordinates", "four panels and hardness sampling",
            "D magnifications, fracture and normalized EDS", "A magnifications, fracture and line-scan EDS"]
    stats = [(i, words(old), words(new), round(100*(1-words(new)/words(old)), 2))
             for i, (old, new) in enumerate(zip(old_caps, captions), 1)]
    rows("FIGURE_CAPTION_CHANGE_MAP.csv", ("figure", "original", "revised", "original_words", "revised_words",
         "retained_information", "correspondence", "approval_status"),
         [(i, a, b, x, y, info[i-1], "MATCH", "AUTHOR_APPROVED")
          for (i, x, y, _), a, b in zip(stats, old_caps, captions)])
    x, y = [sum(row[i] for row in stats) for i in (1, 2)]
    rows("CAPTION_WORD_COUNT_AUDIT.csv", ("figure", "before", "after", "reduction_pct"),
         [*stats, ("total", x, y, round(100*(1-y/x), 2))])
    rows("PROTECTED_HASHES.csv", ("path", "sha256"), [(p.relative_to(ROOT).as_posix(), h) for p,h in sorted(digest.items())])
    print(f"15 headings, 11 captions, {x} -> {y} words, {len(digest)} protected paths, remaining bytes identical")


if __name__ == "__main__":
    apply(Path(sys.argv[1]), Path(sys.argv[2]))
