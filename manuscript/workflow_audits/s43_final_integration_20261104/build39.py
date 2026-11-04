"""Serial formal XeLaTeX/BibTeX build; real outputs, no manual bbl edits."""
from core39 import *
import time
def build(tag='first'):
    logs=[]
    for i,args in enumerate([['xelatex','-interaction=nonstopmode','-file-line-error','-halt-on-error','main_elsevier.tex'],['bibtex','main_elsevier'],['xelatex','-interaction=nonstopmode','-file-line-error','-halt-on-error','main_elsevier.tex'],['xelatex','-interaction=nonstopmode','-file-line-error','-halt-on-error','main_elsevier.tex']],1):
        start=time.time();p=subprocess.run(args,cwd=LATEX,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        dest=OUT/'build_logs'/f'{tag}_{i}.txt';dest.parent.mkdir(exist_ok=True);dest.write_bytes(p.stdout)
        logs.append(dict(step=i,command=' '.join(args),exit_code=p.returncode,elapsed_s=round(time.time()-start,2),stdout=dest.relative_to(OUT).as_posix()))
        print(tag,i,'exit',p.returncode,'seconds',logs[-1]['elapsed_s'],flush=True)
        table('BUILD_COMMANDS_'+tag+'.csv',logs)
        if p.returncode:raise RuntimeError('Build failed; see '+str(dest))
    for ext in ['log','blg','aux','bbl','out']:
        p=LATEX/('main_elsevier.'+ext)
        if p.exists():shutil.copyfile(p,OUT/'build_logs'/('final.'+ext))
    print('PDF SHA256',sha(ROOT/PDF),flush=True)
if __name__=='__main__':build(sys.argv[1] if len(sys.argv)>1 else 'first')
