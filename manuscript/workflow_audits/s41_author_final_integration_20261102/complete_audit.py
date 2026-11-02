"""Generate source maps and bounded scientific review; no manuscript mutations."""
from core24 import *
from verify_sources import DOIS
import pandas as pd,bibtexparser,difflib
def run():
    q=json.loads((OUT/'QA_RESULTS.json').read_text())
    submitted=(OUT/'intake/AUTHOR_4_1_AS_SUBMITTED.md').read_text(encoding='utf-8').strip().split('\n\n')[1:]
    prepared=(OUT/'intake/SECTION_4_1_TEX_PREPARED.tex').read_text(encoding='utf-8').strip().split('\n\n')
    prepared=[x for x in prepared if not x.startswith('\\subsection') and not x.startswith('\\input')]
    assert len(submitted)==len(prepared)==5
    maps=[]
    for n,(a,b) in enumerate(zip(submitted,prepared),1):
        for tag,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
            if tag!='equal':maps.append(dict(paragraph=n,change=tag,author_fragment=a[i:j],tex_fragment=b[k:l],scope='PR24 prepared-copy normalization; no additional prose edits',status='APPLIED_EXACT_PREPARED_COPY'))
    maps.extend([dict(paragraph=0,change='heading_and_label',author_fragment='### 4.1 Data adequacy and task-role support',tex_fragment='\\subsection{Data adequacy and task-role support}; \\label{subsec:data_task_role}',scope='Active subsection heading/label retained',status='ALREADY_APPLIED'),dict(paragraph=1,change='figure_input',author_fragment='',tex_fragment='\\input{figures/fig4/fig4_data_task_role}',scope='Existing single input retained',status='ALREADY_APPLIED')])
    table('AUTHOR_TEXT_SOURCE_MAP.csv',maps)
    stats=[];files=['performance_hv_regression.csv','performance_hv_high_cls.csv','performance_ys_high_cls.csv','performance_uts_high_cls.csv','performance_elong_good_cls.csv','phase_risk_internal.csv'];thresholds=[None,586,1170,1344,27.5,None]
    traces=readcsv(OUT/'SOURCE_TRACE_MAP.csv')
    for name,threshold in zip(files,thresholds):
        p=ROOT/'data/releases'/name;df=pd.read_csv(p);atomic=df.filter(regex='^at_frac_')
        r=dict(source=p.relative_to(ROOT).as_posix(),sha256=sha(p),records=len(df),exact_full_atomic_vector_distinct=len(atomic.drop_duplicates()),canonical_formula_distinct=df['canonical_formula'].nunique(),threshold=threshold if threshold else '',positive_count='',positive_percent='',median='',minimum='',maximum='')
        if 'target_value' in df:
            x=pd.to_numeric(df['target_value'],errors='coerce');r.update(minimum=x.min(),maximum=x.max(),median=x.median())
            if threshold:
                r.update(positive_count=int((x>=threshold).sum()),positive_percent=100*(x>=threshold).mean())
        stats.append(r);traces.append(dict(source_path=r['source'],revision='FROZEN_READ_ONLY',sha256=r['sha256'],used_for='Verify author-submitted task counts, thresholds and composition counting definition'))
    phase=pd.read_csv(ROOT/'data/releases/phase_risk_internal.csv')
    table('INTERNAL_TASK_VALUE_CHECK.csv',stats)
    table('PHASE_LABEL_VALUE_CHECK.csv',[dict(column=c,count=int(phase[c].sum()),percent=100*phase[c].mean(),records=len(phase)) for c in ['SS_present','BCC_present','FCC_present','IM_present','B2_present','Laves_present','L12_present','Sigma_present','unknown_phase']])
    values={r['source'].split('/')[-1]:r for r in stats}
    assert values['performance_hv_regression.csv']['exact_full_atomic_vector_distinct']==377
    assert values['performance_uts_high_cls.csv']['exact_full_atomic_vector_distinct']==238
    assert values['phase_risk_internal.csv']['exact_full_atomic_vector_distinct']==2563
    old=readcsv(ROOT/'manuscript/workflow_audits/s41_local_final_build_20261102/DOI_CLAIM_JIF_AUDIT.csv')
    scopes={r['key']:r for r in old}
    scopes.update({
    'Rickman2018_ParallelCoordinates':dict(evidence_grade='FULLTEXT_CONFIRMED',exact_locator='Publisher Results: Parallel coordinates and correlations; Figs.2-4, Table1',claim_supported='Parallel coordinates place multidimensional material properties on shared axes and reveal group contrasts.',limitation='25 elemental metals and 25 ceramics; normalization by a nickel reference. Does not validate this project quantile normalization or six task memberships.',publication_type='ORIGINAL_RESEARCH',jif_2025='13.1',jif_status='OFFICIAL_2025_VERIFIED',jif_source='https://www.nature.com/nature-portfolio/about-journals/journal-metrics?error=cookies_not_supported'),
    'Rickman2019_MaterialsInformaticsHEA':dict(evidence_grade='FULLTEXT_CONFIRMED',exact_locator='Publisher Results: Parallel coordinate plot and correlation analysis; Fig.1, Methods: alloy fabrication',claim_supported='Parallel-coordinate plots compare normalized alloy descriptors, phase categories and hardness in an HEA dataset.',limitation='82 HE alloys, normalized to CoCrFeNiCu; 7 arc-melted validation alloys. Neither HEA_v7 data nor proof of task-specific quantile statistics.',publication_type='ORIGINAL_RESEARCH',jif_2025='18.1',jif_status='OFFICIAL_2025_VERIFIED',jif_source='https://www.nature.com/nature-portfolio/about-journals/journal-metrics?error=cookies_not_supported')})
    entries=bibtexparser.loads((LATEX/'bib/references.bib').read_text(encoding='utf-8')).entries;by={e['ID']:e for e in entries}
    md=readcsv(OUT/'VERIFIED_METADATA.csv');rows=[]
    for r in md:
        k=r['key'];e=by[k];d=scopes[k]
        assert e['doi'].lower()==r['doi'] and e['year']==r['year'] and e['volume']==r['volume']
        assert e['pages'].replace('--','-')==r['pages']
        assert re.sub(r'[^a-z0-9]','',e['title'].lower())==re.sub(r'[^a-z0-9]','',r['title'].lower())
        sentence=next(p for p in prepared if k in p)
        limitation=d['limitation']
        verdict='SUPPORTED_WITH_STATED_SCOPE'
        if k in ['He2025_BCCFCC_RHEA','Zhao2024DescriptorPhaseMap']:
            verdict='INDIRECT_SUPPORT_FOR_SYSTEM_SPECIFIC_CLAIM; AUTHOR_DECISION_PENDING'
            limitation+=' Broad phase-selection precedent only; neither paper directly proves ordered-phase/intermetallic competition in this exact Al/Ti coating dataset.'
        if k in ['CompositionHardnessHEA2023','Zhang2025_ElementalNumericHEA']:
            verdict='PARTIAL_ML_PRECEDENT; INTERNAL_TASK_ROLES_HAVE_OWN_SOURCE'
        rows.append(dict(r,exact_author_paragraph=sentence,evidence_grade=d['evidence_grade'],evidence_locator=d['exact_locator'],claim_supported=d['claim_supported'],limitation=limitation,support_verdict=verdict,publication_type=d['publication_type'],jif_2025=d['jif_2025'],jif_status=d['jif_status'],jif_source=d['jif_source'],metadata_action='ADD_VERIFIED_MISSING' if k.startswith('Rickman') else 'REUSE_UNCHANGED',chapter13_overlap='NO'))
        traces.append(dict(source_path=r['crossref_url'],revision='VERIFIED_2026-11-02',sha256=sha(OUT/'.local_sources'/(k+'_crossref.json')),used_for='Live publisher-deposited identity/metadata verification'))
    table('CLAIM_CITATION_EVIDENCE.csv',rows);table('SOURCE_TRACE_MAP.csv',traces)
    out('SCIENTIFIC_TEXT_REVIEW.md','''# Scientific decisions retained for the author

Status: SOURCE_INTEGRATED / PDF_COMPILED; AUTHOR_SCIENCE_DECISION_PENDING.

## Closing interpretability claim
EXACT_CLAIM: “并评估各项任务数据集的数值特征，合理确定了阈值，提高模型的专注度和可解释性。”

SUPPORT_STATUS: INSUFFICIENT_FOR_COMPARATIVE_INTERPRETABILITY_GAIN. Section3.1 defines the task thresholds. Section4.2 reports feature-subset OOF comparisons, not an ablation of label thresholds or an interpretability metric. Section4.3 offers post-hoc SHAP attribution, not a before/after test showing that the threshold choices improved interpretability. The Figure4 distributions alone cannot establish such a gain. No training, SHAP computation or metric creation was performed.

RECOMMENDED_MINIMAL_CHANGE (NOT APPLIED): replace only “提高模型的专注度和可解释性” with “明确了各任务的预测目标和筛选作用”. The author-approved original sentence remains verbatim in the formal source and actual PDF.

## Phase precedent scope
He2025 concerns refractory BCC/FCC dual solid solutions; Zhao2024 provides phase maps distinguishing solid solutions, intermetallics and FCC/BCC categories. They support a phase-selection method precedent. They do not directly establish the exact Fe–Co–Ni–Cr–Al–Ti ordered-phase competition asserted by the final sentence in paragraph4. Suggested review-only refinement: cite these sources after a general phase-selection statement and retain the specific task-role inference as this project's own bounded interpretation. No sentence or citation was silently changed.

## Nominal composition count definition
The submitted 377/238/2563 values are reproduced by exact distinct rows across ALL release at_frac_* columns, without rounding or tolerance. Canonical-formula counts for HV/UTS/phase are 377/238/1670; phase fingerprints at 1e-3 give1588. Thus2563 is an exact released-vector count, sensitive to floating precision, not a tolerance-deduplicated chemical identity count. The six-axis projected/rounded counts used in the old figure audit are another definition and must not be substituted. Author wording and numbers remain unchanged; define the counting rule before final scientific sign-off.

## Figure4a version
Current local fig4.png SHA256 ae7c8a3c7b6148e145357673687bb0a80a7df2bd30cbd3f7c5417898137e1792 differs from the older audited image c19a94beb6b19e277ca6c3e74f266dfb6d8582bd5ef63f266dac4f5de2955889. It predates this task and contains six task legend entries and visible colored summary tracks. Therefore the historical missing-EL plot bug must not be falsely declared present or fixed in this newer image. The corresponding new generator/manifest was not found. FIG4A_SOURCE_PROVENANCE_PENDING: verify per-task membership, normalization and Q25–Q75 values from its actual generator before scientific sign-off. No formal image replacement or pixel edit was performed.

## Layout decision
Actual Figure4 is physical p18 after first reference on p10. Figure5/6 are p19/p20, Table3/4 p9. One new Float-too-large warning is3.68805pt; two output vbox warnings are5.6866pt. The full figure and caption remain visible, but the delayed float queue and sparse p19/p23 are material reading defects. Task instructions explicitly reserve image/float changes for separate approval. Suggested wrapper-only future correction: retain width=\\textwidth, add a bounded total height with keepaspectratio and compare actual float placement; tune from measured caption height, not negative spacing. NOT APPLIED. Do not describe this build as layout-cleared.

## Remaining access/metric gates
Li2023 JAC and Zhao2024 RSC full texts were not retrieved. Their official publisher abstracts were checked; grade ABSTRACT_CONFIRMED, not FULLTEXT_CONFIRMED. JAC official2025 JIF remains PENDING; no value was invented. Six Nature-family full-text sources were read. SmallDataMaterialsML2023 is a review and Borg2020 a data descriptor, accurately labeled rather than misrepresented as ordinary experimental articles.
''')
    out('BUILD_COMMANDS_AND_STATUS.md',f'''# Actual formal compilation

Working directory: `{LATEX}`

Command: `latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex`

Actual unified build exit code:0. Latexmk ran BibTeX, XeLaTeX reruns and xdvipdfmx; final targets up to date. No alternate jobname, auxiliary deletion or reader-lock bypass. The Windows write handle was available after the build. Complete final TeX/BibTeX logs and AUX/BBL/FLS/FDB are archived alongside this report. No manual BBL edit.

Actual PDF: {q['pages']} physical pages, {q['pdf_bytes']} bytes, SHA256 `{q['pdf_sha256']}`. Baseline20 pages and SHA2568f42b92e345c3dd04d1c01b2432b574c943b68fb1e3fe865db7b5a33df24aeef; rebuilt actual file differs. Printed references64; library entries105. All eight S4.1 citations are35–42 in first-use order. New references are37/38.

Fatal errors0; undefined citations0; undefined references0; duplicate labels0; missing characters0; overfull hbox0; BibTeX warnings/errors0. Underfull hbox18->20. Overfull vbox2->2 (current5.6866pt twice). Float-too-large0->1 (3.68805pt). Existing xeCJK monospaced-family warning persists. Perl locale fallback is environmental. xdvipdfmx emitted duplicate page-anchor object warnings for the inherited front matter; no duplicate LaTeX labels. These were not hidden by unrelated changes.

See WARNINGS_BEFORE_AFTER.csv for log line numbers and contexts. PDF layout has unresolved delayed floats; build success does not imply scientific/layout sign-off.
''')
    out('README.md',f'''# Author-approved Section4.1 final integration (2026-11-02)

Source: PR24 at `{PIN}`. The five author paragraphs and prepared TeX were read in full. Only S4.1 in the latest local formal source was replaced; the active section equals the prepared copy exactly. Existing S4.2–4.7 suffix and Sections1–3/5 are byte-identical. Figure4 input retained once; image/wrapper unchanged. Added only the two publisher/Crossref-verified Rickman2018/2019 entries; six earlier keys reused; no DOI/key duplication.

Formal local backup under .local_backup is excluded from publication.1491 hashes were checked:1488 unchanged and3 authorized targets changed (S4.1 source, BibTeX, PDF). The original dirty workspace HEAD and index remain unchanged. No figure regenerated, data edited, model fit, SHAP recomputed, ranking/profile/VC change or PR merge.

Real build:23 pages,64 printed references,105 library entries. Eight S4.1 numbers35–42. Zero fatal/undefined/duplicate-label/missing-character/overfull-hbox/BibTeX errors. Full-page renders and exact warning deltas accompany the audit.

OPEN SCIENTIFIC GATES: author's original interpretability-improvement claim retained pending decision; two phase precedents are indirect for the exact Al/Ti system; exact unrounded vector composition counts differ from canonical identity counts; current Figure4a generation provenance remains unverified. Two full-text access gaps and official JAC2025 JIF remain explicit.

OPEN LAYOUT GATE: Figure4 floats to physical p18 (first referencep10), Figure5/6 p19/p20. No clipping observed, but delayed floats and sparse float pages are NOT cleared. Separate wrapper-layout correction proposed, not applied under this task's explicit default. See SCIENTIFIC_TEXT_REVIEW.md and PDF_PAGE_QA.md.

Publication uses a new child Draft PR; earlier PRs remain unmerged. Only authorized source, missing BibTeX, actual PDF via LFS, this audit and one handoff bullet are published. Older remote image dependencies may differ from current local protected images; report this reproducibility limitation without overwriting them.
''')
    print('Source maps, eight claim audits, numeric checks and bounded decisions written',flush=True)
if __name__=='__main__':run()
