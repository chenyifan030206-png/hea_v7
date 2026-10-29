from task import *
import time
cmd=['latexmk','-g','-xelatex','-interaction=nonstopmode','-file-line-error','-halt-on-error','main_elsevier.tex']
pdf=ROOT/'manuscript/latex/main_elsevier.pdf';before={'sha256':digest(pdf),'mtime_ns':pdf.stat().st_mtime_ns,'size':pdf.stat().st_size};start=time.time()
active=subprocess.check_output(['powershell','-NoProfile','-Command',"@(Get-Process xelatex,latexmk,xdvipdfmx,bibtex -ErrorAction SilentlyContinue).Count"]).decode().strip();assert active=='0','Do not race another manuscript build'
with (A/'BUILD_CONSOLE.txt').open('w',encoding='utf-8') as f:
    p=subprocess.run(cmd,cwd=ROOT/'manuscript/latex',stdout=f,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace')
after={'sha256':digest(pdf),'mtime_ns':pdf.stat().st_mtime_ns,'size':pdf.stat().st_size}
(A/'BUILD_EXIT.json').write_text(json.dumps({'command':cmd,'exit_code':p.returncode,'seconds':round(time.time()-start,2),'pdf_before':before,'pdf_after':after,'pdf_written_this_run':after['mtime_ns']>before['mtime_ns']},indent=2),encoding='utf-8');print('Build exit',p.returncode);sys.exit(p.returncode)
