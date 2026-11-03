"""Freeze audit findings, explicit open specimen gates, and source protection."""
from reconcile_core import *
from build_registration import rel

def run():
    count=json.loads((OUT/'RECONCILIATION_COUNTS.json').read_text());plan=readcsv(OUT/'ORIGINAL_SYNC_DECISION_MANIFEST.csv');adds=[r for r in plan if r['sync_action']=='ADD_ORIGINAL'];cards=readcsv(OUT/'AD_COMPLETE_TRACEABILITY.csv')
    # Every original will be transported as its exact bytes, never a generated contact preview.
    assert len(adds)==98 and all(int(r['local_bytes'])<50*1024*1024 for r in adds)
    for r in adds:assert sha(ROOT/r['path'])==r['local_sha256']
    # Confirm the one remote-only byte-distinct item is not silently relabelled A-D.
    remote=readcsv(OUT/'REMOTE_EXPERIMENT_MANIFEST.csv');unique=[r for r in remote if r['status']=='REMOTE_ONLY_DISTINCT_CONTENT']
    assert len(unique)==1 and unique[0]['path'].endswith('/G1-0.tif')
    out('REMOTE_ONLY_HISTORY.md','''# Remote-only history retained

56 remote-only paths:50 are byte-identical to a current local alias;5 are newline-equivalent legacyA/B tensile/derived CSV/RTF paths;1 is a byte-distinct G1-0.tif outside A-D. All56 are inherited unchanged, with their remote Git blob and content SHA256 in REMOTE_EXPERIMENT_MANIFEST.csv. No historical path is deleted or written over. G1 is not reassigned to A-D. The five newline-equivalent aliases are not independent experiments.

147 local-only paths are not147 missing independent experiments:58 already have byte-identical remote content and5 have only a newline-equivalent remote alias.84 have content not present remotely. Upload decisions separately distinguish original acquisitions, derivative figures/PSD, duplicate archives and theOffice lock file. A new canonical path may therefore be an alias rather than new physical evidence.
''')
    out('NORMALIZED_HASH_PROTOCOL.md','''# Byte-preserving newline reconciliation

349 localfiles versus258 pinned Git-treefiles;202 samepaths,147local-only,56remote-only.184 samepath contents are byte-identical. All18 size differences are **exactly** explained by CRLF-to-LF replacement; normalizedSHA256 equal. No samepath content conflict remains.

Raw SHA256, size and Git blobSHA1 are retained. Text normalization is an in-memory comparison only: bytes.replace(b"\\r\\n",b"\\n"). No re-encoding, BOM removal, whitespace stripping, delimiter conversion, Unicode normalization or numeric parsing is applied. UTF8 and GB18030 recognition supports legacy CSV. AB.doc is ANSI RTF (header{\\rtf), not a binary Office document; it also differs only by line endings. Binary TIFF/raw/BRML/Office containers are never newline-normalized. The initial UTF8-only pass marked two legacy files unresolved; native encoding/RTF inspection and byte-level equality subsequently closed both. No originals or existing remote blobs were rewritten.

Remote bytes were verified against their exact Git blob objectID before SHA256. A matching local raw or normalized content can supply identical Git blob bytes without a duplicate download; other blobs were fetched and hashed. LFS pointers, if encountered, are identified separately from payloads. No new original in this release exceeds50MiB, so no newLFS object/attributes are required.
''')
    table('PENDING_DECISION_LEDGER.csv',[
        dict(id='G01',subject='A fixed middle-layer10',status='OPEN',evidence='20 registered valid A points; first10 mean376.770 reproduces historical summary',decision_needed='Identify intended original spatial point group from existing records; do not select by mean',blocked_claim='A fixed10 middle-layer SD/source closed',new_experiment_requested='NO'),
        dict(id='G02',subject='B fixed middle-layer10',status='PARTIAL',evidence='10 valid plus5 preexisting edge-excluded values recovered',decision_needed='Match existing position overlay/point IDs; exclusions unchanged',blocked_claim='Exact10 positions physically registered',new_experiment_requested='NO'),
        dict(id='G03',subject='C/D hardness raw10 andSD',status='OPEN',evidence='Existing PPT summary only; all nativeDOCX/XLSX/archive/PPT sources searched here contain no identified point list',decision_needed='Provide location/index of already-completed instrument record if it exists elsewhere; no synthesis or image estimates',blocked_claim='Numerical SD or verified n10 for C/D',new_experiment_requested='NO'),
        dict(id='G04',subject='Cross-modal physical coupon identity',status='OPEN',evidence='A1/A2/B1/B2/C1/C2/CT/D1/D2/DT family names across dates, no unique coupon ledger',decision_needed='Confirm original batch/coupon and cut-position correspondence from existing records',blocked_claim='All modalities from the same specific tensile specimen',new_experiment_requested='NO'),
        dict(id='G05',subject='B/C1atFe-toCo causal isolation',status='NOT_ESTABLISHED',evidence='Nominal1at perturbation; native ROI Wt% varies in Ti/Ni/Cr as well',decision_needed='Review existing actual composition/ROI/state mapping before causal sentence',blocked_claim='Mechanical difference caused solely by nominal Fe-Co substitution',new_experiment_requested='NO'),
        dict(id='G06',subject='Four-way equal-scale fracture set',status='PARTIAL',evidence='AB500x20um; CD200x50um are separate matched pairs',decision_needed='Review already-existing registered views; no fabricated common field or scale conversion',blocked_claim='Quantitative four-alloy fracture fraction comparison',new_experiment_requested='NO'),
        dict(id='G07',subject='Direct mechanism chain',status='AUTHOR_REVIEW_PENDING',evidence='L3/L4 literature index plus unchanged original experimental fields',decision_needed='Approve observations and admissible mechanism hypotheses before4.3-4.5 writing',blocked_claim='B2-induced cleavage, quantified dislocation/HDI or coherent precipitation established inA-D',new_experiment_requested='NO')])
    pri=[r for r in adds if any(t in r['path'] for t in ['20261014-DUAN','XRD CD','拉伸测试（江西）'])]
    table('PRIORITY_ORIGINAL_SYNC_MANIFEST.csv',pri)
    trace=[]
    for p in sorted((OUT/'pr31_intake').glob('*')):trace.append(dict(source_path=rel(PRIOR/p.name),source_type='PINNED_PR31_REQUIRED_FILE',sha256=sha(p),used_for='Full requested intake; exact pinned Git blob verified',modified='NO'))
    for name in ['VERIFIED_PAPERS_30PLUS.csv','EXACT_CLAIM_TO_PAPER.csv','FIG7_TASKWISE_RANK_DIRECTION.csv','FIG7_GLOBAL_LOCAL_SHAP_LINKS.csv','PHASE_LABELWISE_EXISTING_TOP10.csv','L3_L4_FIGURE_EXCERPT_LEDGER.csv','SOURCE_TRACE_MAP.csv','ADDITIONAL_NATIVE_SECTION_SURVEY.csv']:
        p=PRIOR/name;trace.append(dict(source_path=rel(p),source_type='PR31_EXISTING_EVIDENCE',sha256=sha(p),used_for='Reuse graded evidence; no new model/SHAP calculation',modified='NO'))
    for r in readcsv(OUT/'LOCAL_EXPERIMENT_MANIFEST.csv'):trace.append(dict(source_path=r['path'],source_type='LOCAL_ORIGINAL_OR_EXISTING_DERIVATIVE',sha256=r['sha256'],used_for='Bidirectional exact-byte inventory; role/upload decision separately registered',modified='NO'))
    for n in ['CURRENT_EXPERIMENTAL_DATA_V1.csv','EXCLUDED_MEASUREMENTS_V1.csv']:
        p=ROOT/'manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720'/n;trace.append(dict(source_path=rel(p),source_type='EXISTING_USER_MEASUREMENT_REGISTER',sha256=sha(p),used_for='Recover all valid/excluded A/B values unchanged; not instrument spatial index',modified='NO'))
    p=Path('C:/Users/user/Desktop/汇报ppt/10.08.pptx');trace.append(dict(source_path=str(p),source_type='EXISTING_NATIVE_PRESENTATION',sha256=sha(p),used_for='Read all native slide XML; no embedded hardness worksheet/chart exists',modified='NO'))
    frozen=ROOT/'reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv';columns=['O1_hardness_benefit','O2_strength_threshold','O3_ductility_safety','O4_phase_safety','O5_applicability_boundary']
    with frozen.open(encoding='utf-8-sig',newline='') as f:
        selected={r['candidate_id_or_row']:r for r in csv.DictReader(f) if r['candidate_id_or_row'] in {c['candidate_id'] for c in cards}}
    checks=[]
    for c in cards:
        r=selected[c['candidate_id']]
        for e in ['Fe','Co','Ni','Cr','Al','Ti']:
            nominal=float(re.search(e+r'(\d+(?:\.\d+)?)',c['nominal_at_percent'])[1]);assert float(r[e])==nominal
        assert all(abs(float(c[f'T{i+1}'])-float(r[k]))<1e-14 for i,k in enumerate(columns))
        checks.append(dict(alloy=c['alloy'],source_path=rel(frozen),source_sha256=sha(frozen),candidate_id=c['candidate_id'],**{f'T{i+1}':r[k] for i,k in enumerate(columns)},pareto_front_rank=r['pareto_front_rank'],domain=r['OOD_warning'],nominal_composition_matches=True,score_values_match=True,run_or_recalculation='NONE; read frozen rows only'))
    table('FROZEN_AD_ROW_RECHECK.csv',checks);trace.append(dict(source_path=rel(frozen),source_type='FROZEN_PRIMARY_CANDIDATE_ROWS_READONLY',sha256=sha(frozen),used_for='Exact A-D nominal and T1-T5/rank/domain row verification; no calculations overwritten',modified='NO'))
    table('SOURCE_TRACE_MAP.csv',trace)
    # Review Markdown uses original unchanged PNG member files, not rasterized montages.
    panels=['# Original-pixel review candidates','', 'All full fields retain native pixel values and footers. Matched scale does not establish matched depth, preparation or physical coupon. HTML display and Markdown are review layouts only, not replacements for native files.','']
    groups=collections.defaultdict(list)
    for r in readcsv(OUT/'REVIEW_CANDIDATE_PIXEL_PROVENANCE.csv'):
        if r['group']!='EDS_native_media':groups[r['group']].append(r)
        elif r['package_member']=='media/image3.png':groups['EDS_native_local_overviews_NOT_COMMON_SCALE'].append(r)
    for group,rs in groups.items():
        panels+=['## '+group,'']
        for i in range(0,len(rs),2):
            pair=rs[i:i+2];panels+=[' | '.join(r['title'] for r in pair),' | '.join('---' for r in pair),' | '.join(f'![{r["title"]}](review_candidates/{Path(r["candidate"]).name})' for r in pair),'']
    out('CANDIDATE_PANEL_GROUPS.md','\n'.join(panels))
    out('VISUAL_QA.md','''# Actually inspected image candidates

Current task visually inspected10 full-rasterSEM images:four200x50um sections, B/C3kx3um local sections, AB500x20um fracture fields and CT/DT200x50um fracture fields. Four nativeEDS image3 line-location overviews were also actually viewed. Other extracted EDS channels retain original member bytes and are supplied as source media, not claimed as newly quantitatively interpreted.

Section200x scale footers were read: A15July200x50um, B15July200x50um, C14October200x50um, D14October200x50um. A/C/D show directional channels/relief and dark pits; B shows more branched etched contrast in this field. This is descriptive, not a measured average cell size or phase percentage; etch/date/depth differ.

October B2-5/C2-3 footers both3kx3um. Both contain dark channel/pit relief; C has elongated opened relief in this selected field. It is not proved to be a pore, crack, B2 phase or a representative population statistic. AB fracture views both500x20um show fine depression/ridge textures and larger cavities. CT/DT both200x50um show distinct ridge/relief distributions; do not convert them to AB's magnification or declare cleavage purely from facets.

The four EDS line-location images have an original yellow scan segment but lack a retained readable physical scale in the embedded crop. They are therefore grouped as **uncalibrated source overviews**, not a same-scale four-way comparison. Original native report/member linkage retained. No crop/resize/contrast/filter/annotation altered any source. TIFF-toPNG copies verify exact mode, dimensions, pixel-array bytes and palette; DOCX media copies verify byte identity. Original footers retained. Review browser fitting does not change the saved pixels.
''')
    out('README.md',f'''# A-D experimental provenance reconciliation

Date2026-11-03. Parent PR31 pinned at`{PIN}`. This task reconciles experimental file completeness and specimen provenance only; no manuscript editing, build, models, screening, SHAP calculation or new experiment.

## What was actually resolved

- Local349 versus pinned remote258;147 local-only /56remote-only /202shared paths, exactly reproducing the reported path counts.
-184 sharedpaths byte-identical;18 newline-only differences, includingGBK legacyCSV andANSI-RTF masquerading as.doc. Raw and normalized hashes retained; no original rewritten. No same-path scientific-content conflict.
-Local-only content categories:58 byte-identical remote aliases,5 newline-equivalent aliases,84 distinct content items. Remote-only:50 identical aliases,5 newline-equivalent aliases,1distinctG1nonA-D field. No remote path removed.
- Additively publish98 original evidence paths ({sum(int(r['local_bytes']) for r in adds):,} bytes), including{len(pri)} priority paths. Preserve parent blobs. No uploaded original>=50MiB; no newLFS required. Two archives'35members all have byte-identical extracted counterparts.46derived files deferred;1Office lock excluded. See per-file decision manifest.
- RecoverA20 andB10 validHV0.2points plus5preexistingBedge-excluded points. A20mean378.935,SD8.324236965; B10mean472.6,SD3.186778241. Do not relabel A20 as fixed10. C/D original10points/SD still unlocated, not estimated.
- Full A-D source/family/position/coupon table and original-pixel candidates; exact physical specimen chain remains incomplete. NominalVC/family mapping is preserved, not evidence of identical coupons across dates.
- Reuse PR31 graded papers for one-to-one model/experiment/mechanism indexing; L1/L2 kept outside verified-fulltext mechanism index. No external mechanism treated as observedA-D causality.

## Read and source data

All six specifically requestedPR31files read in full and Gitblob-verified (pr31_intake/). Read current projectAGENTS/handoff/planning/writing rules, citation-evidence and scientific-visualization rules; latest handoff overrides obsolete coherent-precipitation assumptions. Local and remote manifests, nativeDOCX/PDF/XLSX/PPT/archive content, existingHVregisters, originalSEM/EDS/XRD/tensile files, PR31Fig7/literature registries used. SOURCE_TRACE_MAP.csv records exact paths/hashes.

## Main outputs

`BIDIRECTIONAL_RECONCILIATION.csv`, raw/normalized manifests, archive reconciliation, per-file sync decisions;`AD_COMPLETE_TRACEABILITY.csv`, source links, alias-collision ledger, native report identities; recovered valid/excludedHVpoint tables;`CANDIDATE_PANEL_GROUPS.md` and`review_candidates/INDEX.html` with unchanged fields;`ONE_TO_ONE_MODEL_EXPERIMENT_MECHANISM_INDEX.csv`;`PENDING_DECISION_LEDGER.csv`; BC perturbation review; protection hashes.

## Stop condition and assumptions

Do not claim full A-D physical coupon registration, verified C/D SD or a uniquely established damage mechanism. No source file is invented, overwritten or rejected because its value is inconvenient. All experiments treated as completed; unresolved issues are provenance/interpretation of existing material, not instructions to repeat experiments. User/independent author review required before4.3-4.5writeback. DraftPR only; no merge.

## Work logging

All new results and handoff/status records stay here; original manuscript/handoff/registry remain hash-protected. `TASK_HANDOFF.md` is the scoped audit-local work log. No formalTeX/BibTeX/PDF writes or compilation.
''')
    out('TASK_HANDOFF.md',f'''# Audit-local task handoff

2026-11-03: experimental source completeness and A-D registration audit executed fromPR31`{PIN}`. Bilateral349/258 counts closed;18newline-only sharedpath differences.98original paths prepared for additive privateGitHub synchronization; no historical remote deletions. Existing A/B valid and excluded hardness points recovered; C/Dpoint lists/SD and cross-modal coupon identity not closed. Original-pixel review groups and graded model-experiment-mechanism index supplied. Formal manuscript/model/score/ranking/figures/data untouched; no build or new experiment. Stop for author review. No directory role change. Audit-local handoff used to preserve the narrow new-audit-only scope and current formal-source hashes.
''')
    out('PROTECTED_ARTIFACT_CONFIRMATION.md','''# Protected boundaries

No datasets or original experimental files modified. No frozen model, feature subset, candidate prediction, T1-T5 score, Pareto rank, reference profile or validation composition modified. No SHAP source or result changed/recomputed. No model retraining or screening. No formalTeX/BibTeX/PDF or formal figure modified; no compilation. No new/simulated/selected indentation values. Original local checkoutHEAD/index not used for a commit or switched/reset. Remote original additions are byte-for-byte copies only; inherited remote paths preserved. All decisions and uncertainty explicit; no mechanism conclusion promoted into formal prose.
''')
    protected=[]
    for r in readcsv(OUT/'PROTECTED_BEFORE.csv'):
        p=Path(r['path']);p=p if p.is_absolute() else ROOT/p
        after=sha(p) if p.exists() else 'MISSING';protected.append(dict(**r,sha256_after=after,unchanged=after==r['sha256_before']))
    table('PROTECTED_HASHES.csv',protected);assert all(r['unchanged'] for r in protected)
    baseline=json.loads((OUT/'BASELINE.json').read_text());assert command(['git','rev-parse','HEAD']).strip()==baseline['head'];assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==baseline['index_sha256']
    out('VALIDATION_REPORT.md',f'''# Validation before publication

PASS: all six requiredPR31files pinned and fully read;349local/258remote fulltree reconciled;18samepathCRLFonly;98original additions hashchecked, each<50MiB; all35archive members exist extracted; no Office lock admitted; no remote replacement/deletion planned. A20/B10valid plusB5historic exclusions retained; no C/Dpoints fabricated. Native review candidate pixel-array/member-byte equality verified. {len(protected)} protected files hash-identical. OriginalHEAD and index-stage bytes unchanged. No formal build (explicitly prohibited).

OPEN not hidden: physical coupon/depth mapping, C/DrawHV10/SD, A intendedfixed10 spatial group, EDS actual-vs-nominalunit/ROI comparability, no registered four-way same-highmag fracture set. These block causal closure, not uploading authentic existing evidence.
''')
    print(json.dumps(dict(original_additions=len(adds),priority_additions=len(pri),protected=len(protected),mechanism_edges=len(readcsv(OUT/'ONE_TO_ONE_MODEL_EXPERIMENT_MECHANISM_INDEX.csv')),candidates=len(readcsv(OUT/'REVIEW_CANDIDATE_PIXEL_PROVENANCE.csv')))),flush=True)

if __name__=='__main__':run()
