"""Record checked build/layout decisions and synchronize only the approved scope."""
import s41_task as t
import csv,json,re,shutil,subprocess
formal=json.loads((t.A/'BUILD_formal.json').read_text(encoding='utf-8'));remote=json.loads((t.A/'BUILD_remote.json').read_text(encoding='utf-8'))
assert formal['success'] and remote['success']
t.write('BUILD_QA.md',f'''# Complete build QA

Formal source-first root: {t.L.as_posix()}.
Exact PR baseline:17ec2eef80a209b430c0e2909d0ed045953dc238; implementation branch codex/s41-final-integration-20261028, stacked on codex/methods-s35-final-sync-20261028. Older original-repository Intro/Methods3.1-3.3 differ from formal source and were deliberately not overwritten. The PR PDF is separately built from its matching27-dependency source manifest; do not present it as byte-identical to the formal source PDF.

Executed pipeline in each root: xelatex -no-pdf -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex; bibtex main_elsevier; xelatex -no-pdf twice; latexmk -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex (final xdvipdfmx conversion). All five commands exit0 in both accepted builds. No manual .bbl edit, temporary final jobname, global style or editor-setting changes.

| Check | Formal | Exact PR |
|---|---:|---:|
| Physical pages |{formal['pages']}|{remote['pages']}|
| Fatal |0|0|
| Undefined citations |0|0|
| Undefined references |0|0|
| Duplicate labels |0|0|
| Overfull hbox |0|0|
| Underfull hbox |19|25|
| Overfull vbox |2|2|
| Missing glyphs |0|0|
| Active cited keys |59|57|

Baseline formal21pages/19underfull/2overfullvbox; new20pages/19/2. Prior exact-PR21pages/27underfull/2vbox; new20pages/25/2. No new overfull hbox. Vbox output warnings5.6866pt twice and float-only page warnings pre-existed; no image/caption clipping observed. Existing xeCJK CJKttdefault and xdvipdfmx duplicate front-matter page-destination warnings are NOT duplicate scientific labels. No unrelated fixes attempted.

Full build logs and warning source/log line numbers: formal_BUILD_FULL.log, remote_BUILD_FULL.log, *_WARNING_LINES.txt and *_command_1..5.log. Main formal PDF updated,20pages,SHA256 {formal['pdf_sha256']}. Exact PR PDF20pages,SHA256 {remote['pdf_sha256']}. No reader lock encountered. Existing desktop extract was not touched.
''')
t.write('PDF_QA.md','''# Full PDF visual QA

All20physical pages in each accepted PDF were rendered by Poppler115dpi and inspected in five4-page contact sheets; affected page10/11 and original Figure4 image were also opened individually. PNGs retained in pdf_formal/ and pdf_remote/. Distinct version labels are intentional.

| Item | Before formal | After formal | After exact PR |
|---|---:|---:|---:|
| 3.4 Table3 reference weights |9|9|9|
| 3.5 Table4 compositions |9|9|9|
| Section4.1 first mention |10|10|10|
| Figure4 composite/caption |11|11|11|
| Figure5 |12|12|12|
| Figure6 |13|13|13|
| Entire PDF |21|20|20|

Table3/4 numbering and locations remain correct; Table4 stays normal-size single-column and on its introductory paragraph page. Their source content/layout is byte-identical to each baseline. Figure5/6 images/captions and source bytes unchanged,automatic references resolve. Figure4 uses the existing full-width figure*; panelsa,b,c and caption remain complete,uncropped and not overlapped. Panelb thresholds586/1170/1344/27.5 and panelc source prevalence checked. Figure4a legend has five groups for six tasks; EL green legend lacks its true task distribution due the source-script bug,not a new renderer issue. Ratio axes are log1p and caption does not spell out that transformation: proposed clarification only after authorized data repair. English small labels are inspectable in original image; do not call them enlarged or redrawn.

**Unresolved layout:** Section4.2 starts page10 right column before Figure4 on11,so Figure4 remains inside4.2 reading flow. It is one page from first mention,not distant or missing. In isolated FloatBarrier trial,4.2 moves to page11 below Figure4 but page10 right column is mostly empty and PDF grows to21pages. Trial actual PNGs and location JSON retained. Rejected to avoid severe blank space and preserve exact author text; no production barrier,newpage,negativevspace,font shrink or figure alteration inserted. This criterion is NOT marked passed. Need author decision if strict section-contained placement outweighs the blank column.

Section4.1 Chinese text displays correctly with no math/character loss; ends at page10 right-top,followed on the same page/column by4.2 naturally. No new blank page. Front-matter physical pages1/2 retain pre-existing Graphical Abstract/Highlights placeholders and large unfilled areas. Results4.5-4.7 and conclusion placeholders persist outside scope. Historical seven-VC/coherent-mechanism text in protected4.3/4.4 and the older original-repository Intro/S2 remains a known full-manuscript consistency issue,not silently rewritten here. Reference numbers differ between the two source versions; consult both explicit citation CSVs. Formal ascending-order exceptions[31,22]/[32,21] preserve approved author ordering and are proposed,not silently rearranged.
''')
claims=[
('composition coverage and task median/IQR','FIG4A_MEMBERSHIP_AUDIT.csv;FIG4A_QUANTILE_BIAS.csv','BLOCKED for full-task representation; no data repair authorized'),
('HV530,min94.7,max1183,positive159/530=30%','data/releases/performance_hv_regression.csv;performance_hv_high_cls.csv:target_value,label','verified; labels exactly match >=586'),
('YS1067,UTS538,working thresholds1170/1344','performance_ys_high_cls.csv;performance_uts_high_cls.csv:target_value,label','verified positives322/1067 and162/538,about30%'),
('EL617,threshold27.5%,sufficient local density','performance_elong_good_cls.csv:target_value,composition_fingerprint_1e-3','count verified; +/-1pp13/617,+/-2.5pp41/617;sufficiency undefined'),
('SS4090,BCC2465,FCC2106,IM1616,B2448,Laves207,L12176,Sigma64','data/releases/phase_risk_internal.csv:*_present','verified; multilabel counts not mutually exclusive'),
('phase-label cooccurrence','phase_risk_internal.csv:indicator intersections;plot_fig4_coverage_v4.py:cooc_mat','supported locally; external multiclass papers are contextual not direct proof'),
('multiobjective task-learning advantage','formal Methods3.3;CompositionHardness andLiu publisher evidence','wording risk:separate surrogates,not joint trained model'),
('dataset meets screening input requirements','all release counts and source/label coverage','author-approved interpretation preserved;cannot certify adequacy from size alone whileFig4a biased')]
t.table('SOURCE_TO_CLAIM_MATRIX.csv',[{'claim':c,'source_and_columns':s,'verification_and_boundary':b} for c,s,b in claims])
t.write('README.md','''# Section4.1 final author-text integration and audit

2026-10-28. Pinned author handoff2515c4bb0fbd10b3fe17d0297f39d747c374cfc0. Exact five-paragraph subsection integrated source-first; no language/science reinterpretation. Formal bibliography only fixes corrupted B2 author accents; original-repository baseline receives separately scoped seven-entry checks and historical conflict-marker cleanup. Independent clean codex/s41-final-integration-20261028 branch,stacked on latest accepted PR3 transport baseline. Existing PRs remain unmerged.

**Integration/build complete; scientific-release gate PROVISIONAL.** Figure4a membership/de-duplication bug,EL-density sufficiency,joint-task wording and section-bound float placement remain explicit review issues. No redraw or source/scientific rewrite was authorized; proposals are isolated. Formal and matching exact-PR PDFs20pages,zero fatal/undefined cite/ref/duplicate label/overfullhbox. All pages rendered and reviewed.

Core records:AUTHOR_BASELINE_TEXT_DIFF.md;BIBLIOGRAPHY_EVIDENCE_CHECK.csv;BIBLIOGRAPHY_VERIFICATION_REPORT.md;CROSSREF_IDENTITY_CHECK.csv;SOURCE_TRACE_MAP.csv;SOURCE_TO_CLAIM_MATRIX.csv;FIG4A_MEMBERSHIP_AUDIT.csv;EL_THRESHOLD_NEIGHBORHOOD.csv;WORDING_REPAIR_PROPOSAL.md;FIG4A_REPAIR_PROPOSAL.md;BUILD_QA.md;PDF_QA.md;PROTECTED_AFTER.csv. Full logs,exact handoff,metadata and physical-page maps included. Local-only backups/build scratch ignored and not uploaded.

Changed active formal files:Sections/04_results_discussion.tex4.1 only;bib/references.bib one author field;main_elsevier.pdf and normal auxiliaries;PROJECT_HANDOFF_LOG.md appended action. No Methods/other section/figure/release/experimental/frozen artifact edits.843 protection hashes checked.
''')
# Append a focused recent-action entry to the older transport log without overwriting its history.
T=t.api.T;hp=T/'manuscript/PROJECT_HANDOFF_LOG.md';s=hp.read_text(encoding='utf-8-sig');backup=t.A/'.local_backups/remote/manuscript/PROJECT_HANDOFF_LOG.md';backup.parent.mkdir(parents=True,exist_ok=True)
if not backup.exists():shutil.copy2(hp,backup)
record='- 2026-10-28: Section4.1 author-final integration from pinned handoff2515c4bb0fbd10b3fe17d0297f39d747c374cfc0 completed by subsection only;other sections and Methods3.4/3.5 preserved independently in formal and older original-repository baselines. Seven DOI identities verified;limited metadata and historical empty-side BibTeX marker cleanup audited. Both source-matched PDFs20pages;0fatal/undefined cite/ref/duplicate labels/overfullhbox. Figure4a task membership bias and EL sufficiency/multitask wording remain PROVISIONAL;no redraw or silent author-text changes. FloatBarrier trial rejected for major blank column;Figure4 remains one page after first mention within4.2 flow.843 formal protected hashes checked,no model/data/ranking/figure/experiment edits. Audit:manuscript/workflow_audits/s41_final_integration_20261028/. Independent Draft PR;no existing PR merged.\n\n'
assert '## 14. Recent action log' in s;s=s.replace('## 14. Recent action log\n','## 14. Recent action log\n\n'+record,1);hp.write_text(s,encoding='utf-8',newline='\n')
# Copy this task's audit only; ignore local backups/build scratch/cache.
dest=T/'manuscript/workflow_audits'/t.A.name
shutil.copytree(t.A,dest,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.local_backups','remote_build','__pycache__'))
shutil.copy2(t.A/'remote_build/main_elsevier.pdf',T/'manuscript/latex/main_elsevier.pdf')
assert t.sha(T/'manuscript/latex/main_elsevier.pdf')==remote['pdf_sha256']
print('Build/layout/evidence records finalized, scoped handoff entry and matching exact-PR PDF synchronized.')
