from task import *
import bibtexparser,re
L=ROOT/'manuscript/latex'
def run():
    bib={e['ID']:e for e in bibtexparser.loads((L/'bib/references.bib').read_text(encoding='utf-8-sig')).entries}
    keys=['He2016_PrecipitationHEA','Wu2022_CoCrFeNiAlTiCodoping','Wen2019_HEAML','Gong2023_LaserCladdingOverview','Yeh2004_HEA','Cantor2004_Equiatomic','Dunn2020_Matbench','Li2023_Ductile2GPaSteels','Giles2022_RHEA','Zhao2025_HEAMachineLearningReview']
    out=A/'.local_metadata';out.mkdir(exist_ok=True);rows=[]
    for key in keys:
        e=bib[key];url='https://api.crossref.org/works/'+e['doi']
        try:
            r=h.public_get(url);d=r.json() if r.status_code==200 else {};m=d.get('message',{});p=out/(key+'.json');p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
            rows.append({'key':key,'doi':e['doi'],'http_status':r.status_code,'doi_matches':m.get('DOI','').lower()==e['doi'].lower(),'registered_title':';'.join(m.get('title',[])),'registered_authors':json.dumps(m.get('author',[]),ensure_ascii=False),'registered_journal':';'.join(m.get('container-title',[])),'registered_year':str(m.get('published',{}).get('date-parts','')),'registered_volume':m.get('volume',''),'registered_page':m.get('page',''),'source':url,'scope':'identity/metadata recheck, not full-text claim approval'})
        except Exception as ex:rows.append({'key':key,'doi':e['doi'],'http_status':type(ex).__name__,'scope':'pending; do not fabricate'})
    table('LIVE_METADATA_RECHECK.csv',rows)
    # Reuse exact, locally documented publisher/full-text gates, not older PR9 claims blindly.
    identity=list(csv.DictReader((OLD/'CLAIM_TO_REFERENCE_FINAL.csv').open(encoding='utf-8-sig')))
    recent=list(csv.DictReader((PREV/'SOURCE_TRACE_MAP.csv').open(encoding='utf-8-sig')));extra={r['key']:r for r in recent}
    proof={r['formal_key']:r for r in identity};used=[]
    for f in ['01_introduction.tex','02_collaborative_screening_framework.tex','03_materials_methods.tex']:
        for group in re.findall(r'\\cite\w*\{([^}]+)\}',(L/'sections'/f).read_text(encoding='utf-8-sig')):
            used.extend(group.split(','))
    evidence=[]
    for key in dict.fromkeys(used):
        old=proof.get(key,{});r=extra.get(key,{})
        level=r.get('level') or old.get('evidence_level','')
        locator=r.get('locator') or old.get('evidence_locator','')
        source=r.get('publisher_url') or 'https://doi.org/'+bib[key].get('doi','')
        boundary=r.get('boundary') or old.get('material_process_boundary','')
        if key=='Cantor2004_Equiatomic':
            level='L2 ABSTRACT_CONFIRMED';locator='University of Birmingham original-paper record abstract; Oxford ORA volume375-377/pages213-218 corroboration';source='https://research.birmingham.ac.uk/en/publications/microstructural-development-in-equiatomic-multicomponent-alloys/';boundary='Early multicomponent alloy observations only, not A-D experimental phase proof; publisher full paper not obtained'
        evidence.append({'key':key,'doi':bib[key].get('doi',''),'claim_evidence_level':level,'claim_locator':locator,'source':source,'boundary':boundary,'provenance':'Reopened prior source-bound evidence and current source; Cantor official repository abstract additionally checked this run. No full-text status inflation.'})
    table('DOI_AND_CLAIM_VERIFICATION.csv',evidence)
    pending=[r for r in evidence if r['key'] in ['Wu2022_CoCrFeNiAlTiCodoping','Du2021_LaserCladdingCracking','Joseph2022_AlTiWindow','Li2023_Ductile2GPaSteels']]
    for r in pending:r['pending_reason']='Abstract supports current bounded sentence; original full-text curves/precise conditions not independently checked; not a false citation.'
    pending.append({'key':'PROTECTED_SECTION4','pending_reason':'15 pre-existing descending citation groups remain outside this task scope; no Section4 source changed. See previous PR11 closing comment.'})
    pending.append({'key':'INACTIVE_BIB_POOL','pending_reason':'Unused LLMHEALiteratureMining2026/CoFreeHEAPhaseML2025 uncertain identities remain inactive; not newly cited or silently declared true. Whole101-entry pool is not a full-text-approved library.'})
    table('UNRESOLVED_ISSUES.csv',pending)
    print(json.dumps({'live_metadata_requests':len(rows),'doi_identities_matched':sum(r.get('doi_matches',False) for r in rows),'active_ch1_3_evidence_rows':len(evidence),'pending_rows':len(pending)}))
if __name__=='__main__':run()
