"""Bounded public citation edges and legal full-text lookup; no manuscript changes."""
from research45 import *

def run():
    edges=[];attempts=[]
    rows=read(OUT/'METADATA_VERIFIED.csv')
    for id in ['N01','N03','N05','N15']:
        r=next(r for r in rows if r['candidate_id']==id)
        m=json.loads((CACHE/(id+'_crossref.json')).read_text(encoding='utf-8'))
        for i,ref in enumerate(m.get('reference',[]),1):
            d=norm(ref.get('DOI',''))
            if d:edges.append(dict(seed_id=id,seed_doi=r['doi'],target_doi=d,direction='BACKWARD',locator='Crossref reference '+str(i),source_url='https://api.crossref.org/works/'+r['doi'],claim_status='DISCOVERY_EDGE_ONLY_NOT_CLAIM_APPROVAL'))
        u='https://api.semanticscholar.org/graph/v1/paper/DOI:'+r['doi']+'/citations?fields=citingPaper.title,citingPaper.externalIds&limit=20'
        v=public(u,id+' bounded forward')
        if v:
            for c in v.get('data',[]):
                p=c.get('citingPaper',{});d=norm(p.get('externalIds',{}).get('DOI',''))
                if d:edges.append(dict(seed_id=id,seed_doi=r['doi'],target_doi=d,direction='FORWARD_BOUNDED_20',locator='Semantic Scholar citingPaper',source_url=u,claim_status='DISCOVERY_EDGE_ONLY_NOT_CLAIM_APPROVAL'))
        attempts.append(dict(id=id,source_url=u,status='RETRIEVED_BOUNDED_20' if v else 'ACCESS_OR_RATE_LIMIT_FAILED',new_claim_resolver='NONE'))
        print(id,'edges',len(edges),flush=True)
    old={r['id']:r for r in read(OLD/'VERIFIED_LIBRARY.csv')}
    for id in ['A04','A09','C23','C24']:
        r=old[id]
        v=public('https://api.openalex.org/works/https://doi.org/'+r['doi'],id+' legal OA lookup')
        urls=[]
        if v:
            for loc in [v.get('best_oa_location')]+v.get('locations',[]):
                if loc and loc.get('is_oa') and loc.get('pdf_url'):urls.append(loc['pdf_url'])
        attempts.append(dict(id=id,source_url='https://api.openalex.org/works/https://doi.org/'+r['doi'],status='LEGAL_PDF_LOCATION_FOUND' if urls else 'NO_NEW_LEGAL_PDF_LOCATION_OR_LOOKUP_FAILED',new_claim_resolver='EXISTING_A04_L3_REUSED' if id=='A04' else 'FULLTEXT_GATE_OPEN',oa_pdf_urls='; '.join(dict.fromkeys(urls))))
        if id=='A04':
            m=public('https://api.crossref.org/works/'+r['doi'],'A04 references')
            if m:
                for i,ref in enumerate(m['message'].get('reference',[]),1):
                    d=norm(ref.get('DOI',''))
                    if d:edges.append(dict(seed_id=id,seed_doi=r['doi'],target_doi=d,direction='BACKWARD',locator='Crossref reference '+str(i),source_url='https://api.crossref.org/works/'+r['doi'],claim_status='DISCOVERY_EDGE_ONLY_NOT_CLAIM_APPROVAL'))
        print(id,'legal locations',len(urls),flush=True)
    unique={(e['seed_doi'],e['target_doi'],e['direction']):e for e in edges}
    table('REFERENCE_GRAPH_SUPPLEMENT.csv',unique.values());table('SUPPLEMENT_LOOKUPS.csv',attempts)

if __name__=='__main__':run()
