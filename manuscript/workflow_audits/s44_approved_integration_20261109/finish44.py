from integrate44 import *
def run():
    q=json.loads((OUT/'BUILD_QA.json').read_text());nums=json.loads((OUT/'NUMERICAL_QA.json').read_text())
    entry='- 2026-11-09: Author-approved Section4.4 formally integrated without prose polishing. Preserved non4.4 Results bytes and complete Methods bytes; supplied A-D table and captions applied, Fig9 wrapper now uses existing A-D PNG. Added only4 verified missing references;6 approved keys resolve as60-65. Fresh20-page XeLaTeX/latexmk build:0 fatal/undefined cite/ref/duplicate label/overfullhbox/missingchar;17underfullhbox and2 pre-existing Fig7vbox warnings retained. Fig8/Table5/Fig9 physicallypage16;4.4 starts15 and ends17. Original table label retained; automaticallyTable5 because Methods already has4 tables, not manuallyrenumbered3. B/C15.6percent retained;fullprecision15.7085percent recorded. S3.4 proposal only, not applied. No frozen model/score/rank/profile/SHAP,source image or experimental data modified. Audit: manuscript/workflow_audits/s44_approved_integration_20261109/. Separate writing DraftPR;PR42 remains unmerged.'
    hand=ROOT/HAND;s=hand.read_text(encoding='utf-8-sig');mark='## 14. Recent action log';assert mark in s
    if entry not in s:s=s.replace(mark,mark+'\n\n'+entry,1);hand.write_text(s,encoding='utf-8')
    before=list(csv.DictReader((OUT/'PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')))
    rows=[]
    for r in before:
        p=ROOT/r['path'];after=sha(p) if p.exists() else 'MISSING'
        rows.append(dict(path=r['path'],before_sha256=r['sha256'],after_sha256=after,unchanged=after==r['sha256'],allowed_change=r['allowed_change']))
    bad=[r for r in rows if not r['unchanged'] and r['allowed_change']!='True'];assert not bad,bad[:5]
    table('PROTECTED_HASHES_BEFORE_AFTER.csv',rows)
    n=len([r for r in rows if r['allowed_change']!='True']);changed=[r for r in rows if not r['unchanged']]
    base=json.loads((OUT/'BASELINE.json').read_text());assert sha(ROOT/'.git/index')==base['local_index'] and original('rev-parse','HEAD')==base['local_head']
    write('PROTECTED_ARTIFACT_CHECK.md',f'''# Protection verification

{len(rows)} existing files checked; {n} non-authorized scientific/source paths remain byte-identical. All changed tracked audit-baseline paths were explicitly allowed4.4/wrappers/BibTeX/PDF or normal main_elsevier auxiliary outputs. See full before/after SHA256 rows. Results prefix4.1–4.3 and suffix4.5–4.7 are byte-identical; entire3.4/3.5 and all Methods bytes unchanged. Original GitHEAD and index unchanged. Latest local author changes, including Introduction/4.1, are preserved rather than reverted to older remote.

No frozen model pipeline, feature-selection output, prediction, T1–T5 score, Pareto rank, reference profile, validation composition, SHAP, source figure pixel or experimental raw file modified. No retraining, new scoring, ranking overwrite, SHAP recomputation or figure redrawing. Fig8/Fig9 PNGs are synchronized to GitHub as existing author-provided bytes, not generated images. No historic VC provenance removed from frozen records. No PR merged.
''')
    write('BUILD_QA.md',f'''# Actual formal build QA

Executed in formal manuscript/latex: latexmk -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex. Exit0; latexmk ran BibTeX and repeated XeLaTeX to convergence, then xdvipdfmx wrote the new actual PDF. No temporary jobname, no auxiliary cleanup, no PDF lock. No manually edited bbl. Complete compiler/BibTeX logs, aux, generated bbl and dependency fls copied into this audit.

PDF pages:{q['pdf_pages']}; SHA256:{q['pdf_sha256']};65 rendered references;122 entries in liveBib pool after4 additions. Six approved keys resolve to60,61,62,63,64,65 in given order; final paired citation64,65 ascending. No missing or duplicate DOI/key introduced. Original118Bib entries retained byte-for-byte as prefix.

Fatal0; undefinedcitations0; undefinedreferences0; duplicatelabels0; overfullhbox0; missingcharacters0. Underfullhbox17 (baseline20); overfullvbox2 (baseline2),5.6866pt on existingFig7float page. No unrelated layout edits. SimSun italic shape for new Chinese subsection title is unavailable and falls back to regular; glyphs display correctly. Existing xeCJK monospaced-family warning, Perl locale fallback and PDFdestination page1/page2 warnings also occurred; no missing figure or BibTeX parsing error. Duplicate PDF destinations are not duplicate LaTeX labels; no claim that all warnings vanished.

Pre-existing frontmatter placeholders and later4.5–4.7/Conclusions placeholders remain unchanged. Old PDF21 pages was not reused. NewPDF20pages because the4-row table and shorter approved4.4 replace the larger historical7VCsummary. No global font, margin, leading or float-spacing change.
''')
    write('PDF_QA.md','''# Actual PDF visual inspection

All20 physical pages rendered; CONTACT_SHEET.png visually reviewed for content/float continuity. High-resolution physicalpages15–17 inspected directly.

- Physical15 (printed13):4.3 ends in right column, then Chinese4.4 title begins in the SAME COLUMN; first paragraph, citations60/61, mean-response display and Pareto paragraph readable, no orphan title or clipped equation.
- Physical16 (printed14): Fig8 spans both columns at top, followed by full-widthTable5; both are on the same page as corresponding4.4 text. Fig8(a)mean response,(b)Pareto,(c)T5, A–D only, blackND/redOODoutlines; captions intact. Table has4rows/10columns, normal small font, three-linebooktabs, Englishcaption above, full-width fit and legible values. C-role wraps intentionally to two lines, no collision. Fig9 sits rightcolumn,4rowsA–D/5columnsT1–T5, all20 annotations match source; normalized scale0–1, newcaption and T5 parentheses correct. No sevenVCimage used.
- Physical17 (printed15): final two4.4 paragraphs continue at lefttop,4.5 begins on the SAME PAGE and SAME COLUMN below; no abnormal blank section transition. Existing4.5–4.7 and Conclusions placeholders remain, References starts in leftcolumn and continues right. No changes made to these texts.
- Figures1–7 and Tables1–4 remain their prior sources/layouts, with existing Fig7float warnings retained. References continue throughphysical20, all65numberedentries; source/BibTeX checks confirm60–65 map to selected sixpapers. Prior pages1–2 are existing placeholder frontmatter, not newly created blank pages.

Table-number issue: user's informal “Table3” now resolves via the preserved tab:validation_compositions to Table5 because earlier tables include reference-profileTable3 and nominal-compositionTable4. No manual counter hack. Any global renumbering requires author approval.
''')
    write('README.md','''# Author-approved S4.4 formal integration — 2026-11-09

Source-first integration at the formal Windows manuscript, using attached author-locked task as the unique prose baseline and independently approved PR42 literature. No fresh writing/research expansion. Read current AGENTS/README/handoff, local Intro/Methods3.4/S4.3/S4.4/BibTeX, relevant writing/citation/PDF skills, source scripts and frozen fullranking/shortlist, author-provided A-D PNGs and all six approved reference records. Prior source planning files remain historical and do not override the author.

Changed: only Results4.4, Fig8caption, Fig9caption/path,4 missing verifiedBib entries, actual mainPDF/normalaux, and additive audit/handoff records. Non4.4 Results and all Methods bytes identical to local pre-task backup. Original dirty master worktreeHEAD/index unchanged. Backups retained locally but excluded from upload; Git task uses isolated object/index store.

Git baseline: local Intro/4.1 contain pre-existing author changes relative to PR40, so an explicit separate source-baseline branch preserves their current bytes before the controlled4.4 commit. Writing DraftPR compares against that baseline, not against the older source on PR42/master. The baseline is a provenance synchronization, not newly authored scientific changes. PR42 and every existingPR remain unmerged. NewPR is Draft, not merged. No source from older remote replaces formal source.

Deliverables: AUTHOR_APPROVED_TASK.txt, integrated subsection, exact author-prose and formal-source diffs, four-row/source checks,6-reference metadata/reuse audit, finalcitationnumbers,20-page build/logs and renderQA, figures/tables labels, proposed-not-applied3.4patch, full protection hashes. Attachment SHA256 in BASELINE.json. No L12/precipitation claim added, no ranking/scoring or experimental artifact change. Stop for independent review.
''')
    write('OPEN_ISSUES.md','''# Remaining author decisions

1. Preserved table label automatically rendersTable5, not informalTable3. Renumbering preceding Methods tables is outside scope; current cross-references are correct.
2. Source-precision B/C drop is15.7085042363% versus displayed-values15.6398104265%; retain approved15.6%. No number silently changed.
3. Latest3.4 already distinguishes75885 and30271; only role-extraction detail remains proposed, not applied. Its exact L1/top1000 rules are in separate patch/review.
4. Composition map uses PCA/nonlinear display/jitter and epsilon for baselinezeros; it is visualization, not complete metric/causal evidence. Approved prose retained; no scientific interpretation rewritten.
5. ExistingFig7vbox, CJK-family/font fallback and PDFdestination warnings remain; no fatal/undefined/duplicate labels/overfullhbox. Frontmatter and downstream placeholders remain outside task scope.
6. Local author's latest Intro/4.1 changes are absent from PR40 remote; separate baseline-sync branch makes writing PR narrowly scoped and preserves them, not rolls them back. No baseline or existingPR is merged.
''')
    write('CHECK_RESULTS.json',json.dumps(dict(protected_existing=len(rows),protected_non_authorized=n,unauthorized_changes=0,scope_byte_check=True,author_prose_normalization_check=True,local_git_index_unchanged=True,local_head_unchanged=True,pdf_pages=20,actual_references=65,added_bib=4,source_images_unchanged=True),indent=2));print('PASS',n,'protected files; source scope, freshPDF and author prose')
if __name__=='__main__':run()
