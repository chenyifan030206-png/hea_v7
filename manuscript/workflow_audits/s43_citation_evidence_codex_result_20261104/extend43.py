"""Lawful repositories and OA endpoints; never bypass subscriptions."""
from acquire43 import *
URLS={
'Varvenne2016_StrengtheningFCC':['https://infoscience.epfl.ch/record/222039/files/Theory_of_Strengthening_in_fcc_High_Entropy_Alloys_pre-print_1.pdf'],
'Guo2011_VEC':['https://ira.lib.polyu.edu.hk/bitstream/10397/4976/1/Guo_Effect_valence_electron.pdf'],
'Troparevsky2015_SinglePhaseCriteria':['https://journals.aps.org/prx/pdf/10.1103/PhysRevX.5.011041','https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevX.5.011041/fulltext'],
'Lundberg2017_SHAP':['https://proceedings.neurips.cc/paper_files/paper/2017/file/8a20a8621978632d76c43dfd28b67767-Paper.pdf'],
'Yue2025_TiSpinodalCladding':['https://api.elsevier.com/content/article/PII:S2238785424029260?httpAccept=text/xml','https://jmrt.elsevier.es/en-pdf-S2238785424029260'],
'TodaCaraballo2015_SSH':['https://eprints.soton.ac.uk/492436/'],
'An2023_MultipleStrainHardening':['https://juser.fz-juelich.de/record/1025106?ln=en'],
}
def run():
    rows=readcsv(OUT/'METADATA_AND_ACCESS.csv');attempts=readcsv(OUT/'PUBLIC_ACCESS_ATTEMPTS.csv')
    # G03 published-paper identity independently checked, not inferred from its repository filename.
    doi='10.1016/j.intermet.2026.109299';p=CACHE/(slug(doi)+'.crossref.json');u='https://api.crossref.org/works/'+quote(doi,safe='')
    if not p.exists():r=get(u);r.raise_for_status();p.write_bytes(r.content)
    m=json.loads(p.read_bytes())['message'];rows.append(dict(key='Lu2026_AgedCladMorphology',doi=doi,title='; '.join(m['title']),authors='; '.join(' '.join([a.get('given',''),a.get('family','')]).strip() for a in m['author']),journal='; '.join(m['container-title']),year=m.get('published',{}).get('date-parts',[['']])[0][0],volume=m.get('volume',''),issue=m.get('issue',''),pages=m.get('page',m.get('article-number','')),type=m['type'],publisher_url=m.get('resource',{}).get('primary',{}).get('URL',''),metadata_url=u,metadata_sha256=sha(p),abstract='',fulltext_path=str(CACHE/'G03_Chalmers_551882.txt'),fulltext_container=str(CACHE/'G03_Chalmers_551882.pdf'),fulltext_url='https://research.chalmers.se/publication/551882/file/551882_Fulltext.pdf',fulltext_status='LEGAL_VOR_PDF_ACQUIRED_NEEDS_REVIEW'))
    for key,urls0 in URLS.items():
        row=next((r for r in rows if r['key']==key),None);doi=DOIS.get(key,'');urls=list(urls0)
        if doi:
            u='https://api.openalex.org/works/https://doi.org/'+doi
            try:
                op=CACHE/(slug(doi)+'.openalex.json')
                if not op.exists():rr=get(u);rr.raise_for_status();op.write_bytes(rr.content)
                ob=json.loads(op.read_bytes());urls += [loc['pdf_url'] for loc in ob.get('locations',[]) if loc.get('is_oa') and loc.get('pdf_url') and 'arxiv' not in loc['pdf_url']];attempts.append(dict(key=key,doi=doi,url=u,status='OA_LOCATIONS_QUERIED',detail=';'.join(urls)))
            except Exception as e:attempts.append(dict(key=key,doi=doi,url=u,status='OA_QUERY_FAILED',detail=str(e)[:130]))
        for i,u in enumerate(list(dict.fromkeys(urls))[:5]):
            try:
                fp=CACHE/(slug(key)+'_source_'+str(i)+'.bin')
                if not fp.exists():rr=get(u);rr.raise_for_status();fp.write_bytes(rr.content)
                data=fp.read_bytes()
                if data.startswith(b'%PDF-'):
                    pdf=fp.with_suffix('.pdf');pdf.write_bytes(data);tp=fp.with_suffix('.txt');p0=subprocess.run(['pdftotext','-layout',str(pdf),str(tp)],capture_output=True,text=True);assert p0.returncode==0
                    if row:row.update(fulltext_path=str(tp),fulltext_container=str(pdf),fulltext_url=u,fulltext_status='LEGAL_REPOSITORY_FULLTEXT_ACQUIRED_NEEDS_REVIEW')
                    else:rows.append(dict(key=key,doi='',title='A Unified Approach to Interpreting Model Predictions',authors='Scott M. Lundberg; Su-In Lee',journal='Advances in Neural Information Processing Systems',year='2017',volume='30',issue='',pages='4765-4774',type='proceedings-article',publisher_url='https://proceedings.neurips.cc/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html',metadata_url=u,metadata_sha256=sha(pdf),fulltext_path=str(tp),fulltext_container=str(pdf),fulltext_url=u,fulltext_status='OFFICIAL_PROCEEDINGS_PDF_ACQUIRED_NEEDS_REVIEW'))
                    attempts.append(dict(key=key,doi=doi,url=u,status='PDF_ACQUIRED',sha256=sha(pdf)));print(key+' PDF acquired',flush=True);break
                soup=BeautifulSoup(data,'html.parser');txt=soup.get_text('\n',strip=True)
                if u.startswith('https://api.elsevier.com') and len(txt)>15000 and ('ce:section' in data.decode(errors='ignore') or 'Introduction' in txt):
                    tp=fp.with_suffix('.txt');tp.write_text(txt,encoding='utf-8');row.update(fulltext_path=str(tp),fulltext_container=str(fp),fulltext_url=u,fulltext_status='PUBLISHER_XML_FULLTEXT_ACQUIRED_NEEDS_REVIEW');attempts.append(dict(key=key,doi=doi,url=u,status='XML_FULLTEXT_ACQUIRED',sha256=sha(fp)));break
                attempts.append(dict(key=key,doi=doi,url=u,status='LANDING_NOT_FULLTEXT',characters=len(txt),detail=txt[:80]))
                # Follow only publicly advertised download links from an institutional record.
                if any(host in u for host in ['eprints.soton.ac.uk','juser.fz-juelich.de']):
                    from urllib.parse import urljoin
                    links=[urljoin(u,a['href']) for a in soup.find_all('a',href=True) if '.pdf' in a['href'].lower() and not a['href'].startswith('mailto:')]
                    for link in list(dict.fromkeys(links))[:2]:
                        rq=get(link);rq.raise_for_status()
                        if rq.content.startswith(b'%PDF-'):
                            pdf=fp.with_suffix('.pdf');pdf.write_bytes(rq.content);tp=fp.with_suffix('.txt');subprocess.run(['pdftotext','-layout',str(pdf),str(tp)],check=True,capture_output=True);row.update(fulltext_path=str(tp),fulltext_container=str(pdf),fulltext_url=link,fulltext_status='LEGAL_REPOSITORY_FULLTEXT_ACQUIRED_NEEDS_REVIEW');attempts.append(dict(key=key,doi=doi,url=link,status='PDF_ACQUIRED',sha256=sha(pdf)))
                if row and 'FULLTEXT_ACQUIRED' in row['fulltext_status']:break
            except Exception as e:attempts.append(dict(key=key,doi=doi,url=u,status='ACCESS_FAILED',detail=str(e)[:140]))
            table('METADATA_AND_ACCESS.csv',rows);table('PUBLIC_ACCESS_ATTEMPTS.csv',attempts)
        table('METADATA_AND_ACCESS.csv',rows);table('PUBLIC_ACCESS_ATTEMPTS.csv',attempts)
    print('Recorded',len(rows),'identities',flush=True)
if __name__=='__main__':run()
