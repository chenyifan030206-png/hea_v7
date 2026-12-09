"""Apply the pinned C handoff without checking out either handoff branch."""

import csv
import hashlib
import os
from pathlib import Path
import re
import subprocess


BASE = "2105c55d41b9e5fe09bbe85d9323fe51fb988953"
HANDOFF = "93988d3cb711cf53df110082fb15d2d7de5dfd32"
SKILL = "920110afeed658b4672caf1c9620e1e87a89049b"
AUDIT = Path(__file__).resolve().parent
ROOT = AUDIT.parents[2]
INPUT = AUDIT.with_name("s4_5_c_approved_integration_20261208")
LATEX = Path("manuscript/latex")
RESULTS = LATEX / "sections/04_results_discussion.tex"
BIB = LATEX / "bib/references.bib"
C_LABEL = "fig:alloy_c_microstructure_fracture_eds"
OVERVIEW = "fig:validation_evidence_heatmap"
SKILLS = Path("local_skills/hea-v7-s45-composition-mechanism")
SKILL_FILES = (
    "SKILL.md",
    "references/chinese_style_and_citations.md",
    "references/mechanism_claim_citation_examples.md",
    "references/citation_pair_reverse_audit.md",
)
PLACEHOLDER = "% TODO(S4.5-C): local composition perturbation and figure."
CAPTION = (
    "Microstructure, fracture morphology and elemental distribution of alloy C. "
    "(a, a1) Low- and high-magnification SEM micrographs; (b, b1) low- and high-"
    "magnification fractographs; (c) SEM image and EDS maps; (d) heatmap of "
    "within-channel robust deviations from median EDS signals along the line scan."
)
PATH = "figures/sem/C/ccombo.png"
FIGURE = (
    r"\begin{figure*}[!t]" "\n"
    r"\centering" "\n"
    rf"\IfFileExists{{{PATH}}}{{%" "\n"
    rf"  \includegraphics[width=\textwidth,height=0.77\textheight,keepaspectratio]{{{PATH}}}%" "\n"
    r"}{%" "\n"
    r"  \PackageWarningNoLine{hea-v7}{Alloy C review image missing; author asset confirmation pending}%" "\n"
    r"}" "\n"
    rf"\caption{{{CAPTION}}}" "\n"
    rf"\label{{{C_LABEL}}}" "\n"
    r"\end{figure*}"
)


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "http.sslBackend=openssl", "-c", "http.version=HTTP/1.1", *args],
        cwd=ROOT,
    )


def blob(rev, path):
    return git("cat-file", "blob", f"{rev}:{path.as_posix()}")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def formula(text):
    # A zero-width, discardable glue allows breaks between complete element units.
    return r"\hspace{0pt}".join(
        f"{symbol}\\(_{{{count}}}\\)"
        for symbol, count in re.findall(r"([A-Z][a-z]?)(\d+)", text)
    )


