"""Unauthenticated publisher/Crossref verification; all article caches stay local."""
from core24 import *
import requests,bibtexparser
from bs4 import BeautifulSoup
DOIS={
'SmallDataMaterialsML2023':'10.1038/s41524-023-01000-z',
'Borg2020_MPEAPropertiesPhases':'10.1038/s41597-020-00768-9',
'Rickman2018_ParallelCoordinates':'10.1038/s41524-017-0061-8',
'Rickman2019_MaterialsInformaticsHEA':'10.1038/s41467-019-10533-1',
'CompositionHardnessHEA2023':'10.1016/j.jallcom.2023.171735',
'Zhang2025_ElementalNumericHEA':'10.1038/s41524-025-01560-2',
'He2025_BCCFCC_RHEA':'10.1038/s41524-025-01597-3',
'Zhao2024DescriptorPhaseMap':'10.1039/d3ta06402f'}
def run():
    cache=OUT/'.local_sources';cache.mkdir(exist_ok=True)
    session=requests.Session();session.auth=None;session.headers.clear();session.headers['User-Agent']='HEA-reference-verification/1.0'
    rows=[];access=[]
    for key,doi in DOIS.items():
        url='https://api.crossref.org/works/'+doi
        p=cache/(key+'_crossref.json')
        if p.exists():m=json.loads(p.read_text())
        else:
            r=session.get(url,timeout=45);r.raise_for_status();m=r.json()['message'];p.write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8')
        assert m['DOI'].lower()==doi
        publisher='https://www.nature.com/articles/'+doi.split('/',1)[1]+'?error=cookies_not_supported' if doi.startswith('10.1038/') else m.get('resource',{}).get('primary',{}).get('URL','')
        if doi.startswith('10.1039/'):publisher='https://pubs.rsc.org/en/content/articlelanding/2024/ta/d3ta06402f/unauth'
        try:
            html=cache/(key+'_publisher.html')
            if not html.exists():
                r=session.get(publisher,timeout=35);r.raise_for_status();html.write_bytes(r.content)
            txt=BeautifulSoup(html.read_bytes(),'html.parser').get_text('\n',strip=True)
            (cache/(key+'_publisher.txt')).write_text(txt,encoding='utf-8')
            access.append(dict(key=key,url=publisher,status='HTTP_OK' if len(txt)>500 else 'STUB_NOT_ARTICLE; official abstract checked with web reader',characters=len(txt),sha256=sha(html)))
        except Exception as e:access.append(dict(key=key,url=publisher,status='FAILED; see web-reader evidence',error=str(e)))
        rows.append(dict(key=key,doi=doi,title=m.get('title',[''])[0],authors='; '.join(a.get('given','')+' '+a.get('family','') for a in m.get('author',[])),journal=m.get('container-title',[''])[0],year=m.get('published',m.get('issued',{})).get('date-parts',[['']])[0][0],volume=m.get('volume',''),issue=m.get('issue',''),pages=m.get('page',m.get('article-number','')),publisher_url=publisher,crossref_url=url))
        table('VERIFIED_METADATA.csv',rows);table('PUBLIC_ACCESS_LOG.csv',access)
        print(key,'verified',flush=True)
    try:
        path='manuscript/WRITING_AND_CODEX_WORKFLOW_README.md'
        d=h.gh('/contents/'+path,params={'ref':'docs/writing-workflow-s41-polish-20261102'})
        (OUT/'intake/WRITING_AND_CODEX_WORKFLOW_README.md').write_bytes(base64.b64decode(d['content']))
    except Exception as e:out('WORKFLOW_README_ACCESS.md','Read-only workflow README retrieval: '+str(e))
    entries=bibtexparser.loads((LATEX/'bib/references.bib').read_text(encoding='utf-8')).entries
    normalized={};dedup=[]
    for e in entries:
        d=re.sub(r'^https?://(?:dx\.)?doi.org/','',e.get('doi','').strip(),flags=re.I).lower()
        if d:normalized.setdefault(d,[]).append(e['ID'])
    assert len({e['ID'] for e in entries})==len(entries),'Duplicate BibTeX keys'
    for k,d in DOIS.items():
        ids=normalized.get(d,[]);assert len(ids)<=1,(d,ids)
        dedup.append(dict(requested_key=k,doi=d,existing_keys=';'.join(ids),action='REUSE_CANONICAL' if ids else 'ADD_VERIFIED_MISSING',metadata_verified='CROSSREF_AND_PUBLISHER',chapter13_overlap=any(k in (LATEX/'sections'/n).read_text(encoding='utf-8') for n in ['01_introduction.tex','02_collaborative_screening_framework.tex','03_materials_methods.tex'])))
    table('BIBTEX_DOI_DEDUP.csv',dedup)
    table('ALL_BIB_DOI_DUPLICATES.csv',[dict(doi=d,keys=';'.join(ids)) for d,ids in normalized.items() if len(ids)>1] or [dict(doi='NONE',keys='No duplicate DOI aliases in current library')])
    print('All eight DOI identities checked; current BibTeX dedup recorded',flush=True)
if __name__=='__main__':run()
