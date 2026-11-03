"""Lawful institution/publisher retrieval; no private authentication or preprints."""
from acquire_review import *

def run():
    rows=readcsv(OUT/'METADATA_ACQUISITION.csv');logs=[]
    targets=[('10.1016/j.actamat.2024.120516','https://scholars.cityu.edu.hk/en/publications/unusual-deformation-mechanisms-evoked-by-hetero-zone-interaction-/'),('correction_56710','https://www.nature.com/articles/s41467-025-57921-4')]
    for doi,u in targets:
        try:
            rr=get(u,timeout=25);rr.raise_for_status();soup=BeautifulSoup(rr.content,'html.parser');fp=CACHE/(slug(doi)+'.access.html');fp.write_bytes(rr.content)
            logs.append(dict(doi=doi,url=u,status='PUBLIC_PAGE',sha256=sha(fp)))
            if doi.startswith('correction'):
                (CACHE/'guo_correction.txt').write_text(soup.get_text('\n',strip=True),encoding='utf-8');continue
            links=[a['href'] for a in soup.select('a[href]') if '/files/' in a['href'] and '.pdf' in a['href']]
            for href in links[:2]:
                from urllib.parse import urljoin
                href=urljoin(u,href);pr=get(href,timeout=30)
                logs.append(dict(doi=doi,url=href,status=str(pr.status_code),sha256=''))
                if pr.status_code==200 and pr.content.startswith(b'%PDF-'):
                    p=CACHE/(slug(doi)+'.lawful.pdf');p.write_bytes(pr.content);t=CACHE/(slug(doi)+'.pdf.txt');subprocess.run(['pdftotext','-layout',str(p),str(t)],check=True)
                    row=next(r for r in rows if r['doi']==doi);row.update(fulltext_path=str(t),fulltext_url=href,fulltext_sha256=sha(p),fulltext_acquisition='PUBLIC_INSTITUTION_POSTPRINT_REVIEW_PENDING');break
        except Exception as e:logs.append(dict(doi=doi,url=u,status='ACCESS_FAILED '+str(e)[:180],sha256=''))
    # Explicitly keep a preprint location out of evidence even if an OA index lists it.
    logs.append(dict(doi='10.1016/j.jallcom.2025.180999',url='SSRN location from OpenAlex',status='EXCLUDED_PREPRINT; prior HTTP403 produced no full text',sha256=''))
    table('SUPPLEMENTAL_ACCESS_LOG.csv',logs);table('METADATA_ACQUISITION.csv',rows)
    print(logs,flush=True)
if __name__=='__main__':run()
