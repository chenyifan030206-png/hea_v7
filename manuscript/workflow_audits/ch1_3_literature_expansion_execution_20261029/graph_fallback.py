from acquire import *
def run():
    log=readcsv(A/'SEARCH_LOG.csv');edges=readcsv(A/'BIBLIOGRAPHY_NETWORK.csv')
    seeds=[r for r in readcsv(P/'UPLOADED_PDF_SEEDS_SHA256.csv') if r['doi']][:12]
    works=[]
    for p in C.glob('*.json'):
        x=json.loads(p.read_text(encoding='utf-8'))
        if isinstance(x,dict) and x.get('id','').startswith('https://openalex.org/W') and x.get('doi'):works.append(x)
        if isinstance(x,dict):works.extend(v for v in x.get('results',[]) if isinstance(v,dict) and v.get('id','').startswith('https://openalex.org/W') and v.get('doi'))
    works={x['id']:x for x in works}
    seedids={w['doi'].replace('https://doi.org/','').lower():wid for wid,w in works.items()}
    for seed in seeds:
        doi=seed['doi'];c,status=public_json('https://api.crossref.org/works/'+doi,'cr');refs=(c or {}).get('message',{}).get('reference',[])
        for r in refs:
            if r.get('DOI'):edges.append({'seed_doi':doi,'related_doi':r['DOI'].lower(),'direction':'backward','source':'Crossref publisher-deposited references fallback','title':r.get('article-title',''),'date':'2026-10-29'})
        id_=seedids.get(doi)
        if id_:
            for w in works.values():
                if id_ in w.get('referenced_works',[]):edges.append({'seed_doi':doi,'related_doi':w['doi'].replace('https://doi.org/','').lower(),'direction':'forward','source':'OpenAlex cached corpus reverse-reference edge; bounded, not all citations','title':w.get('title',''),'date':'2026-10-29'})
        log.append({'date':'2026-10-29','source':'Crossref + cached OpenAlex','search_string':doi,'kind':'rate_limit_fallback','request_url':'https://api.crossref.org/works/'+doi,'status':status,'results':sum(e['seed_doi']==doi for e in edges),'seconds':'','filter':'one-hop; cached forward graph bounded to successfully retrieved corpus; no completeness claim'})
    unique={(e['seed_doi'],e['related_doi'],e['direction'],e['source']):e for e in edges}
    table('BIBLIOGRAPHY_NETWORK.csv',list(unique.values()));table('SEARCH_LOG.csv',log)
    table('NETWORK_COVERAGE.csv',[{'seed_doi':s['doi'],'backward_edges':len({e['related_doi'] for e in unique.values() if e['seed_doi']==s['doi'] and e['direction']=='backward'}),'forward_edges':len({e['related_doi'] for e in unique.values() if e['seed_doi']==s['doi'] and e['direction']=='forward'}),'forward_limit':'live list API429 for some seeds; cached known-corpus subset, not zero total citations'} for s in seeds])
    print('graph edges',len(unique),'unique related DOI',len({e['related_doi'] for e in unique.values()}))
if __name__=='__main__':run()
