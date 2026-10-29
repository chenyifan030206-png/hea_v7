from task import *
OUT=A/'.local_sources'
def get(name,url):
    try:
        r=h.public_get(url);row={'name':name,'url':url,'status':r.status_code,'bytes':len(r.content)}
        if r.status_code==200:
            ext='.pdf' if r.content.startswith(b'%PDF') else '.json' if 'json' in r.headers.get('Content-Type','') else '.html'
            p=OUT/(name+ext);p.write_bytes(r.content);row['sha256']=digest(p)
            if ext=='.pdf':subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],check=True,capture_output=True)
        print(json.dumps(row),flush=True);return row
    except Exception as e:
        row={'name':name,'url':url,'status':type(e).__name__};print(json.dumps(row),flush=True);return row
def run():
    rows=[]
    for name,url in [
        ('Zhao2025','https://scholars.cityu.edu.hk/ws/portalfiles/portal/306509266/306485895.pdf'),
        ('Wu2022Publisher','https://api.elsevier.com/content/article/PII:S0925838822031425?httpAccept=text/xml'),
        ('Wu2022PDF','https://www.sciencedirect.com/science/article/pii/S0925838822031425/pdfft'),
        ('JosephFigshare','https://api.figshare.com/v2/articles/20625780'),
        ('Li2023PDF','https://www.science.org/doi/pdf/10.1126/science.add7857'),
        ('LiPubmed','https://pubmed.ncbi.nlm.nih.gov/36634172/'),
        ('Du2021Crossref','https://api.crossref.org/works/10.1016/j.surfcoat.2021.127617'),
        ('Du2021Openalex','https://api.openalex.org/works/https://doi.org/10.1016/j.surfcoat.2021.127617')]:rows.append(get(name,url))
    p=OUT/'JosephFigshare.json'
    if p.exists():
        data=json.loads(p.read_text());print(json.dumps({'joseph_files':data.get('files'),'description':data.get('description')}),flush=True)
        for i,f in enumerate(data.get('files',[])):
            if f.get('download_url'):rows.append(get('Joseph2022Full'+str(i),f['download_url']))
    table('FULLTEXT_ACCESS_LOG.csv',rows)
if __name__=='__main__':run()
