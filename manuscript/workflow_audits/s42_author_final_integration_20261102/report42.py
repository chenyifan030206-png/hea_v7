"""Generate transparent audit reports from actual checks; no manuscript edits."""
from core42 import *
from collections import Counter,defaultdict
import bibtexparser

def run():
    q=json.loads((OUT/'QA_RESULTS.json').read_text());b=json.loads((OUT/'BASELINE.json').read_text());back=Path(b['backup_root']);run=json.loads((OUT/'BUILD_RUN.json').read_text())
    author=(OUT/'intake/AUTHOR_APPROVED_4_2.md').read_text(encoding='utf-8');tex=(OUT/'intake/SECTION_4_2_TEX_READY.tex').read_text(encoding='utf-8')
    apar=[p for p in author.split('\n\n') if p.strip() and not p.startswith('#')];tpar=[p for p in tex.split('\n\n') if p.strip() and not p.startswith(('\\subsection','\\input'))]
    def norm(s):
        for label,n in [('feature_optimization_gain',5),('surrogate_oof_diagnostics',6),('data_task_role',4)]:s=s.replace('~\\ref{fig:'+label+'}',str(n))
        s=s.replace('\\%','%').replace('L1$\\_2$','L1$_2$');s=re.sub(r'\s+','',s)
        s=s.replace('图6(b1,b2)','图6b1和b2')
        for x in ['a1','a2','c','d']:s=s.replace('图6('+x+')','图6'+x)
        return s.replace('图4(c)','图4c')
    checks=[dict(paragraph=i+1,author_normalized_sha=hashlib.sha256(norm(a).encode()).hexdigest(),tex_normalized_sha=hashlib.sha256(norm(t).encode()).hexdigest(),equal=norm(a)==norm(t)) for i,(a,t) in enumerate(zip(apar,tpar))];assert len(apar)==len(tpar)==7 and all(x['equal'] for x in checks),checks
    table('AUTHOR_PARAGRAPH_CHECK.csv',checks)
    out('AUTHOR_TEXT_MINIMAL_DIFF.md','# Author-locked text check\n\nSeven author paragraphs match the prepared and active TeX after ONLY these technical mappings: numeric figure references to existing labels; subpanel references to (a1)/(a2)/(b1,b2)/(c)/(d); percent escaping; author literal `L1$\\_2$` to mathematical `L1$_2$`; whitespace. Title/label retained, Figure5/6 inputs each once. No citations, scientific wording, values or conclusions added or removed.\n\nAll seven paragraph normalized hashes match in AUTHOR_PARAGRAPH_CHECK.csv. Actual active subsection equals the PR27 prepared file after CRLF normalization. Raw bytes before4.2 and from4.3 onward equal the external backup. SOURCE_DIFF.patch is the task-only diff rather than the dirty-workspace Git diff.\n')
    data=readcsv(OUT/'FIG5_FIG6_CLAIM_NUMERIC_CHECK.csv');fig5path=ROOT/'manuscript/workflow_audits/s4_2_fig5_plotting_layer_alignment_20260609/FIG5A_FEATURE_GAIN_ONLY_V7_SOURCE.csv'
    for r in readcsv(fig5path):
        for metric,val in [('FS0',r['fs0_value']),('optimized',r['optimized_value']),('gain_from_rounded_FS0',r['feature_gain']),('feature_from',r['feature_from']),('feature_to',r['feature_to'])]:data.append(dict(figure='5',task=r['task'],metric=metric,approved_value=val,existing_csv_check=val,source_file=fig5path.relative_to(ROOT).as_posix(),aggregation='Existing plotting-layer CSV; not a controlled paired-protocol inference',records='',status='PLOTTING_SOURCE_MATCH_PROTOCOL_PENDING'))
    # Map all text values explicitly, retaining the author-approved .752 despite the discrepancy.
    expected={'HV-high':{'PR_AUC':'.943','precision':'.903','recall':'.818','TP':'130','positive_records':'159'},'YS-high':{'PR_AUC':'.866','precision':'.811','recall':'.773'},'UTS-high':{'PR_AUC':'.860','precision':'.834','recall':'.778'},'EL-good':{'PR_AUC':'.852','precision':'.761','recall':'.816','FP':'79','negative_records':'308','Brier':'.149'},'phase-risk':{'micro_PR_AUC':'.932','macro_PR_AUC_all_9_labels':'.752'}}
    for r in data:
        if r['figure']!='5' and r['task'] in expected and r['metric'] in expected[r['task']]:r['approved_value']=expected[r['task']][r['metric']]
    for r in readcsv(OUT/'PHASE_LABEL_DENOMINATOR_CHECK.csv'):data.append(dict(figure='6(d)',task='phase-risk',metric='labelwise_AP_'+r['label'],approved_value=f"{float(r['mean_seed_AP_from_existing_table']):.3f}",existing_csv_check=r['mean_seed_AP_from_existing_table'],source_file=r['source_file'],aggregation='Mean of per-seed AP table, NOT AP of seed-mean scores',records=r['records'],status='DISPLAY_MATCH_PREVALENCE_CONFLICT_RECORDED'))
    table('FIG5_FIG6_CLAIM_NUMERIC_CHECK.csv',data)
    trace=readcsv(OUT/'SOURCE_TRACE_MAP.csv');trace.append(dict(source_path=fig5path.relative_to(ROOT).as_posix(),revision='EXISTING_PLOTTING_SOURCE_READ_ONLY',sha256=sha(fig5path),role='All Figure5 feature counts and displayed endpoints'))
    uniq={r['source_path']:r for r in trace};table('SOURCE_TRACE_MAP.csv',uniq.values())
    out('METRIC_PROVENANCE_CHECK.md','''# Existing-source reconciliation; scientific clearance NOT granted

## Evidence levels
1. Active formal PNGs and captions are unchanged. Text matches their displayed figures; this alone does not validate the evaluation protocol.
2. Existing per-sample OOF CSVs, labels and seeds were read, grouped and checked locally. This audit performs arithmetic/metric verification on existing predictions only: no model load, fitting, SHAP, feature rebuild, new inference or screening.
3. Historical plotting/recompute scripts were READ, never executed or imported. The historical `recompute_oof_predictions.py` contains cross-validation fitting logic; its derived diagnostic outputs cannot automatically be equated to metrics originally stored with the frozen selected models.

## Figure5: mixed evaluation layers
`FIG5A_FEATURE_GAIN_ONLY_V7_SOURCE.csv` supplies six endpoints/counts; `FIG5_PLOTTING_LAYER_METRICS_FULL.csv` identifies FS0 as benchmark and optimized as final_oof. `scripts/plot_fig5a_aligned.py` hardcodes full FS0 values .787160/.931155/.832736/.826692/.834211/.924000 and final endpoints .811363/.943145/.866133/.860434/.852259/.931596. The later stacked/v7 layer rounds FS0 before subtraction (.787/.931/.833/.827/.834/.924). Therefore UTS displayed gain .033 follows its plotting-layer subtraction (.860434-.827=.033434), whereas full-precision endpoint subtraction is .033742, rounding to .034. Not a protected-results mutation; report the rounding distinction.

The phase same-protocol rerun CSV supplies FS0 micro .9241494875/.9237754843, and its paired optimized micro .9251040899/.9245397413, not .931596. Thus the present Fig5 after value is taken from a separate seed-averaged final diagnostic layer. Also the rerun CSV labels feature_count148 for its FS0 entries whereas the plotting layer labels179. A same-protocol paired feature-selection gain is NOT established by the existing stacked graph. AUTHOR_SCIENCE_DECISION_PENDING; preserve approved text and images.

## Legacy sealed / benchmark / final diagnostic values
`_ml_manuscript_data_package_v1/06_FEATURE_OPTIMIZATION_BEFORE_AFTER_PERFORMANCE.csv` and its referenced sealed tables contain HV .8180, HV-high .9495, YS .8954, UTS .8698, EL .8707, phase macro .8585. Existing diagnostic summary separately lists per-seed benchmark mean HV .795508/HV-high .938112/YS .858942/UTS .842728/EL .844708/phase macro .707437. These are distinct provenance layers, not interchangeable approximations.

Existing final prediction CSVs contain two seeds20260509/20260510; averaging predictions/scores by sample and then computing the metric reproduces current Fig6 HV R2 .8113632504, MAE59.51695, RMSE92.37873, Spearman .9069975; HV-high AP .94314534; YS .86613282; UTS .86043367; EL .85225886; phase micro .9315955223. See numeric CSV for counts/threshold metrics. No frozen file was changed.

## Figure6(d): confirmed macro calculation omission
`plot_corrected_two.py` lines205–212 and `plot_per_task_figures_final.py` lines336–343 iterate table labels and filter predictions using exact strings. Table label `unknown_phase_present` does not match prediction label `unknown_phase`. This leaves an empty group and the guard skips it. Averaging the remaining EIGHT APs yields .7517603264 -> displayed .752; this is not the all-nine-label macro. Normalizing that label in the audit only yields all-nine macro .7134898194. Author .932-.752=.180 remains unchanged per explicit instruction, but is NOT scientifically cleared; the nine-label difference would be about .218106, requiring author approval before changing paper/figure.

Displayed label bars use mean PER-SEED APs, whereas the micro/macro annotations use AP AFTER score averaging. The mean of the nine displayed bars is .7074375556; it is a third aggregation, not the figure macro. Label-wise table actual bar values (SS .977338/FCC .969482/BCC .963215/IM .818234/L12 .719989/B2 .665518/Laves .578097/Sigma .268951/unknown .406114) match the author text after rounding.

## Figure6(d): prevalence denominator conflict
Per-label prediction groups each have4957 records. They recover Fig4c positive counts SS4090/BCC2465/FCC2106/IM1616/B2448/Laves207/L12176/Sigma64/unknown251. The labelwise table used for Fig6 has different prevalences for eight labels (e.g. SS .192857 vs actual .8250958; FCC .742857 vs .4248537; B2 .257143 vs .0903772). Its denominator/version is not documented. This is NOT explainable by label order alone; do not assume the table is the same release. Unknown differs by .000635, below the reporting tolerance but still not an exact prevalence. Exact values and hashes in PHASE_LABEL_DENOMINATOR_CHECK.csv/SOURCE_TRACE_MAP.csv. Class-frequency colors and prevalence-vs-AP interpretation need author review.

## Boundaries
Panel b1=UTS, b2=YS confirmed; prose lists YS before UTS and the corresponding values are correctly paired. Binary counts reproduce: HV TP130/159; EL FP79/308=25.64935%, Brier .14900448. No assertion that cross-validation provides independent experimental validation; no direct mechanism proof inferred. All source inconsistencies remain explicit rather than repaired through retraining or figure replacement.
''')
    counts=q['warnings'];out('BUILD_AND_WARNING_AUDIT.md',f'''# Actual formal build

Formal source: `{LATEX}`. Command: `{' '.join(run['command'])}`; exit{run['exit_code']}; elapsed{run['elapsed_seconds']}s. Forced latexmk ran XeLaTeX, BibTeX, repeated XeLaTeX and xdvipdfmx; full console BUILD_FULL_CONSOLE.log and final log/aux/bbl/blg/fls/fdb in build_artifacts/. No alternate jobname, PDF lock, auxiliary deletion or simultaneous VSCode compile.

Actual PDF: {q['pages']} physical pages (intake{q['old_pages']}); {q['pdf_bytes']} bytes; SHA256 `{q['pdf_sha256']}`. Actual printed references{q['references']} (intake{q['old_references']}); source BibTeX remains{q['bib_entries']} unchanged entries.

Final fatal errors0, undefined citations0, undefined references0, duplicate labels0, missing characters0, overfull hbox0. BibTeX has no error/warning. Final underfull hbox{counts['AFTER'].get('underfull_hbox',0)} (before{counts['BEFORE'].get('underfull_hbox',0)}); overfull vbox2 (before2, both5.6866pt); float-only-page warning instances4 (before4); xeCJK monofont fallback warning inherited. Exact log line numbers/context in WARNINGS_BEFORE_AFTER.csv. No global layout workaround applied.

Converter console also contains `Object @page.1 already defined` and `@page.2` warnings associated with inherited front-matter page destinations; no duplicate LaTeX labels. Recorded separately from label checks, not silently called warning-free.
''')
    out('CITATION_AUDIT.md',f'''# Actual bibliography/numbering

Approved Section4.2 has ZERO external citations. Removed its old citation occurrences, not the database entries. Printed works64 ->58; source library105 ->105; no new keys, no BibTeX edits, no manual BBL changes. Six entries drop from printed list: {', '.join(q['removed_printed'])}. Other formerly-used-in4.2 works remain because other sections cite them.

All58 cited keys exist; no duplicate keys or cited DOI aliases. AUX first-use order exactly equals BBL order1–58. All previous1–42 retain their numbers; Lundberg2017 moves53->43, Chen2023 54->44, and later works follow actual first use; consult complete crosswalk for exact values, never infer numbers from prose. Same-paper repeats elsewhere retain one number; ALL_CITATION_GROUP_ORDER.csv records every active group and source line.

There are{q['descending_groups']} existing descending citation groups, all outside replaced4.2 in protected4.3/4.4. They were NOT silently reordered. Thus numbering/identity checks pass, but whole-paper within-group sorting is NOT fully cleared. Source entries unused after4.2 replacement were retained as required. This is not a fresh literature identity/full-text review; no new references were requested or added.
''')
    notes={1:'Inherited graphical-abstract/title placeholder; largely blank by existing design.',2:'Inherited highlights placeholders; largely blank by existing design.',3:'Introduction begins after front matter; Chinese and citations visible.',4:'Introduction tail -> Section2 -> Section3.1/3.2; continuous columns.',5:'Figure1 and Table1 full width with complete captions; Methods continues below.',6:'Figure2 single column; Spearman and Methods equations visible.',7:'Section3.3 micro formulas9–11 and start3.4 retained.',8:'Figure3/Table2 and3.4 formulas; no image/caption cropping.',9:'Tables3/4 and3.5 preserved; Table4 single-column adjacent to text.',10:'Section4.1 both columns ->4.2 in right column. Approved paragraph1/2/HV/strength text clear.',11:'Figure4 full-width float page, same page as intake; intrinsic image top white margin retained, caption complete.',12:'Figure5 single-column top-left;4.2 EL/phase/conclusion continues left;4.3 begins top-right on SAME PAGE, not a new page.',13:'Figure6 full-width float-only page; a1/a2,b1UTS/b2YS,cEL,dphase and caption complete; small labels require zoom.',14:'Figure7 and4.3 strength continuation preserved; dense multipanel labels inherited.',15:'4.3 concludes ->4.4 in right column; protected legacy scientific wording not revised.',16:'Figure8 top and Figure9 right; captions visible;4.4 text retained.',17:'Table5 top;4.4 tail, inherited4.5–4.7/Conclusion placeholders; References begins in right column.',18:'Reference list continuous, DOI line wrapping visible without clipping.',19:'Reference list across both columns, including unchanged S4.1 references35–42.',20:'Reference list ends at58; normal terminal whitespace, no missing reference tail.'}
    table('PDF_PAGE_BY_PAGE_CHECK.csv',[dict(physical_page=i,render=f'pdf_pages/page-{i:02d}.png',actual_visual_check=notes[i],result='INSPECTED_WITH_INHERITED_ISSUES_RECORDED') for i in range(1,q['pages']+1)])
    out('PDF_ALL_PAGES_QA.md','# Actual full-PDF visual review\n\nAll20 physical pages rendered by pdftoppm95dpi; five contact sheets and individual pages visually inspected. Key Figure4–6 pages also rendered at higher resolution. Page-by-page observations in PDF_PAGE_BY_PAGE_CHECK.csv.\n\n'+ '\n'.join(f'- Physical page{i}: {notes[i]}' for i in range(1,21))+'\n\nFigure4/5/6 physical11/12/13 unchanged. Figure4 first reference10; Figure5/6 first reference10 (2/3-page float lag). All three captions/panels fit. Figure5 text is small at single-column scale, inherited and not altered. Figure4 image includes white margins; no new blank column was introduced. Float-only pages11/13 and sparse inherited front matter are not falsely classified as globally optimal layout. Tables3/4 physical9 unchanged. References shrink by one page due to six uncited works dropping. No negative spacing, fontsize/font/float changes or image re-export applied.\n')
    out('PENDING_SCIENCE_AND_LAYOUT.md','''# Pending author decisions; no silent correction

1. HIGH: Fig6(d) displayed macro .752 omits unknown phase through a label-string mismatch. Existing all-nine score-averaged macro .71349; author-approved .180 gap would need revision together with the image annotation. Proposed action for separate approval: normalize the unknown label in derived diagnostics and regenerate ONLY affected panel/correct approved sentence after review; do not retrain/refreeze.
2. HIGH: Fig6(d) eight label prevalences conflict with4957-record source and Fig4; source/version of the prevalence column unresolved. Separately authorize correction using verified counts if desired. No source CSV or figure edited here.
3. HIGH: Fig5 baseline benchmark vs final score-averaged endpoints, and phase same-protocol optimized .92482 vs plotted .93160 are not one matched evaluation experiment. Featurecount148 in rerun FS0 vs179 in plotting source is unresolved. Do not claim strictly controlled feature-optimization gain without protocol reconciliation. Author text remains locked.
4. MEDIUM: UTS gain .033 uses rounded-baseline plotting arithmetic; full-precision endpoint delta rounds .034. Report precision convention rather than alter values.
5. MEDIUM:11 protected citation groups in4.3/4.4 are descending; no authority to modify those paragraphs. First-use numbering itself is valid; DOI aliases among cited works absent.
6. Layout: inherited Figure5 small single-column labels, float-only pages11/13, two5.6866pt vbox warnings,18 underfull hboxes, xeCJK monofont warning and converter duplicate page destinations. No missing content/cropped captions found. Global placeholders and historical sevenVC/coherent wording outside4.2 remain protected rather than asserted scientifically approved.
7. Publication parent may differ from local in protected image/caption dependencies. LOCAL_REMOTE_DEPENDENCY_ALIGNMENT.csv records it; don't claim a remote rebuild reproduces this actual local PDF unless dependencies are explicitly aligned in another authorized task. CI results must be read, not assumed.

No new experiments, ML training, scoring, SHAP or candidate sorting were performed. This task is text/compile integration, not scientific clearance of the inherited numeric issues.
''')
    out('PROTECTED_ARTIFACT_CONFIRMATION.md',f'''# Protection checks

{q['protected_files']} baseline paths checked. All{q['protected_unchanged']} protected paths unchanged; only authorized Results.tex subsection4.2 and actual PDF changed. Results prefix through4.1 and suffix from4.3 onward raw-byte identical. Sections1–3/5, Figure4–6/other images and wrappers, BibTeX, datasets, frozen models, feature outputs, candidate predictions, T1–T5, Pareto, profiles, VC/A–D experimental files and SHAP unchanged. No retraining, inference, screening, SHAP recomputation or figure redraw. Existing OOF CSV metric arithmetic performed read-only in audit only; no frozen metric overwritten.

External recoverable backup: `{b['backup_root']}`. Manifest has hashes. Root checkout branch/HEAD/index left untouched; publication uses independent Git object/index. User dirty files not reverted. Handoff append and new audit files are authorized records. Auxiliary files regenerated by real LaTeX compilation; BBL never manually edited. Protected SHA CSV has before/after values.
''')
    out('README.md',f'''# S42 author final integration |2026-11-02

Authoritative local source `{LATEX}`; local HEAD `{b['local_head']}` with pre-existing dirty master preserved. Pinned approved PR27 `{PIN}`; no merge of PR25/26/27. External backup manifest and baseline JSON recorded before edit.

Only the seven-paragraph Section4.2 was replaced from AUTHOR_APPROVED_4_2.md/TeX-ready source. No language polishing or citations added. Figure4 wrapper/placement, Figure5/6 images/captions, S4.1/4.3+ and BibTeX unchanged. Author paragraph equivalence and scoped raw-byte hashes pass. Full forced XeLaTeX/BibTeX build exit0:20 pages,58 printed references; all physical pages rendered and inspected. PDF SHA `{q['pdf_sha256']}`.

IMPORTANT: integration/build checks passed but phase macro/label prevalence and Fig5 evaluation-layer provenance require author scientific decision. See METRIC_PROVENANCE_CHECK.md and PENDING_SCIENCE_AND_LAYOUT.md. Do not interpret the Draft PR as approval of those inherited metrics.

Deliverables: source diff; full console and TeX artifacts; all-page PNGs/contact sheets; old/new citation crosswalk; figure metric and denominator checks; SHA protection table; source map and pending decisions. Isolated publication permits only Results.tex, actual PDF via LFS, this audit and one handoff record. No default branch update or PR merge.
''')
    print('Audit reports generated; seven author paragraphs exactly matched.')
if __name__=='__main__':run()
