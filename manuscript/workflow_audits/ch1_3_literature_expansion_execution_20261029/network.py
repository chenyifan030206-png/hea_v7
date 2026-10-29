"""Bounded, reproducible six-theme searches and twelve-seed bidirectional graph."""
from acquire import *
def run():
    log=[];edges=[];discovery=[]
    queries=[
      '(FeCoNiCr OR CoCrFeNi) Al Ti L12 gamma prime B2',
      'AlCoCrFeNiTi laser cladding L-DED directed energy deposition',
      'high entropy alloy multiobjective strength ductility machine learning',
      'phase prediction descriptor high entropy alloy',
      'surrogate out-of-distribution applicability domain materials',
      'laser cladding dilution microstructure high entropy alloy']
    def req(url,service,q,kind):
        t=time.time();d,status=public_json(url,'search')
        n=len(d.get('results',d.get('data',d.get('message',{}).get('items',[])))) if isinstance(d,dict) else 0
        log.append({'date':'2026-10-29','source':service,'search_string':q,'kind':kind,'request_url':url,'status':status,'results':n,'seconds':round(time.time()-t,2),'filter':'published research prioritized; not quality certified by citation count'})
        table('SEARCH_LOG.csv',log)
        return d or {}
    for q in queries:
        for service,url in [
          ('Crossref','https://api.crossref.org/works?'+urllib.parse.urlencode({'query':q,'rows':15,'filter':'type:journal-article'})),
          ('OpenAlex','https://api.openalex.org/works?'+urllib.parse.urlencode({'search':q,'per-page':15})),
          ('Semantic Scholar','https://api.semanticscholar.org/graph/v1/paper/search?'+urllib.parse.urlencode({'query':q,'limit':10,'fields':'title,year,externalIds,url,openAccessPdf'}))]:
            d=req(url,service,q,'theme_search')
            items=d.get('message',{}).get('items',[]) if service=='Crossref' else d.get('results',[]) if service=='OpenAlex' else d.get('data',[])
            for x in items:
                doi=x.get('DOI') or x.get('doi') or x.get('externalIds',{}).get('DOI') or ''
                if doi:discovery.append({'doi':str(doi).replace('https://doi.org/','').lower(),'title':x.get('title'),'source':service,'query':q})
        print('theme searched',q,flush=True)
    seeds=[r for r in readcsv(P/'UPLOADED_PDF_SEEDS_SHA256.csv') if r['doi']][:12]
    for seed in seeds:
        doi=seed['doi'];d=req('https://api.openalex.org/works/https://doi.org/'+doi,'OpenAlex',doi,'seed_detail')
        if d.get('id'):
            refs=d.get('referenced_works',[])
            for i in range(0,len(refs),40):
                ids='|'.join(x.rsplit('/',1)[-1] for x in refs[i:i+40])
                rd=req('https://api.openalex.org/works?'+urllib.parse.urlencode({'filter':'openalex_id:'+ids,'per-page':50}),'OpenAlex',doi,'backward_1hop')
                for x in rd.get('results',[]):
                    if x.get('doi'):edges.append({'seed_doi':doi,'related_doi':x['doi'].replace('https://doi.org/',''),'direction':'backward','source':'OpenAlex','title':x.get('title',''),'date':'2026-10-29'})
            cd=req('https://api.openalex.org/works?'+urllib.parse.urlencode({'filter':'cites:'+d['id'].rsplit('/',1)[-1],'per-page':30}),'OpenAlex',doi,'forward_1hop_first30')
            for x in cd.get('results',[]):
                if x.get('doi'):edges.append({'seed_doi':doi,'related_doi':x['doi'].replace('https://doi.org/',''),'direction':'forward','source':'OpenAlex','title':x.get('title',''),'date':'2026-10-29'})
        else:
            # Crossref reference DOI extraction is a backward fallback, not fabricated forward edges.
            cr,_=public_json('https://api.crossref.org/works/'+doi,'cr')
            for x in (cr or {}).get('message',{}).get('reference',[]):
                if x.get('DOI'):edges.append({'seed_doi':doi,'related_doi':x['DOI'].lower(),'direction':'backward','source':'Crossref','title':x.get('article-title',''),'date':'2026-10-29'})
            ss=req('https://api.semanticscholar.org/graph/v1/paper/DOI:'+doi+'/citations?'+urllib.parse.urlencode({'limit':30,'fields':'title,externalIds'}),'Semantic Scholar',doi,'forward_1hop_fallback')
            for e in ss.get('data',[]):
                x=e.get('citingPaper',{});rd=x.get('externalIds',{}).get('DOI')
                if rd:edges.append({'seed_doi':doi,'related_doi':rd.lower(),'direction':'forward','source':'Semantic Scholar','title':x.get('title',''),'date':'2026-10-29'})
        table('BIBLIOGRAPHY_NETWORK.csv',edges);print('graph seed',doi,'edges',len(edges),flush=True)
    table('SEARCH_DISCOVERY.csv',discovery)
if __name__=='__main__':run()
