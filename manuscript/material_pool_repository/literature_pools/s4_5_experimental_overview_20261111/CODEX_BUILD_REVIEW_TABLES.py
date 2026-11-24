"""Join verified identities, manually reviewed claim cards and current citation occurrences."""
from CODEX_AUDIT_WORKFLOW import *
import bibtexparser,html,collections
def run():
    metadata={r['doi'].lower():r for r in csv.DictReader((OUT/'CODEX_METADATA_VERIFICATION.csv').open(encoding='utf-8-sig'))}
    evidence=json.loads((OUT/'CODEX_EVIDENCE_RECORDS.json').read_text())
    db=bibtexparser.loads((ROOT/'manuscript/latex/bib/references.bib').read_text(encoding='utf-8-sig'))
    def normdoi(s):return s.strip().lower().removeprefix('https://doi.org/').removeprefix('http://dx.doi.org/').rstrip('.')
    doi_to_keys=collections.defaultdict(list)
    for e in db.entries:
        if e.get('doi'):doi_to_keys[normdoi(e['doi'])].append(e['ID'])
    occurrences=[]
    for filename in ['01_introduction.tex','02_collaborative_screening_framework.tex','03_materials_methods.tex','04_results_discussion.tex']:
        path=ROOT/'manuscript/latex/sections'/filename;text=path.read_text(encoding='utf-8-sig')
        if filename.startswith('04'):
            at=text.index('\\subsection{Composition transfer')
            text=text[:at]
        for lineno,line in enumerate(text.splitlines(),1):
            line=re.sub(r'(?<!\\)%.*','',line)
            for m in re.finditer(r'\\cite\w*(?:\[[^]]*\])*\{([^}]+)\}',line):
                for key in m[1].split(','):
                    occurrences.append(dict(key=key.strip(),path=path.relative_to(ROOT).as_posix(),line=lineno))
    dedup=[];library=[];claims=[]
    for ev in evidence:
        d=ev['doi'].lower();m=metadata[d];keys=doi_to_keys[d];used=[x for x in occurrences if x['key'] in keys]
        row={**m,**ev};row['journal']=html.unescape(m.get('journal',''));row['existing_bibkeys']=';'.join(keys);row['prior_citation_locations']='; '.join(x['path']+':'+str(x['line'])+' ['+x['key']+']' for x in used)
        row['duplicate_status']='ALREADY_CITED' if used else ('IN_BIB_NOT_CITED_BEFORE_4_5' if keys else 'NOT_IN_ACTIVE_BIB_OR_PREVIOUS_CITATIONS')
        row['journal_metric_status']='2025 official JIF/CiteScore not independently checked; no invented metric or hard-pass claim'
        library.append(row)
        dedup.append(dict(doi=d,bibkeys=';'.join(keys),prior_cite_count=len(used),prior_locations=row['prior_citation_locations'],status=row['duplicate_status'],new_unique_role=ev['where_to_cite'],recommendation=ev['next_action']))
        claims.append(dict(doi=d,claim_zh=ev['claim_zh'],test_state=ev['process_state'],figure_locator=ev['original_figure'],reading_depth=ev['reading_depth'],proposed_location=ev['where_to_cite'],boundary=ev['cannot_support'],source_url=ev['publisher_url']))
    assert len(library)==13 and len({x['doi'] for x in library})==13
    table('CODEX_VERIFIED_LITERATURE_POOL.csv',library);table('CODEX_DUPLICATION_AUDIT.csv',dedup);table('CODEX_SENTENCE_TO_SOURCE_REVIEW.csv',claims)
    table('CODEX_PRIOR_CITATION_OCCURRENCES.csv',occurrences)
    pending=[dict(doi=x['doi'],status=x['reading_depth'],missing='Original full-text mechanical figure/conditions not fully verified',action=x['next_action']) for x in evidence if x['reading_depth']!='RELEVANT_FULLTEXT_CONFIRMED']
    table('CODEX_PENDING_FULLTEXT.csv',pending)
    counts=dict(total=13,initial=7,new=6,identity_confirmed=13,relevant_fulltext_confirmed=sum(x['reading_depth']=='RELEVANT_FULLTEXT_CONFIRMED' for x in evidence),initial_relevant_fulltext=sum(x['origin']=='INITIAL' and x['reading_depth']=='RELEVANT_FULLTEXT_CONFIRMED' for x in evidence),new_relevant_fulltext=sum(x['origin']=='NEW' and x['reading_depth']=='RELEVANT_FULLTEXT_CONFIRMED' for x in evidence),not_fulltext=len(pending),official_2025_jif_confirmed=0,manuscript_adoptions=0)
    save('CODEX_VERIFICATION_COUNTS.json',json.dumps(counts,indent=2));print(json.dumps(counts,indent=2))
    print('PREVIOUSLY_CITED',[(x['doi'],x['prior_cite_count']) for x in dedup if x['prior_cite_count']])
if __name__=='__main__':run()
