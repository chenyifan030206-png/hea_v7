"""Compile the formal source without writing through a reader-held PDF lock."""
import subprocess,json,re,shutil
from pypdf import PdfReader
import s35_sync as t

flags=['-no-pdf','-interaction=nonstopmode','-file-line-error','-halt-on-error','main_elsevier.tex']
pending=t.A/'.local_backups/formal_compiled_pending.pdf'
commands=[['xelatex',*flags],['bibtex','main_elsevier'],['xelatex',*flags],['xelatex',*flags],['xdvipdfmx','-E','-o',str(pending),'main_elsevier.xdv']]
results=[]
for n,cmd in enumerate(commands,1):
    with (t.A/f'formal_pending_command_{n}.txt').open('wb') as f:r=subprocess.run(cmd,cwd=t.L,stdout=f,stderr=subprocess.STDOUT)
    results.append({'command':cmd,'exit_code':r.returncode})
    if r.returncode:raise RuntimeError('Formal source compile failed at command '+str(n))
log=(t.L/'main_elsevier.log').read_text(encoding='utf-8',errors='replace')
patterns={'fatal':r'(?im)^!|Fatal error|Emergency stop','undefined_citations':r'(?im)^.*Citation.*undefined.*$','undefined_references':r'(?im)^.*Reference.*undefined.*$','duplicate_labels':r'(?im)^.*(?:multiply defined|duplicate label).*$','overfull_hbox':r'Overfull \\hbox','underfull_hbox':r'Underfull \\hbox','overfull_vbox':r'Overfull \\vbox','missing_characters':r'Missing character'}
counts={k:len(re.findall(v,log)) for k,v in patterns.items()}
result={'formal_source_compiled':True,'default_pdf_updated':False,'reason':'Default PDF write blocked by reader; compiled fresh formal source to an audit-local temporary output','commands':results,'pages':len(PdfReader(pending).pages),'counts':counts,'pending_pdf_sha256':t.sha(pending)}
t.js('FORMAL_PENDING_BUILD.json',result)
shutil.copy2(t.L/'main_elsevier.log',t.A/'FORMAL_PENDING_FULL_LOG.txt')
print(json.dumps(result,ensure_ascii=False))