def csv_write(name, header, rows):
    with (AUDIT / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    os.chdir(ROOT)
    payload = {
        INPUT.relative_to(ROOT) / name: blob(HANDOFF, INPUT.relative_to(ROOT) / name)
        for name in ("README.md", "C_APPROVED_ZH.md", "C_NEW_REFERENCES.bib")
    }
    for suffix in SKILL_FILES:
        path = SKILLS / suffix
        approved = blob(SKILL, path)
        if path.exists() and path.read_bytes().replace(b"\r\n", b"\n") != approved.replace(b"\r\n", b"\n"):
            base = blob(BASE, path)
            assert path.read_bytes().replace(b"\r\n", b"\n") == base.replace(b"\r\n", b"\n"), path
        payload[path] = approved

    raw = RESULTS.read_bytes()
    old = raw.decode("utf-8").replace("\r\n", "\n")
    bib_raw = BIB.read_bytes()
    assert old == blob(BASE, RESULTS).decode("utf-8").replace("\r\n", "\n")
    assert bib_raw.replace(b"\r\n", b"\n") == blob(BASE, BIB).replace(b"\r\n", b"\n")
    assert old.count(PLACEHOLDER) == 1 and rf"\label{{{OVERVIEW}}}" not in old
    assert (LATEX / PATH).is_file()
    assert any(rf"\label{{{OVERVIEW}}}" in p.read_text(encoding="utf-8")
               for p in (LATEX / "figures/fig9").glob("*.tex"))

    approved = payload[INPUT.relative_to(ROOT) / "C_APPROVED_ZH.md"].decode("utf-8").strip()
    blocks = re.split(r"\n\s*\n", approved)
    assert len(blocks) == 11
    existing = bib_raw.decode("utf-8")
    entries = re.split(r"(?=^@article\{)", payload[INPUT.relative_to(ROOT) /
                       "C_NEW_REFERENCES.bib"].decode("utf-8"), flags=re.M)
    entries = [e.strip() for e in entries if e.strip()]
    assert len(entries) == 5
    key_re = r"^@\w+\{\s*([^,\s]+)"
    doi_re = r"\bdoi\s*=\s*[{\" ]+(10\.[^\s}\",]+)"
    current_entries = re.split(r"(?=^@\w+\{)", existing, flags=re.M)
    known_keys = set(re.findall(key_re, existing, re.M))
    aliases, additions, citations = {}, [], []
    for entry in entries:
        key = re.search(key_re, entry)[1]
        doi = re.search(doi_re, entry, re.I)[1]
        matches = [
            re.search(key_re, e)[1]
            for e in current_entries
            if re.search(doi_re, e, re.I) and re.search(doi_re, e, re.I)[1].lower() == doi.lower()
        ]
        assert len(matches) <= 1, (doi, matches)
        if not matches:
            assert key not in known_keys, key
            additions.append(entry)
            known_keys.add(key)
        aliases[key] = matches[0] if matches else key
        citations.append((key, aliases[key], doi, "reuse" if matches else "add"))

    pairs = [
        ("Fe₂₄Co₂₀Ni₂₃Cr₂₃Al₄Ti₆", formula("Fe24Co20Ni23Cr23Al4Ti6")),
        ("Fig. 9(", rf"Fig.~\ref{{{OVERVIEW}}}("),
        ("Fig. 13(", rf"Fig.~\ref{{{C_LABEL}}}("),
        ("−", r"\(-\)"),
        ("±", r"\(\pm\)"),
        ("μm", r"\(\mu\)m"),
        ("m³", r"m\(^3\)"),
        ("HV0.2", r"HV\(_{0.2}\)"),
        ("T₁", r"\(T_1\)"),
        ("T₃", r"\(T_3\)"),
        ("0–0.4", "0--0.4"),
        ("2.2–2.7", "2.2--2.7"),
        ("5.0–5.5", "5.0--5.5"),
        ("%", r"\%"),
    ]
    pairs.extend((rf"\cite{{{key}}}", rf"\cite{{{alias}}}")
                 for key, alias in aliases.items() if key != alias)
    converted = []
    for paragraph in blocks:
        target = paragraph
        for plain, latex in pairs:
            target = target.replace(plain, latex)
        check = target
        for plain, latex in reversed(pairs):
            check = check.replace(latex, plain)
        assert check == paragraph
        converted.append(target)
    keys = re.findall(r"\\cite\{([^}]+)\}", "\n".join(converted))
    assert len(keys) == 10 and len(set(keys)) == 9 and set(keys) <= known_keys

    line_changes = []
    for alloy, composition in (
        ("D", "Fe20Co16Ni34Cr24Al4Ti2"),
        ("B", "Fe25Co19Ni23Cr23Al4Ti6"),
        ("A", "Fe22Co21Ni32Cr16Al4Ti5"),
    ):
        pattern = (
            rf"(?m)^({alloy} [^\n]*?其名义配比为)(?:\\newline)? "
            r"((?:[A-Z][a-z]?\\\(_(?:\{\d+\}|\d+)\\\)){6})(?=。)"
        )
        matches = list(re.finditer(pattern, old))
        assert len(matches) == 1, alloy
        m = matches[0]
        units = re.findall(r"([A-Z][a-z]?)\\\(_\{?(\d+)\}?\\\)", m[2])
        assert "".join(s + n for s, n in units) == composition
        line_changes.append((m[0], m[1] + " " + formula(composition)))
    body = "\n\n".join(converted[:2] + [FIGURE] + converted[2:])
    patched = old.replace(PLACEHOLDER, body)
    for before, after in line_changes:
        assert patched.count(before) == 1
        patched = patched.replace(before, after, 1)
    recovered = patched.replace(body, PLACEHOLDER, 1)
    for before, after in line_changes:
        recovered = recovered.replace(after, before, 1)
    assert recovered == old
    assert [patched.index(rf"\label{{fig:alloy_{a}_microstructure_fracture_eds}}")
            for a in "dbca"] == sorted(
        patched.index(rf"\label{{fig:alloy_{a}_microstructure_fracture_eds}}") for a in "dbca"
    )
    payload[RESULTS] = (patched.replace("\n", "\r\n") if b"\r\n" in raw else patched).encode("utf-8")
    if additions:
        eol = b"\r\n" if b"\r\n" in bib_raw else b"\n"
        payload[BIB] = bib_raw + eol * 2 + ("\n\n".join(additions) + "\n").encode().replace(b"\n", eol)

    previous = AUDIT.with_name("s4_5_b_approved_integration_20261208") / "PROTECTED_HASH_CHECK.csv"
    with previous.open(encoding="utf-8", newline="") as stream:
        protected = {Path(row["path"]) for row in csv.DictReader(stream)} - set(payload)
    protected.add(LATEX / PATH)
    protected.add(LATEX / "main_elsevier.pdf")
    before = {p: sha(p) for p in sorted(protected)}
    for path, data in payload.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    assert all(path.read_bytes() == data for path, data in payload.items())
    assert all(sha(path) == digest for path, digest in before.items())
    csv_write("PROTECTED_HASH_CHECK.csv", ("path", "before", "after"),
              ((str(p), d, sha(p)) for p, d in before.items()))
    csv_write("DOI_IMPORT.csv", ("author_key", "active_key", "doi", "action"), citations)
    csv_write("TEXT_PARITY.csv", ("paragraph", "reversed_latex_matches"), enumerate([True] * 11, 1))
    print(f"11 paragraphs; {len(keys)} citation groups; {len(set(keys))} keys;"
          f" {len(additions)} added DOI entries; {len(before)} protected files unchanged")


if __name__ == "__main__":
    main()
