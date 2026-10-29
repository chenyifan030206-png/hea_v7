from execution import *
import time
cmd=['latexmk','-g','-xelatex','-interaction=nonstopmode','-file-line-error','-halt-on-error','main_elsevier.tex']
start=time.time()
with (A/'FINAL_BUILD_CONSOLE.txt').open('w',encoding='utf-8') as f:
    p=subprocess.run(cmd,cwd=ROOT/'manuscript/latex',stdout=f,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace')
(A/'BUILD_EXIT.json').write_text(json.dumps({'command':cmd,'exit_code':p.returncode,'seconds':round(time.time()-start,2)}),encoding='utf-8')
print('Final standalone build exit:',p.returncode,flush=True)
sys.exit(p.returncode)
