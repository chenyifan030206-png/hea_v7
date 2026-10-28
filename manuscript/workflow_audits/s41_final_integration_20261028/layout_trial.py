"""Isolated float-barrier experiment; never changes the formal source or figures."""
import s41_task as t
import re,shutil,subprocess,os,json
D=t.A/'.local_backups/layout_trial';D.mkdir(parents=True,exist_ok=True)
paths={'main_elsevier.tex','main_elsevier.bbl'}
for line in (t.L/'main_elsevier.fls').read_text(encoding='utf-8').splitlines():
    if not line.startswith('INPUT '):continue
    p=t.Path(line[6:])
    if p.is_absolute():continue
    if (t.L/p).is_file() and p.suffix.lower() in ['.tex','.sty','.bib','.png','.pdf','.jpg','.eps','.bst','.cls']:paths.add(p.as_posix())
for rel in sorted(paths):
    dst=D/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(t.L/rel,dst)
p=D/'sections/04_results_discussion.tex';s=p.read_text(encoding='utf-8');s=s.replace(t.END.decode(),'\\FloatBarrier\n\n'+t.END.decode(),1);p.write_text(s,encoding='utf-8')
cmds=[['xelatex','-no-pdf','-interaction=nonstopmode','-halt-on-error','main_elsevier.tex']]*2+[['xdvipdfmx','-E','-o','main_elsevier.pdf','main_elsevier.xdv']]
for i,cmd in enumerate(cmds):
    with (D/f'command-{i}.log').open('wb') as f:r=subprocess.run(cmd,cwd=D,stdout=f,stderr=subprocess.STDOUT)
    assert r.returncode==0,(cmd,r.returncode)
from pypdf import PdfReader
r=PdfReader(D/'main_elsevier.pdf');aux=(D/'main_elsevier.aux').read_text(encoding='utf-8');dest=r.named_destinations;result={'pages':len(r.pages),'trial':'FloatBarrier at end4.1; author prose untouched; no production edit','locations':[]}
for label,tail in re.findall(r'\\newlabel\{([^}]+)\}(.*)',aux):
    if label in ['subsec:data_task_role','subsec:surrogate_performance','fig:data_task_role']:
        anchor=re.search(r'\}\{([^{}]+)\}\{\}\}',tail);result['locations'].append({'label':label,'physical_page':r.get_destination_page_number(dest[anchor[1]])+1})
for n in [10,11,12]:subprocess.run(['pdftoppm','-f',str(n),'-l',str(n),'-singlefile','-r','115','-png',str(D/'main_elsevier.pdf'),str(t.A/f'barrier-trial-page-{n}')],capture_output=True,check=True)
t.js('LAYOUT_BARRIER_TRIAL.json',result);print(json.dumps(result))
