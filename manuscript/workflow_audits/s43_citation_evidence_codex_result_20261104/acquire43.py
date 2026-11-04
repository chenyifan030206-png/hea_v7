"""Public DOI metadata/fulltext acquisition; no GitHub credentials on public requests."""
from core43 import *
from urllib.parse import quote
import time,requests
from bs4 import BeautifulSoup
DOIS={
'Lee2022_MPEAPhaseInterpretability':'10.1038/s41524-022-00704-y',
'Maresca2020_ScrewStrengtheningBCC':'10.1016/j.actamat.2019.10.007',
'Feng2021_DuctileB2':'10.1038/s41467-021-23689-6',
'Varvenne2016_StrengtheningFCC':'10.1016/j.actamat.2016.07.040',
'YinCurtin2019_FCCMisfit':'10.1038/s41524-019-0151-x',
'TodaCaraballo2015_SSH':'10.1016/j.actamat.2014.11.014',
'Liang2026_SizeStiffnessMisfit':'10.1038/s41524-025-01910-0',
'Troparevsky2015_SinglePhaseCriteria':'10.1103/PhysRevX.5.011041',
'Chen2021_SROStrengthDuctility':'10.1038/s41467-021-25264-5',
'Yue2025_TiSpinodalCladding':'10.1016/j.jmrt.2024.12.123',
'An2023_MultipleStrainHardening':'10.1016/j.actamat.2022.118516',
'Guo2025_CellDislocation':'10.1038/s41467-025-56710-3',
'Ren2023_RapidSolidification':'10.1038/s41467-023-43563-x',
'Guo2011_VEC':'10.1063/1.3587228',
'Yin2020_NiCoCrMisfit':'10.1038/s41467-020-16083-1',
'Zhang2026_DislocationMobility':'10.1038/s41524-025-01942-6',
}
def slug(s):return re.sub('[^A-Za-z0-9]+','_',s).strip('_')
def get(url,timeout=40):
    assert not url.startswith('https://api.github.com');return h.public_get(url,timeout=timeout) if False else h.public_get(url)
def acquire():
    rows=[];attempts=[]
    for key,doi in DOIS.items():
        url='https://api.crossref.org/works/'+quote(doi,safe='');p=CACHE/(slug(doi)+'.crossref.json')
        try:
            if not p.exists():r=get(url);r.raise_for_status();p.write_bytes(r.content)
            m=json.loads(p.read_bytes())['message'];publisher=m.get('resource',{}).get('primary',{}).get('URL','');row=dict(key=key,doi=doi,title='; '.join(m.get('title',[])),authors='; '.join(' '.join([a.get('given',''),a.get('family','')]).strip() for a in m.get('author',[])),journal='; '.join(m.get('container-title',[])),year=m.get('published',{}).get('date-parts',[['']])[0][0],published_online=m.get('published-online',{}).get('date-parts',[[]])[0],published_print=m.get('published-print',{}).get('date-parts',[[]])[0],volume=m.get('volume',''),issue=m.get('issue',''),pages=m.get('page',m.get('article-number','')),type=m.get('type'),publisher_url=publisher,metadata_url=url,metadata_sha256=sha(p),abstract=BeautifulSoup(m.get('abstract',''),'html.parser').get_text(' ',strip=True),fulltext_path='',fulltext_container='',fulltext_url='',fulltext_status='NOT_ACQUIRED')
            urls=['https://www.nature.com/articles/'+doi.split('/',1)[1]] if doi.startswith('10.1038/') else [publisher]
            for u in urls:
                try:
                    fp=CACHE/(slug(doi)+'.html');tp=CACHE/(slug(doi)+'.txt')
                    if fp.exists():data=fp.read_bytes()
                    else:
                        rr=get(u);rr.raise_for_status();data=rr.content;fp.write_bytes(data)
                    soup=BeautifulSoup(data,'html.parser');article=soup.select_one('article') or soup.select_one('main');text=article.get_text('\n',strip=True) if article else soup.get_text('\n',strip=True);tp.write_text(text,encoding='utf-8');full=bool(len(text)>14000 and re.search('Methods|methodology|Experimental|Results|Introduction|RESULTS|INTRODUCTION',text))
                    row.update(fulltext_path=str(tp),fulltext_container=str(fp),fulltext_url=u,fulltext_status='PUBLISHER_TEXT_ACQUIRED_NEEDS_CLAIM_REVIEW' if full else 'LANDING_OR_ABSTRACT_ONLY');attempts.append(dict(key=key,doi=doi,url=u,status=row['fulltext_status'],characters=len(text),sha256=sha(fp)))
                except Exception as e:attempts.append(dict(key=key,doi=doi,url=u,status='ACCESS_FAILED',detail=str(e)[:150]))
            rows.append(row)
        except Exception as e:attempts.append(dict(key=key,doi=doi,url=url,status='METADATA_FAILED',detail=str(e)[:150]))
        table('METADATA_AND_ACCESS.csv',rows);table('PUBLIC_ACCESS_ATTEMPTS.csv',attempts);print(key+' '+(rows[-1]['fulltext_status'] if rows and rows[-1]['key']==key else 'FAILED'),flush=True);time.sleep(.2)
    # Separately supplied legitimate OA candidate; never upload its copyrighted content.
    u='https://research.chalmers.se/publication/551882/file/551882_Fulltext.pdf';p=CACHE/'G03_Chalmers_551882.pdf'
    try:
        if not p.exists():r=get(u);r.raise_for_status();assert r.content.startswith(b'%PDF-');p.write_bytes(r.content)
        tp=CACHE/'G03_Chalmers_551882.txt';subprocess.run(['pdftotext','-layout',str(p),str(tp)],check=True);attempts.append(dict(key='G03_CANDIDATE',url=u,status='LEGAL_PDF_ACQUIRED_NEEDS_REVIEW',sha256=sha(p),text_path=str(tp)))
    except Exception as e:attempts.append(dict(key='G03_CANDIDATE',url=u,status='ACCESS_FAILED',detail=str(e)[:150]))
    table('PUBLIC_ACCESS_ATTEMPTS.csv',attempts)

if __name__=='__main__':acquire()
