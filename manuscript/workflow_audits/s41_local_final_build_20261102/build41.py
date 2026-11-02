"""Serial formal build after any editor build has ended; archive genuine outputs."""
from task41 import *
import psutil

def active_tex():
    names={'latexmk.exe','xelatex.exe','bibtex.exe','xdvipdfmx.exe'}
    return [(p.pid,p.info.get('name')) for p in psutil.process_iter(['name']) if p.info.get('name','').lower() in names]

def run():
    start=time.time()
    while active_tex():
        if time.time()-start>240:raise RuntimeError('Existing TeX process still active. Do not start a concurrent build.')
        print('Waiting for editor TeX build:',active_tex(),flush=True);time.sleep(8)
    pdf=LATEX/'main_elsevier.pdf'
    before=dict(sha256=sha(pdf),mtime=pdf.stat().st_mtime,size=pdf.stat().st_size)
    args=['latexmk','-g','-xelatex','-interaction=nonstopmode','-file-line-error','-halt-on-error','main_elsevier.tex']
    started=time.time()
    with (OUT/'BUILD_CONSOLE.log').open('wb') as f:
        result=subprocess.run(args,cwd=LATEX,stdout=f,stderr=subprocess.STDOUT)
    after=dict(sha256=sha(pdf),mtime=pdf.stat().st_mtime,size=pdf.stat().st_size)
    v=dict(command=' '.join(args),cwd=str(LATEX),exit_code=result.returncode,start_unix=started,finish_unix=time.time(),waited_for_editor_seconds=started-start,before=before,after=after,alternate_jobname=False,pdf_path=str(pdf),fresh_output=after['mtime']>=started and after['sha256']!=before['sha256'])
    for suffix in ['log','aux','bbl','blg','fls','fdb_latexmk']:
        p=LATEX/('main_elsevier.'+suffix)
        if p.exists():shutil.copy2(p,OUT/p.name)
    v['pdfinfo']=command(['pdfinfo',str(pdf)])
    out('BUILD_EXIT.json',json.dumps(v,ensure_ascii=False,indent=2));print(json.dumps(v,ensure_ascii=False),flush=True)
    assert result.returncode==0 and v['fresh_output'],'Build must genuinely succeed and replace formal PDF'

if __name__=='__main__':run()
