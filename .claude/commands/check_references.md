# check_references command

Use this after any citation-bearing edit.

Before running checks, activate `.claude/skills/hea_citation_evidence_gate/SKILL.md` for evidence-level discipline.

Check:

1. all citation keys exist in `references.bib`
2. no duplicate BibTeX keys
3. no missing metadata for new entries
4. no invented DOI/pages/authors
5. no undefined citations after build
6. no `[4,5,3]`-style citation disorder
7. no manual `.bbl` edits
8. no whole-bibliography reordering
9. evidence level documented for every citation-bearing claim

Run xelatex/bibtex/xelatex/xelatex after citation edits.
