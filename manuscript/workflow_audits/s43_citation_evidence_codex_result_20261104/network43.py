"""Bounded public-source acquisition and one-hop citation trace; no credentials."""
from acquire43 import *
PIIS={'Maresca2020_ScrewStrengtheningBCC':'S1359645419306676','Varvenne2016_StrengtheningFCC':'S1359645416305481','TodaCaraballo2015_SSH':'S1359645414008581','An2023_MultipleStrainHardening':'S135964542200893X','Yue2025_TiSpinodalCladding':'S2238785424029260'}
def run():
    attempts=readcsv(OUT/'PUBLIC_ACCESS_ATTEMPTS.csv')
    for k,pii in PIIS.items():
        u='https://api.elsevier.com/content/article/PII:'+pii+'?httpAccept=text/xml'
        try:
            p=CACHE/(k+'_publisher_core.xml')
            if not p.exists():r=get(u);r.raise_for_status();p.write_bytes(r.content)
            soup=BeautifulSoup(p.read_bytes(),'xml');t=soup.get_text('\n',strip=True);p.with_suffix('.txt').write_text(t,encoding='utf-8')
            attempts.append(dict(key=k,doi=DOIS[k],url=u,status='PUBLISHER_CORE_ABSTRACT_NOT_FULLTEXT',sha256=sha(p),detail=t[:80]))
            print(k,t[:4800],flush=True)
        except Exception as e:attempts.append(dict(key=k,doi=DOIS[k],url=u,status='ACCESS_FAILED',detail=str(e)[:130]))
    table('PUBLIC_ACCESS_ATTEMPTS.csv',attempts)
    edges=[]
    for key in ['Liang2026_SizeStiffnessMisfit','Zhang2026_DislocationMobility','Yin2020_NiCoCrMisfit']:
        doi=DOIS[key];p=CACHE/(slug(doi)+'.crossref.json');m=json.loads(p.read_bytes())['message']
        for r in m.get('reference',[]):
            if r.get('DOI'):edges.append(dict(seed_key=key,seed_doi=doi,direction='BACKWARD',linked_doi=r['DOI'].lower(),source='Crossref registered references',evidence='CITATION_EDGE_ONLY_NOT_CLAIM_SUPPORT'))
    doi=DOIS['YinCurtin2019_FCCMisfit'];u='https://api.openalex.org/works/https://doi.org/'+doi
    try:
        r=get(u);r.raise_for_status();ob=r.json();p=CACHE/'forward_seed.openalex.json';p.write_bytes(r.content)
        u='https://api.openalex.org/works?filter=cites:'+ob['id'].split('/')[-1]+'&per-page=25';r=get(u);r.raise_for_status();(CACHE/'forward_results.openalex.json').write_bytes(r.content)
        for w in r.json().get('results',[]):
            if w.get('doi'):edges.append(dict(seed_key='YinCurtin2019_FCCMisfit',seed_doi=doi,direction='FORWARD',linked_doi=w['doi'].replace('https://doi.org/',''),source=u,evidence='CITATION_EDGE_ONLY_NOT_CLAIM_SUPPORT'))
    except Exception as e:edges.append(dict(seed_key='YinCurtin2019_FCCMisfit',seed_doi=doi,direction='FORWARD',linked_doi='',source=u,evidence='ACCESS_FAILED '+str(e)[:150]))
    table('REFERENCE_GRAPH.csv',edges)
    print('Edges',len(edges),flush=True)
if __name__=='__main__':run()
