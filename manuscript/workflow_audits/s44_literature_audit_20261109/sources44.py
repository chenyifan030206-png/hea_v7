"""Public-only metadata/full-text cache. GitHub credentials never enter this session."""
from audit44 import *
import requests,time
from bs4 import BeautifulSoup
DOIS=['10.1016/j.eng.2023.11.026','10.1038/s41524-023-01006-7','10.1111/j.2517-6161.1982.tb01195.x','10.1146/annurev-statistics-042720-124436','10.1038/s41524-025-01573-x','10.1016/j.jallcom.2026.187111','10.1021/acs.jctc.5c00143','10.1038/s41524-023-01012-9','10.1038/s41524-024-01358-8','10.1038/s41524-024-01457-6','10.1038/s41524-024-01342-2','10.1016/j.matdes.2025.115331','10.1039/D4DD00281D','10.1016/j.actamat.2022.118133']
def slug(s):return re.sub(r'[^a-zA-Z0-9.-]','_',s)
def fetch(url,path):
    path=Path(path)
    if path.exists():return path.read_bytes()
    s=requests.Session();s.trust_env=False;s.auth=None
    try:
        r=s.get(url,proxies=h.proxy(),timeout=(8,22));print(r.status_code,url,flush=True)
        logs.append(dict(url=url,status=r.status_code,bytes=len(r.content),auth='none; trust_env=False',final_url=r.url))
        if r.ok:path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(r.content);return r.content
    except Exception as e:logs.append(dict(url=url,status=type(e).__name__,bytes=0,auth='none',final_url=''));print(type(e).__name__,url,flush=True)
    return b''
logs=[]
def run():
    for doi in DOIS:
        data=fetch('https://api.crossref.org/works/'+doi,CACHE/'public'/(slug(doi)+'.json'))
        if data:
            m=json.loads(data)['message'];print(doi,m.get('title'),m.get('published'),m.get('page'),m.get('article-number'),flush=True)
    urls={
      'wen':'https://www.engineering.org.cn/engi/EN/10.1016/j.eng.2023.11.026',
      'khatamsaz':'https://www.nature.com/articles/s41524-023-01006-7',
      'schultz':'https://www.nature.com/articles/s41524-025-01573-x',
      'li':'https://www.nature.com/articles/s41524-023-01012-9',
      'liao24':'https://www.nature.com/articles/s41524-024-01358-8',
      'gao':'https://www.nature.com/articles/s41524-024-01457-6',
      'tradeoff':'https://www.nature.com/articles/s41524-024-01342-2',
      'myung':'https://pubs.rsc.org/en/content/articlehtml/2025/dd/d4dd00281d',
      'aitchison':'https://academic.oup.com/jrsssb/article/44/2/139/7027742',
      'greenacre':'https://www.annualreviews.org/content/journals/10.1146/annurev-statistics-042720-124436',
      'cao':'https://pubs.acs.org/doi/10.1021/acs.jctc.5c00143',
      'liao26':'https://www.sciencedirect.com/science/article/pii/S0925838826011795',
      'collaborative':'https://doi.org/10.1016/j.matdes.2025.115331'}
    for k,url in urls.items():
        b=fetch(url,CACHE/'public'/(k+'.html'))
        if b:
            soup=BeautifulSoup(b,'html.parser')
            for tag in soup(['script','style','nav','footer']):tag.decompose()
            text=soup.get_text('\n',strip=True);write(CACHE/'public'/(k+'.txt'),text)
    csvwrite(OUT/'PUBLIC_ACCESS_LOG.csv',logs)
if __name__=='__main__':run()
