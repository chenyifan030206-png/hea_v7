"""Record six reviewed citation scopes without changing manuscript prose or citations."""
from task41 import *
import bibtexparser

def run():
    refs=read(OUT/'VERIFIED_METADATA.csv');b=bibtexparser.loads((LATEX/'bib/references.bib').read_text(encoding='utf-8'));by={r['ID']:r for r in b.entries}
    cited=[]
    for name in ['01_introduction.tex','02_collaborative_screening_framework.tex','03_materials_methods.tex']:
        t=(LATEX/'sections'/name).read_text(encoding='utf-8')
        for group in re.findall(r'\\cite\w*\{([^}]+)\}',t):cited.extend(k.strip() for k in group.split(','))
    ch13={norm(by[k].get('doi','')) for k in cited};assert len(ch13)==34
    assert not set(SIX.values())&ch13
    details={
    'SmallDataMaterialsML2023':('REVIEW_EXCEPTION','FULLTEXT_CONFIRMED','Publisher Introduction and Workflow of materials machine learning (Sec1/Sec2)','Materials data can be small, inconsistent across publications and challenging for learning.','Generic methodological review only; not original HEA dataset or proof of our counts.','13.1','OFFICIAL_2025_VERIFIED','https://www.nature.com/nature-portfolio/about-journals/journal-metrics','KEEP_EXISTING_KEY'),
    'Borg2020_MPEAPropertiesPhases':('ORIGINAL_DATA_DESCRIPTOR','FULLTEXT_CONFIRMED','Publisher Data Records (Sec5); Methods Extraction from literature (Sec3)','MPEA literature corpus has varying processing/testing records and incompletely reported property/microstructure fields.','Not proof of HEA_v7 record numbers, threshold densities or model metrics.','7.2','OFFICIAL_2025_VERIFIED','https://www.nature.com/nature-portfolio/about-journals/journal-metrics','ADD_ONLY_IF_ABSENT'),
    'CompositionHardnessHEA2023':('ORIGINAL_RESEARCH','ABSTRACT_CONFIRMED','ScienceDirect Highlights and Abstract; DOI10.1016/j.jallcom.2023.171735','HEA hardness regression and hardness classification are distinct demonstrated prediction tasks.','No validation of our separate YS/UTS/EL classifiers; full text not acquired. Library JCR certificate corroborates6.7, but publisher/Clarivate-direct2025 proof is not cleared.','','JIF_2025_OFFICIAL_PENDING','https://www.sciencedirect.com/journal/journal-of-alloys-and-compounds/about/insights','KEEP_EXISTING_KEY'),
    'Zhang2025_ElementalNumericHEA':('ORIGINAL_RESEARCH','FULLTEXT_CONFIRMED','Publisher Results: experimental validation (Sec10; Fig3/Table2) and hardness regression (Sec11; Fig5)','Elemental descriptors are evaluated for phase classification and hardness regression.','Does not establish our YS/UTS/EL performance, own dataset coverage, or A-D measured phase identity.','13.1','OFFICIAL_2025_VERIFIED','https://www.nature.com/nature-portfolio/about-journals/journal-metrics','ADD_ONLY_IF_ABSENT'),
    'He2025_BCCFCC_RHEA':('ORIGINAL_RESEARCH','FULLTEXT_CONFIRMED','Publisher Results ML results (Sec5) / Experimental validation (Sec6); Figs4-6; priorPR14 C09 full PDF','Separate phase classifiers and experimental BCC/FCC coexistence support phase-compatibility screening precedent.','Different refractory alloy and phase categories; not HEA_v7 nine-label co-occurrence, chord counts, phase fractions or A-D B2/L12.','13.1','OFFICIAL_2025_VERIFIED','https://www.nature.com/nature-portfolio/about-journals/journal-metrics','REUSE_EXISTING_CANONICAL_KEY'),
    'Zhao2024DescriptorPhaseMap':('ORIGINAL_RESEARCH','ABSTRACT_CONFIRMED','Publisher abstract as reviewed PR14 C07/PR17; Crossref abstract independently rechecked; full text remains unavailable','Interpretable descriptors for phase prediction have experimental generalization checks; broad phase-category precedent.','Do not call it a nine-label multilabel surrogate or infer our co-occurrence counts. RSC full article remains403 this run; evidence is not L3.','9.2','OFFICIAL_2025_VERIFIED','https://www.rsc.org/publishing/journals/journal-of-materials-chemistry-a','REUSE_EXISTING_CANONICAL_KEY')}
    rows=[]
    s41=(LATEX/'sections/04_results_discussion.tex').read_text(encoding='utf-8').split('\\subsection{Feature-optimized',1)[0]
    for r in refs:
        k=r['key'];d=details[k]
        assert norm(by[k]['doi'])==r['doi']
        assert by[k]['year']==str(r['year']) and by[k]['volume']==r['volume']
        assert by[k].get('pages','').replace('--','-')==r['pages']
        sentence=next(line for line in s41.splitlines() if '\\cite{' in line and k in line)
        rows.append(dict(r,publication_type=d[0],evidence_grade=d[1],exact_locator=d[2],claim_supported=d[3],limitation=d[4],jif_2025=d[5],jif_status=d[6],jif_source=d[7],action=d[8],bibtex_metadata='DOI_TITLE_AUTHOR_JOURNAL_YEAR_VOLUME_PAGES_CHECKED',chapter13_overlap='NO',exact_manuscript_paragraph=sentence))
    table('DOI_CLAIM_JIF_AUDIT.csv',rows)
    table('BIBTEX_CHANGELOG.csv',[dict(key=k,action='ADDED' if k in ['Borg2020_MPEAPropertiesPhases','Zhang2025_ElementalNumericHEA'] else 'REUSED_UNCHANGED',doi=d,previous_entry_modified='NO') for k,d in SIX.items()])
    out('METRIC_AND_ACCESS_NOTES.md','''# Named-year metric and access checks (2026-11-02)

Nature Portfolio's current official page explicitly heads its table **2025 Journal Metrics**. Relevant rows: npj Computational Materials13.1 and Scientific Data7.2. This run downloaded the table to the local-only source cache. RSC's official journal page was successfully read with the web reader despite403 in the direct public Python request; lines290-292 explicitly give Journal Impact Factor9.2 (2025). Source: https://www.rsc.org/publishing/journals/journal-of-materials-chemistry-a . Do not confuse HTTP access differences with absence of an official metric.

JAC remains **JIF_2025_OFFICIAL_PENDING** for publisher/Clarivate-direct documentation. A newly located university-library JCR retrieval certificate (NBT-SCIE-2025-13777-IF2025; dated2026-11-01) lists6.7: https://lib.nbt.edu.cn/subject/indexed/paper_print.php?sid=13777&son=if&whatdb=scie . It is registered as corroboration, not silently upgraded to a publisher/Clarivate-direct proof. No unrelated replacement article was inserted.

Li2023's ScienceDirect abstract/highlights were actually retrieved through the web search reader at https://www.sciencedirect.com/science/article/pii/S0925838823030384 . Direct Python linkinghub returned only a redirect stub; that2754-byte response is NOT full text. Its abstract directly mentions hardness regression/classification; keep L2, not L3.

Zhao2024's complete article remained403. Crossref's publisher-deposited abstract confirms descriptor-based phase prediction and experimental generalization; PR17/PR14's publisher-abstract record is retained for phase-category context. No full-text claim upgrade was made.

Public requests were unauthenticated and separate from the GitHub credential helper. No credentials, article full texts or licensed figures are uploaded. Journal metrics screen venue only; they are not proof of a manuscript claim.
''')
    traces=read(OUT/'SOURCE_TRACE_MAP.csv')
    traces.extend(dict(source_path=r['metadata_url'],commit='PUBLIC_2026-11-02',sha256=sha(CACHE/(r['key']+'_crossref.json')),used_for='Six-reference live metadata verification',modified='NO') for r in refs)
    traces.extend(dict(source_path=r['publisher_url'],commit='PUBLIC_2026-11-02',sha256=sha(CACHE/(r['key']+'_publisher.html')) if (CACHE/(r['key']+'_publisher.html')).exists() else '',used_for=details[r['key']][1]+': '+details[r['key']][2],modified='NO; CACHE_LOCAL_ONLY') for r in refs)
    table('SOURCE_TRACE_MAP.csv',traces)
    print('Six identities and metadata match;0 Chapter1-3 overlaps;5 official-JIF passes /1 official metric pending.',flush=True)

if __name__=='__main__':run()
