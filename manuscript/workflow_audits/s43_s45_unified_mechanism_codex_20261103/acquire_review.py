"""Lawful metadata/OA acquisition. GitHub credentials NEVER used outside GitHub."""
from core_review import *
import requests
from bs4 import BeautifulSoup
from urllib.parse import quote,urlparse
S=requests.Session();S.trust_env=False;S.auth=None;S.headers.update({'User-Agent':'HEAv7ScientificEvidenceReview/1.0 (non-commercial research)'});S.proxies.update(h.proxy())
def slug(doi):return re.sub(r'[^A-Za-z0-9]+','_',doi)
def get(url,timeout=22):
    assert not S.auth and not any(k.lower()=='authorization' for k in S.headers)
    return S.get(url,timeout=timeout)
def run():
    CACHE.mkdir(parents=True,exist_ok=True);logs=[];sources=[];network=[]
    seeds=readcsv(OUT/'intake/SEED_EVIDENCE_GRADED.csv');dois=list(dict.fromkeys(r['doi'].lower() for r in seeds))
    extras=['10.1038/s41524-025-01573-x','10.1016/j.msea.2025.149096','10.1016/j.actamat.2024.120516','10.1016/j.actamat.2024.120498','10.1016/j.msea.2025.149021','10.1016/j.msea.2025.148420','10.1016/j.actamat.2024.120572','10.1038/s41467-023-43563-x']
    queries=['Origin of dislocation structures in an additively manufactured austenitic stainless steel 316L','New insights on cellular structures strengthening mechanisms and thermal stability of an austenitic stainless steel fabricated by laser powder-bed-fusion','The significance of spatial length scales and solute segregation in strengthening rapid solidification microstructures of 316L stainless steel','Deformation faulting and dislocation-cell refinement in a selective laser melted 316L stainless steel','Multi-scale annealing twins generate superior ductility in an additively manufactured high-strength medium entropy alloy','Solute trapping and non-equilibrium microstructure during rapid solidification of additive manufacturing','Crack initiation high entropy alloy laser directed energy deposition porosity fracture','FCC random alloy strengthening atomic misfit Curtin Nature Communications','high entropy alloy indentation hardness tensile strength plastic constraint']
    for query in queries:
        url='https://api.crossref.org/works?query.title='+quote(query)+'&rows=2'
        try:
            r=get(url);r.raise_for_status();items=r.json()['message']['items'];(CACHE/('query_'+str(len(logs))+'.json')).write_text(r.text,encoding='utf-8');logs.append(dict(date='2026-11-03',tool='Crossref',query=query,url=url,status=r.status_code,results=';'.join(x['DOI'] for x in items)))
            for row in items[:1]:
                doi=row['DOI'].lower()
                if doi not in dois:dois.append(doi)
        except Exception as e:logs.append(dict(date='2026-11-03',tool='Crossref',query=query,url=url,status='FAILED',results=str(e)[:180]))
    for doi in extras:
        if doi not in dois:dois.append(doi)
    meta=[]
    for doi in dois:
        url='https://api.crossref.org/works/'+quote(doi,safe='');p=CACHE/(slug(doi)+'.crossref.json')
        try:
            if p.exists():obj=json.loads(p.read_text(encoding='utf-8'))
            else:r=get(url);r.raise_for_status();obj=r.json();p.write_text(json.dumps(obj,ensure_ascii=False),encoding='utf-8')
            m=obj['message'];assert m['DOI'].lower()==doi
            row=dict(doi=doi,title=';'.join(m.get('title',[])),authors='; '.join(' '.join([a.get('given',''),a.get('family','')]).strip() for a in m.get('author',[])),journal=';'.join(m.get('container-title',[])),year=m.get('published',{}).get('date-parts',[['']])[0][0],volume=m.get('volume',''),issue=m.get('issue',''),pages_or_article=m.get('page',m.get('article-number','')),crossref_type=m.get('type',''),publisher_url=m.get('resource',{}).get('primary',{}).get('URL',''),identity='L1_CROSSREF_CONFIRMED',metadata_source=url,metadata_sha256=sha(p),fulltext_path='',fulltext_url='',fulltext_sha256='',level='L1',abstract=BeautifulSoup(m.get('abstract',''),'html.parser').get_text(' ',strip=True))
            if row['abstract']:row['level']='L2'
            meta.append(row)
            for ref in m.get('reference',[]):
                if ref.get('DOI'):network.append(dict(seed_doi=doi,linked_doi=ref['DOI'].lower(),direction='BACKWARD',source=url,reference_text=ref.get('unstructured',''),date='2026-11-03'))
            # Lawful publisher HTML of Nature papers; acquisition is NOT full-text scientific clearance.
            if doi.startswith('10.1038/'):
                fullurl='https://www.nature.com/articles/'+doi.split('/',1)[1];fp=CACHE/(slug(doi)+'.html')
                try:
                    if not fp.exists():r=get(fullurl);r.raise_for_status();fp.write_bytes(r.content)
                    soup=BeautifulSoup(fp.read_bytes(),'html.parser');article=soup.select_one('article');text=article.get_text('\n',strip=True) if article else ''
                    if len(text)>9000 and ('References' in text or 'Methods' in text):
                        tp=CACHE/(slug(doi)+'.txt');tp.write_text(text,encoding='utf-8');row.update(fulltext_path=str(tp),fulltext_url=fullurl,fulltext_sha256=sha(fp),fulltext_acquisition='PUBLISHER_HTML_AVAILABLE_REVIEW_PENDING')
                        for tag in soup.select('meta[name="citation_pdf_url"]'):row['publisher_pdf_url']=tag.get('content','')
                    else:row['fulltext_acquisition']='HTML_NOT_FULLTEXT'
                except Exception as e:row['fulltext_acquisition']='ACCESS_FAILED_'+type(e).__name__
            else:row['fulltext_acquisition']='PAYWALL_OR_REPOSITORY_LOOKUP_PENDING'
            print(doi,row['title'][:60],row['fulltext_acquisition'],flush=True)
        except Exception as e:logs.append(dict(date='2026-11-03',tool='Crossref_DOI',query=doi,url=url,status='FAILED',results=str(e)[:180]))
        table('METADATA_ACQUISITION.csv',meta);table('API_SEARCH_LOG.csv',logs);table('DOI_REFERENCE_NETWORK.csv',network)
    # One-hop forward search, errors retained rather than invented citations.
    for doi in ['10.1038/nmat5021','10.1016/j.actamat.2016.07.040','10.1038/s41467-025-56710-3']:
        url='https://api.openalex.org/works/https://doi.org/'+doi
        try:
            r=get(url);r.raise_for_status();obj=r.json();(CACHE/(slug(doi)+'.openalex.json')).write_text(r.text,encoding='utf-8');oid=obj['id'].split('/')[-1];u='https://api.openalex.org/works?filter=cites:'+oid+'&per-page=12&sort=cited_by_count:desc';r=get(u);r.raise_for_status()
            for item in r.json()['results']:
                dd=(item.get('doi') or '').replace('https://doi.org/','').lower()
                if dd:network.append(dict(seed_doi=doi,linked_doi=dd,direction='FORWARD',source=u,reference_text=item['title'],date='2026-11-03'))
            logs.append(dict(date='2026-11-03',tool='OpenAlex_forward',query=doi,url=u,status=r.status_code,results=len(r.json()['results'])))
        except Exception as e:logs.append(dict(date='2026-11-03',tool='OpenAlex_forward',query=doi,url=url,status='FAILED',results=str(e)[:180]))
    table('API_SEARCH_LOG.csv',logs);table('DOI_REFERENCE_NETWORK.csv',network)
if __name__=='__main__':run()
