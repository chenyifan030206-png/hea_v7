"""Controlled Section4.1 intake, provenance and QA. Public requests have no GitHub auth."""
import base64,csv,hashlib,json,re,subprocess,sys,shutil,time,os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/ch1_3_citation_local_final_20261029'))
from task import h,git,G
PIN='ab061e31e47816c5bbf992d04e02a557b05ebea3'
BASE='fix/s41-minimal-citations-20261102'
LATEX=ROOT/'manuscript/latex';CACHE=OUT/'.local_sources';BACK=OUT/'.local_backup'
CACHE.mkdir(exist_ok=True);BACK.mkdir(exist_ok=True)
def sha(p):
    v=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):v.update(b)
    return v.hexdigest()
def table(n,rs):
    rs=list(rs)
    if not rs:return
    with (OUT/n).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rs for k in r)));w.writeheader();w.writerows(rs)
def read(p):
    with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def norm(d):return re.sub(r'^https?://(?:dx\.)?doi.org/','',d.strip(),flags=re.I).lower()
def out(n,t):(OUT/n).write_text(t,encoding='utf-8')
def command(args,cwd=ROOT):return subprocess.check_output(args,cwd=cwd,stderr=subprocess.STDOUT).decode('utf-8',errors='replace')
def deps():
    seen=set();missing=[]
    def walk(p):
        if p in seen:return
        if not p.exists():missing.append(str(p));return
        seen.add(p);t=re.sub(r'(?<!\\)%[^\n]*','',p.read_text(encoding='utf-8-sig'))
        for x in re.findall(r'\\(?:input|include)\{([^}]+)\}',t):walk(LATEX/(x if Path(x).suffix else x+'.tex'))
        macros=dict(re.findall(r'\\newcommand\{(\\\w+)\}\{([^{}]*)\}',t))
        for x in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}',t):
            for key,value in macros.items():x=x.replace(key,value)
            q=LATEX/x;choices=[q] if q.suffix else [q.with_suffix(s) for s in ['.pdf','.png','.jpg','.jpeg','.eps']]
            hit=next((q for q in choices if q.exists()),None)
            if hit:seen.add(hit)
            else:missing.append(x)
    walk(LATEX/'main_elsevier.tex');seen.add(LATEX/'bib/references.bib')
    return seen,missing
def intake():
    assert not (OUT/'BASELINE.json').exists(),'Never replace initial baseline'
    for n,args in [('GIT_STATUS_BEFORE.txt',['git','status','--short','--branch']),('GIT_BRANCH_BEFORE.txt',['git','branch','-vv']),('GIT_LOG_BEFORE.txt',['git','log','--oneline','--graph','--decorate','--all','-8']),('GIT_REMOTES_BEFORE.txt',['git','remote','-v']),('GIT_LFS_BEFORE.txt',['git','lfs','env'])]:
        t=command(args)
        # Remote URLs may contain credentials in unusual setups; never persist userinfo.
        t=re.sub(r'(https?://)[^/@\s]+:[^/@\s]+@',r'\1[REDACTED]@',t);out(n,t)
    v=h.gh('/pulls/18');assert v['head']['sha']==PIN and not v['merged']
    pfxs=['manuscript/workflow_audits/s41_minimal_citation_correction_20261102/','manuscript/workflow_audits/s41_citation_evidence_review_20261029/']
    tree=h.gh('/git/trees/'+PIN,params={'recursive':'1'})['tree'];dest=OUT/'intake';dest.mkdir(exist_ok=True)
    traces=[]
    for r in tree:
        if r['type']=='blob' and any(r['path'].startswith(p) for p in pfxs):
            b=base64.b64decode(h.gh('/contents/'+r['path'],params={'ref':PIN})['content']);p=dest/Path(r['path']).name;p.write_bytes(b)
            traces.append(dict(source_path=r['path'],commit=PIN,sha256=sha(p),used_for='Approved review and execution instructions',modified='NO'))
    for path in ['manuscript/latex/sections/04_results_discussion.tex','manuscript/latex/bib/references.bib']:
        b=base64.b64decode(h.gh('/contents/'+path,params={'ref':PIN})['content']);(CACHE/('PR18_'+Path(path).name)).write_bytes(b)
    out('PR18_ACTUAL_PATCH.json',json.dumps(h.gh('/pulls/18/files',params={'per_page':100}),ensure_ascii=False,indent=2))
    active,missing=deps();assert not missing,missing
    backups=set(active)|{LATEX/'main_elsevier.pdf',LATEX/'main_elsevier.log',LATEX/'main_elsevier.aux',LATEX/'main_elsevier.bbl',LATEX/'main_elsevier.blg'}
    for p in backups:
        if p.exists():q=BACK/p.relative_to(ROOT);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
    table('RESTORABLE_BACKUP_MANIFEST.csv',[dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),bytes=p.stat().st_size,backup='.local_backup/'+p.relative_to(ROOT).as_posix()) for p in sorted(backups) if p.exists()])
    protect=set(active)
    prior=ROOT/'manuscript/workflow_audits/ch4_5_ppt_literature_codex_20261029/PROTECTED_BEFORE.csv'
    if prior.exists():
        for r in read(prior):
            p=Path(r['path']);p=p if p.is_absolute() else ROOT/p
            if p.exists():protect.add(p)
    for folder in ['models','manuscript/latex/exp']:
        protect.update(p for p in (ROOT/folder).rglob('*') if p.is_file())
    allowed={LATEX/'sections/04_results_discussion.tex',LATEX/'bib/references.bib',LATEX/'main_elsevier.pdf'}
    table('PROTECTED_BEFORE.csv',[dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),sha256=sha(p),role='AUTHORIZED_TARGET' if p in allowed else 'PROTECTED_UNCHANGED') for p in sorted(protect)])
    table('SOURCE_TRACE_MAP.csv',traces+[dict(source_path=p.relative_to(ROOT).as_posix(),commit='LOCAL_FORMAL_BASELINE',sha256=sha(p),used_for='Formal active dependency; source-first baseline',modified='NO_AT_INTAKE') for p in sorted(active)])
    baseline=dict(date='2026-11-02',reviewed_commit=PIN,local_head=command(['git','rev-parse','HEAD']).strip(),index_sha256=hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest(),pdf_sha256=sha(LATEX/'main_elsevier.pdf'),pdf_info=command(['pdfinfo',str(LATEX/'main_elsevier.pdf')]),processes=command(['powershell','-NoProfile','-Command','Get-Process xelatex,latexmk,bibtex,xdvipdfmx -ErrorAction SilentlyContinue | Select-Object Name,Id | ConvertTo-Json']) if False else 'Check separately before build',dependencies=len(active),protected_files=len(protect))
    out('BASELINE.json',json.dumps(baseline,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in baseline.items() if k!='pdf_info'},ensure_ascii=False),flush=True)
