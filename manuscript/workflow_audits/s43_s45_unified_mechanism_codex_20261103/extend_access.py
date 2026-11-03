"""Additional targeted primary papers and lawful repository access, no authentication."""
from acquire_review import *
def run():
    rows=readcsv(OUT/'METADATA_ACQUISITION.csv');attempts=[]
    extra=['10.1016/j.addma.2026.105134','10.1016/j.msea.2022.142948','10.1016/j.jmst.2025.09.034','10.1016/j.jmrt.2025.09.119','10.1016/j.jmrt.2025.08.031','10.1038/s41598-020-59513-2','10.1038/s41467-024-48619-0','10.1038/s41467-025-61494-7','10.1038/s41524-019-0151-x']
    for doi in extra:
        if any(r['doi']==doi for r in rows):continue
        try:
            u='https://api.crossref.org/works/'+quote(doi,safe='');r=get(u);r.raise_for_status();p=CACHE/(slug(doi)+'.crossref.json');p.write_text(r.text,encoding='utf-8');m=r.json()['message']
            row=dict(doi=doi,title=';'.join(m.get('title',[])),authors='; '.join(' '.join([a.get('given',''),a.get('family','')]).strip() for a in m.get('author',[])),journal=';'.join(m.get('container-title',[])),year=m.get('published',{}).get('date-parts',[['']])[0][0],volume=m.get('volume',''),issue=m.get('issue',''),pages_or_article=m.get('page',m.get('article-number','')),crossref_type=m.get('type',''),publisher_url=m.get('resource',{}).get('primary',{}).get('URL',''),identity='L1_CROSSREF_CONFIRMED',metadata_source=u,metadata_sha256=sha(p),fulltext_path='',fulltext_url='',fulltext_sha256='',level='L1',abstract=BeautifulSoup(m.get('abstract',''),'html.parser').get_text(' ',strip=True),fulltext_acquisition='PENDING')
            if row['abstract']:row['level']='L2'
            rows.append(row)
        except Exception as e:attempts.append(dict(doi=doi,url=u,status='METADATA_FAILED',detail=str(e)[:170]))
    for row in rows:
        doi=row['doi'];urls=[]
        if doi.startswith('10.1038/') and not row.get('fulltext_path'):urls.append('https://www.nature.com/articles/'+doi.split('/',1)[1])
        if doi in ['10.1038/nmat5021','10.1038/s41467-021-23689-6','10.1016/j.actamat.2024.120498']:
            prior=readcsv(ROOT/'manuscript/workflow_audits/ch4_5_ppt_literature_codex_20261029/FIGURE_LEVEL_EVIDENCE.csv')
            for x in prior:
                if x['doi']==doi and x.get('local_fulltext_file') and Path(x['local_fulltext_file']).exists():
                    fp=Path(x['local_fulltext_file']);tp=CACHE/(slug(doi)+'.pdf.txt');subprocess.run(['pdftotext','-layout',str(fp),str(tp)],check=True);row.update(fulltext_path=str(tp),fulltext_url=x['source_url'],fulltext_sha256=sha(fp),fulltext_acquisition='EXISTING_LAWFUL_USER_CACHE_REVIEW_PENDING');attempts.append(dict(doi=doi,url=x['source_url'],status='REUSED_LAWFUL_LOCAL_FULLTEXT',detail=str(fp)))
        if doi in ['10.1016/j.jallcom.2025.178461','10.1016/j.ijplas.2024.104081','10.1016/j.actamat.2024.120516','10.1016/j.actamat.2016.07.040','10.1016/j.msea.2025.149342','10.1016/j.surfcoat.2025.131828','10.1016/j.jmrt.2025.10.074','10.1016/j.jallcom.2025.181630','10.1016/j.jallcom.2025.180999']:
            u='https://api.openalex.org/works/https://doi.org/'+doi
            try:
                rr=get(u);rr.raise_for_status();ob=rr.json();(CACHE/(slug(doi)+'.openalex.json')).write_text(rr.text,encoding='utf-8')
                for loc in ob.get('locations',[]):
                    if loc.get('is_oa'):
                        if loc.get('pdf_url'):urls.append(loc['pdf_url'])
                        elif loc.get('landing_page_url') and 'sciencedirect' not in loc['landing_page_url']:urls.append(loc['landing_page_url'])
                attempts.append(dict(doi=doi,url=u,status='OPENALEX_LOCATION_QUERY',detail=';'.join(urls)))
            except Exception as e:attempts.append(dict(doi=doi,url=u,status='OPENALEX_FAILED',detail=str(e)[:160]))
        for u in list(dict.fromkeys(urls))[:3]:
            try:
                rr=get(u,timeout=25);rr.raise_for_status();data=rr.content
                if data.startswith(b'%PDF-'):
                    fp=CACHE/(slug(doi)+'.lawful.pdf');fp.write_bytes(data);tp=CACHE/(slug(doi)+'.pdf.txt');subprocess.run(['pdftotext','-layout',str(fp),str(tp)],check=True)
                    row.update(fulltext_path=str(tp),fulltext_url=u,fulltext_sha256=sha(fp),fulltext_acquisition='LAWFUL_REPOSITORY_PDF_REVIEW_PENDING');attempts.append(dict(doi=doi,url=u,status='PDF_ACQUIRED',detail=sha(fp)));break
                soup=BeautifulSoup(data,'html.parser');article=soup.select_one('article');text=article.get_text('\n',strip=True) if article else ''
                if len(text)>10000 and ('References' in text or 'Methods' in text):
                    fp=CACHE/(slug(doi)+'.html');fp.write_bytes(data);tp=CACHE/(slug(doi)+'.txt');tp.write_text(text,encoding='utf-8');row.update(fulltext_path=str(tp),fulltext_url=u,fulltext_sha256=sha(fp),fulltext_acquisition='PUBLISHER_HTML_REVIEW_PENDING');attempts.append(dict(doi=doi,url=u,status='HTML_FULLTEXT_ACQUIRED',detail=sha(fp)));break
                attempts.append(dict(doi=doi,url=u,status='LANDING_NOT_FULLTEXT',detail=str(rr.status_code)))
                if doi=='10.1016/j.actamat.2024.120516':
                    for a in soup.find_all('a',href=True):
                        href=a['href']
                        if '/files/' in href and '.pdf' in href:attempts.append(dict(doi=doi,url=href,status='REPOSITORY_PDF_LINK_DISCOVERED',detail='Embargo ended2026-10-31; public link only'))
            except Exception as e:attempts.append(dict(doi=doi,url=u,status='ACCESS_FAILED',detail=str(e)[:160]))
        table('METADATA_ACQUISITION.csv',rows);table('LEGAL_ACCESS_ATTEMPTS.csv',attempts)
    print('Identities',len(rows),'fulltext caches',sum(bool(r.get('fulltext_path')) for r in rows),flush=True)
if __name__=='__main__':run()
