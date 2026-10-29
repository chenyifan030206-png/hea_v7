"""Bounded PR11 review response. No scientific pipelines or broad discovery."""
from pathlib import Path
import sys,json,csv,hashlib,subprocess,base64,importlib.util
ROOT=Path(__file__).resolve().parents[3];A=Path(__file__).resolve().parent
OLD=ROOT/'manuscript/workflow_audits/ch1_3_literature_expansion_execution_20261029'
sys.path.insert(0,str(OLD));from execution import h
BASE='773c0065b852be2670ef3c240c15d5913c0dced7'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def table(name,rows):
    with (A/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def intake():
    pr=h.gh('/pulls/11');assert pr['head']['sha']==BASE and pr['draft'] and not pr['merged']
    for i in [5694285212,5694357196]:
        r=h.gh('/pulls/11/reviews/'+str(i));(A/('REVIEW_'+str(i)+'.md')).write_text(r['body'],encoding='utf-8')
    rows=[]
    for r in csv.DictReader((OLD/'PROTECTED_AFTER.csv').open(encoding='utf-8-sig')):
        p=ROOT/r['path'];assert digest(p)==r['after_sha256'],r['path']
        rows.append({'path':r['path'],'sha256':digest(p)})
    table('PROTECTED_BEFORE.csv',rows)
    for rel in ['manuscript/latex/sections/01_introduction.tex','manuscript/latex/sections/02_collaborative_screening_framework.tex','manuscript/latex/sections/03_materials_methods.tex','manuscript/latex/sections/04_results_discussion.tex','manuscript/latex/sections/05_conclusions.tex','manuscript/latex/bib/references.bib','manuscript/PROJECT_HANDOFF_LOG.md']:
        p=ROOT/rel;out=A/'.local_before'/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(p.read_bytes())
        remote=h.gh('/contents/'+rel,params={'ref':BASE})
        if rel.endswith(('04_results_discussion.tex','05_conclusions.tex')):
            assert base64.b64decode(remote['content']).replace(b'\r\n',b'\n')==p.read_bytes().replace(b'\r\n',b'\n'),rel
        else:assert remote['sha']==hashlib.sha1(f'blob {p.stat().st_size}\0'.encode()+p.read_bytes()).hexdigest(),rel
    (A/'BASE.json').write_text(json.dumps({'commit':BASE,'head':pr['head']['ref'],'private':h.gh('')['private'],'reviews':[5694285212,5694357196],'final_review':5694357196},indent=2),encoding='utf-8')
    print('baseline verified',len(rows))
def acquire():
    out=A/'.local_sources';out.mkdir(exist_ok=True);rows=[]
    for name,doi in [('Wu2022','10.1016/j.jallcom.2022.166751'),('Zhao2025','10.1007/s44210-025-00055-5'),('Joseph2022','10.1016/j.msea.2022.142620'),('Li2023','10.1126/science.add7857')]:
        for source,url in [('crossref','https://api.crossref.org/works/'+doi),('openalex','https://api.openalex.org/works/https://doi.org/'+doi)]:
            try:
                r=h.public_get(url);data=r.json() if r.status_code==200 else {}; (out/(name+'_'+source+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
                rows.append({'paper':name,'doi':doi,'source':source,'url':url,'status':r.status_code})
                if source=='crossref' and data:
                    m=data['message'];print(name,json.dumps({k:m.get(k) for k in ['title','author','volume','issue','page','published','link']},ensure_ascii=False),flush=True)
                if source=='openalex' and data:print(name,json.dumps({'oa':data.get('open_access'),'locations':[x.get('pdf_url') or x.get('landing_page_url') for x in data.get('locations',[])]}),flush=True)
            except Exception as e:rows.append({'paper':name,'doi':doi,'source':source,'url':url,'status':type(e).__name__})
    table('TARGETED_ACCESS_LOG.csv',rows)
if __name__=='__main__':{'intake':intake,'acquire':acquire}[sys.argv[1]]()