SIX={
'SmallDataMaterialsML2023':'10.1038/s41524-023-01000-z',
'Borg2020_MPEAPropertiesPhases':'10.1038/s41597-020-00768-9',
'CompositionHardnessHEA2023':'10.1016/j.jallcom.2023.171735',
'Zhang2025_ElementalNumericHEA':'10.1038/s41524-025-01560-2',
'He2025_BCCFCC_RHEA':'10.1038/s41524-025-01597-3',
'Zhao2024DescriptorPhaseMap':'10.1039/d3ta06402f'}
def verify():
    from bs4 import BeautifulSoup
    rows=[];requests=[]
    for key,d in SIX.items():
        u='https://api.crossref.org/works/'+d
        r=h.public_get(u);r.raise_for_status();m=r.json()['message'];assert norm(m['DOI'])==d
        (CACHE/(key+'_crossref.json')).write_text(json.dumps(m,ensure_ascii=False),encoding='utf-8')
        pub=m.get('resource',{}).get('primary',{}).get('URL','')
        if d.startswith('10.1038/'):pub='https://www.nature.com/articles/'+d.split('/',1)[1]+'?error=cookies_not_supported'
        if d.startswith('10.1039/'):pub='https://pubs.rsc.org/en/content/articlelanding/2024/ta/d3ta06402f'
        try:
            r=h.public_get(pub);r.raise_for_status();(CACHE/(key+'_publisher.html')).write_bytes(r.content)
            t=BeautifulSoup(r.content,'html.parser').get_text('\n',strip=True);(CACHE/(key+'_publisher.txt')).write_text(t,encoding='utf-8')
            requests.append(dict(key=key,url=pub,status='RETRIEVED',bytes=len(r.content),sha256=sha(CACHE/(key+'_publisher.html'))))
        except Exception as e:requests.append(dict(key=key,url=pub,status='ACCESS_FAILED',error=str(e)))
        rows.append(dict(key=key,doi=d,title=m.get('title',[''])[0],authors='; '.join(a.get('given','')+' '+a.get('family','') for a in m.get('author',[])),journal=m.get('container-title',[''])[0],year=m.get('published',m.get('issued',{})).get('date-parts',[['']])[0][0],volume=m.get('volume',''),issue=m.get('issue',''),pages=m.get('page',m.get('article-number','')),publisher_url=pub,metadata_url=u))
        print(key,rows[-1]['title'],flush=True)
        table('VERIFIED_METADATA.csv',rows);table('PUBLIC_ACCESS_LOG.csv',requests)
    for name,u in [('nature_metrics','https://www.nature.com/nature-portfolio/about-journals/journal-metrics'),('rsc_metrics','https://www.rsc.org/publishing/journals/journal-of-materials-chemistry-a'),('jac_metrics','https://www.sciencedirect.com/journal/journal-of-alloys-and-compounds/about/insights')]:
        try:
            r=h.public_get(u);r.raise_for_status();(CACHE/(name+'.html')).write_bytes(r.content);t=BeautifulSoup(r.content,'html.parser').get_text('\n',strip=True);(CACHE/(name+'.txt')).write_text(t,encoding='utf-8');status='RETRIEVED'
        except Exception as e:status='ACCESS_FAILED '+str(e)
        requests.append(dict(key=name,url=u,status=status));print(name,status,flush=True)
    table('PUBLIC_ACCESS_LOG.csv',requests)
if __name__=='__main__':globals()[sys.argv[1]]()
