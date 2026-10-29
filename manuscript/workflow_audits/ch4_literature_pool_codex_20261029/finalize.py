"""Generate planning audit tables and verify protected sources stay unchanged."""
from research import *
from evidence_review import EVIDENCE
import bibtexparser, subprocess

def main():
    lib=read(OUT/'VERIFIED_LIBRARY.csv');byid={r['id']:r for r in lib};ex=read(OUT/'CH1_3_EXCLUSION_34.csv');keys={r['key'] for r in ex}
    t=(ROOT/'manuscript/latex/sections/04_results_discussion.tex').read_text(encoding='utf-8')
    alternatives={
        'Alvi2025_UncertaintyAwareHEA':('C01','Compiled-property coverage and missing context; not the same multitask algorithm'),
        'Liu2025_MLCladdingStrengthDuctility':('C01','Data provenance only; do not substitute for the specific laser-clad experimental example'),
        'Li2016_TRIPHEA':('A04','Only cellular segregation/dislocation work hardening; cannot replace a TRIP claim'),
        'Varvenne2016_StrengtheningFCC':('C10','Only descriptor attribution analogy; no substitute for the FCC solid-solution strengthening theory'),
        'Li2019_LCOStrengthening':('A04','Cellular segregation and dislocations; not evidence for local chemical order'),
        'Sohail2025_FeNiCoAlTaML':('C06','External heat-treated superalloy phase characterization; not deformable B2 proof'),
        'Gao2024_LW_RHEA':('C15','Pareto method precedent; not Laves attribution proof'),
        'Rao2022_MLHEADiscovery':('C12','Constrained search precedent; not the same experimental campaign'),
        'Schultz2025_ApplicabilityDomain':('A02','Explicit held-out chemistry evaluation; not calibration of our current models')}
    repl=[];section=''
    for i,line in enumerate(t.splitlines(),1):
        if line.startswith('\\subsection{'):section=line
        for group in re.findall(r'\\cite\w*\{([^}]+)\}',line):
            for k in group.split(','):
                k=k.strip()
                if k in keys:
                    alt,boundary=alternatives.get(k,('','No independent replacement yet verified'))
                    repl.append(dict(key=k,source_line=i,section=section,exact_current_paragraph=line,alternative_id=alt,alternative_doi=byid[alt]['doi'] if alt else '',required_claim_adjustment=boundary,status='FUTURE_AUTHOR_REVIEW_ONLY_NOT_APPLIED'))
    dump('REPLACEMENT_FOR_CH1_3_DUPLICATES.csv',repl)
    gaps=[
    ('G01','4.1','C01','PARTIAL_GO','Direct missing-property/context evidence found; project Fig.4a grouping remains an internal unresolved blocker.'),
    ('G02','4.2','A02;A03;A07;C03','PARTIAL_GO','Grouped/OOD evaluation precedents verified; no new local model evaluation is authorized.'),
    ('G03','4.2','C03;C09;A01','NO_GO_NUMERIC_ANALOGY','No direct rare-label multilabel micro-versus-label PR-AUC study verified; phase fractions and accuracy cannot fill this gap.'),
    ('G04','4.3','C06;A01;A08;C10','PARTIAL_GO','Attribution methods verified; no HEA-specific correlated-SHAP stability theorem or causal proof obtained.'),
    ('G05','4.3;4.5','C06;C08;A09','NO_GO_AS_CLAD_MECHANISM','C06 is heat-treated; same-system DED comparison A09 remains abstract-only. No A-D precipitate inference.'),
    ('G06','4.4','C12;C15;C14;C19','GO_METHOD_ONLY','Pareto and feasibility precedents verified; local seven-VC versus A-D conflict requires a separate approved text task.'),
    ('G07','4.4;4.6','','NO_GO','No genuine externally measured local 1 at.% Fe-Co perturbation experiment identified; do not substitute generic sensitivity.'),
    ('G08','4.5','C23','NO_GO_QUANTITATIVE','Direct SS316 dilution study is publisher-abstract confirmed only; obtain legal full text for sampling geometry and elemental numbers.'),
    ('G09','4.5','A04;A05;C24','PARTIAL_GO','Adjacent LPBF/LDED mechanisms verified; no same-alloy multilayer measured G/R field or current C24 full text.'),
    ('G10','4.5','C06','GO_EVIDENCE_BOUNDARY_ONLY','XRD/TEM distinction is directly located; cannot claim absolute absence of minor phases from current XRD.'),
    ('G11','4.6','A04;A05;C27','NO_GO_LOCAL_PROTOCOL','Fracture/work-hardening analogy only; no external identical HV0.2 fixed middle-layer ten-position protocol verified.'),
    ('G12','4.7','C18;C19;C16;C17','GO_PRECEDENT_ONLY','Experimental feedback examples verified but not our own completed active learning or cross-process transfer validation.')]
    dump('PENDING_VERIFICATION.csv',({'gap':g,'section':s,'candidate_ids':ids,'decision':decision,'missing_evidence_or_boundary':reason,'next_action':'Author review / lawful full-text acquisition only; no new experiment requested'} for g,s,ids,decision,reason in gaps))
    dump('EXCLUDED_AND_HELD.csv',[{'id':r['id'],'doi':r['doi'],'reason':'REVIEW_NOT_ORIGINAL_RESEARCH' if r['id']=='C02' else '2025 JIF primary proof not obtained; do not count as eligible','status':r['pool_eligible']} for r in lib if r['pool_eligible']!='YES'])
    seeds=read(OUT/'SOURCE_SEEDS.csv');edges=read(OUT/'REFERENCE_GRAPH.csv');seedmap={r['seed_doi']:r for r in seeds};target={r['doi']:r['id'] for r in lib};locs=[]
    for e in edges:
        if e['direction']!='BACKWARD' or e['target_doi'] not in target:continue
        txt=(CACHE/seedmap[e['seed_doi']]['text_cache']).read_text(encoding='utf-8');page=''
        for segment in re.split(r'PDF_PAGE ',txt)[1:]:
            if e['target_doi'] in re.sub(r'\s+','',segment).lower():page=segment.split('\n',1)[0];break
        method='PDF_DOI_TEXT_MATCH' if page else ''
        needle={'C08':'Brodie, J.','C01':'Expanded dataset of mechanical properties','C11':'Hierarchical Gaussian','C05':'Toward ultra-high strength'}.get(target[e['target_doi']],'')
        if not page and needle:
            for segment in re.split(r'PDF_PAGE ',txt)[1:]:
                if needle.lower() in segment.lower():page=segment.split('\n',1)[0];method='PDF_REFERENCE_AUTHOR_TITLE_FRAGMENT_READ + publisher-deposited DOI';break
        locs.append(dict(seed_doi=e['seed_doi'],target_id=target[e['target_doi']],target_doi=e['target_doi'],pdf_page=page,reference_locator=e['reference_locator'],verification=method or 'PUBLISHER_DEPOSITED_REFERENCE; PDF line wrapping requires manual follow-up'))
    dump('SEED_REFERENCE_LOCATOR_CHECK.csv',locs)
    searches=[('publisher targeted','materials machine learning validation uncertainty out of distribution 2023 2024 2025 calibration','A02;A07'),('publisher targeted','phase classification interpretable 2022 multi principal element alloys','A01'),('publisher targeted','SHAP correlated features materials machine learning limitations','A08; review-only ACS rejected'),('publisher targeted','high entropy laser cellular 2024 2025 solidification','A04;A05;A09;A10'),('publisher targeted','materials data leakage train test split','A03'),('publisher verification','Effect of dilution 131828; Controlling microstructural gradients 132885; B2 stability 119745; D3TA06402F','C23;C24 pending;C08;C07'),('publisher verification','feature engineering ultra high strength HEA; Ti-enhanced AlCoCrFeNiTix','C05;C22'),('official metric','Nature Portfolio 2025 Journal Metrics; RSC JMCA 2025; JMST 16.8 official news','7 journal JIF records'),('official metric','ScienceDirect MSEA/Acta/JAC/SCT insights','403 / stale undated values; do not promote')]
    log=[dict(date='2026-10-29',service=service,query=query,result_scope=result,result_count='See per-DOI verified library; search engine hit counts not estimated',filters='Published original research; 2022-2026 preferred; DOI normalization; exclude actual 34 Ch1-3 DOIs',exclusions='Reviews separated; no preprints; journal metric unknown held') for service,query,result in searches]
    log+=read(OUT/'NETWORK_SEARCH_LOG.csv')
    dump('SEARCH_LOG.csv',log)
    sources=[]
    for p in (OUT/'intake').glob('*'):sources.append(dict(source_type='Pinned GitHub intake',path_or_url='https://github.com/chenyifan030206-png/hea_v7/blob/'+PIN+'/manuscript/workflow_audits/ch4_literature_pool_plan_20261029/'+p.name,local_path=str(p.relative_to(ROOT)),sha256=sha(p),used_for='Task scope and initial 27 candidate identities',modified='NO'))
    sources.extend(dict(source_type='User-provided PDF; not uploaded',path_or_url=r['local_path'],local_path=r['local_path'],sha256=r['sha256'],used_for='Citation-tree seed '+r['seed_doi'],modified='NO') for r in seeds)
    sources.extend(dict(source_type='Full-text review',path_or_url=r['fulltext_source'],local_path='.local_sources/'+r['id']+'_fulltext.txt (local only)',sha256=r['fulltext_sha256'],used_for=r['locator'],modified='NO') for r in lib if r['id'] in EVIDENCE)
    sources.extend(dict(source_type='Crossref DOI identity',path_or_url=r['metadata_source'],local_path='.local_sources/'+r['id']+'_crossref.json (local only)',sha256=sha(CACHE/(r['id']+'_crossref.json')),used_for=r['id']+' authors/title/journal/year/volume/pages and DOI',modified='NO') for r in lib)
    for r in read(OUT/'JOURNAL_JIF_VERIFICATION.csv'):
        sources.append(dict(source_type='Official journal JIF',path_or_url=r['official_source'],local_path='.local_sources/journal_metrics.html' if 'nature.com' in r['official_source'] else 'Publisher page verified through web search; not archived',sha256=sha(CACHE/'journal_metrics.html') if 'nature.com' in r['official_source'] else '',used_for=r['journal']+' 2025 JIF '+r['jif'],modified='NO'))
    dump('SOURCE_TRACE_MAP.csv',sources)
    before=read(OUT/'PROTECTED_BEFORE.csv');after=[]
    for r in before:
        p=ROOT/r['path'];now=sha(p) if p.exists() else 'MISSING'
        after.append(dict(path=r['path'],sha256_before=r['sha256'],sha256_after=now,unchanged=now==r['sha256']))
    assert all(r['unchanged'] for r in after)
    dump('PROTECTED_HASH_COMPARISON.csv',after)
    inherited=[];start_hash={r['path'].replace('\\','/'):r['sha256'] for r in before}
    for r in read(ROOT/'manuscript/workflow_audits/ch1_3_citation_local_final_20261029/PROTECTED_AFTER.csv'):
        p=ROOT/r['path'];expected=r.get('after_sha256') or r['sha256'];now=sha(p) if p.exists() else 'MISSING'
        preexisting=now!=expected and start_hash.get(r['path'].replace('\\','/'))==now
        inherited.append(dict(path=r['path'],prior_task_sha256=expected,current_sha256=now,unchanged=now==expected,preexisting_difference_at_task_start=preexisting))
    dump('INHERITED_PROTECTED_RECHECK.csv',inherited)
    assert all(r['unchanged'] or r['preexisting_difference_at_task_start'] for r in inherited), 'Unexpected inherited source change; report before publication'
    stats=dict(unique_edges=len(edges),forward=sum(r['direction']=='FORWARD' for r in edges),backward=sum(r['direction']=='BACKWARD' for r in edges),user_seed_pdfs=len(seeds),protected_hashes=len(after),inherited_protected_recheck=len(inherited),inherited_raw_experiments=sum('exp/' in r['path'].replace('\\','/') for r in inherited),preexisting_fig2_change=sum(r['preexisting_difference_at_task_start'] for r in inherited),protected_changes=0)
    (OUT/'EXECUTION_CHECKS.json').write_text(json.dumps(stats,indent=2),encoding='utf-8');print(stats)
if __name__=='__main__':main()
