"""Append one fast-forward commit to the existing Draft PR using isolated objects."""
from task import *
import os
G=OLD/'.local_publication.git';BRANCH='codex/ch1-3-literature-integration-20261029'
def git(*args,data=None,env=None):
    p=subprocess.run(['git','--git-dir='+str(G),*args],input=data,capture_output=True,env=env,cwd=ROOT)
    if p.returncode:raise RuntimeError(p.stderr.decode(errors='replace')[-1600:])
    return p.stdout.decode(errors='replace').strip()
def run():
    assert h.gh('')['private'];pr=h.gh('/pulls/11');assert pr['draft'] and not pr['merged'] and pr['head']['sha']==BASE
    assert git('ls-remote','origin','refs/heads/'+BRANCH).split()[0]==BASE
    pdf=ROOT/'manuscript/latex/main_elsevier.pdf';q=json.loads((A/'QA_RESULTS.json').read_text());assert digest(pdf)==q['pdf_sha256']
    r=subprocess.run(['git','--git-dir='+str(G),'lfs','clean','--','manuscript/latex/main_elsevier.pdf'],input=pdf.read_bytes(),capture_output=True,cwd=ROOT)
    assert r.returncode==0 and ('oid sha256:'+digest(pdf)).encode() in r.stdout
    pointer=r.stdout;(A/'PDF_LFS_POINTER.txt').write_bytes(pointer)
    print(git('lfs','push','--object-id','origin',digest(pdf)),flush=True)
    files={p:ROOT/p for p in ['manuscript/latex/sections/01_introduction.tex','manuscript/latex/sections/03_materials_methods.tex','manuscript/latex/bib/references.bib','manuscript/PROJECT_HANDOFF_LOG.md','manuscript/latex/main_elsevier.pdf']}
    for p in A.rglob('*'):
        rel=p.relative_to(A)
        if not p.is_file() or any(x.startswith('.local_') or x=='__pycache__' for x in rel.parts):continue
        if p.name.startswith('PUBLICATION_'):continue
        files[p.relative_to(ROOT).as_posix()]=p
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'controlled-index');git('read-tree',BASE,env=env)
    for path,p in sorted(files.items()):
        data=pointer if path=='manuscript/latex/main_elsevier.pdf' else p.read_bytes()
        oid=git('hash-object','-w','--stdin',data=data);git('update-index','--add','--cacheinfo','100644,'+oid+','+path,env=env)
    tree=git('write-tree','--missing-ok',env=env)
    sha=git('commit-tree',tree,'-p',BASE,'-m','fix: address PR11 final citation evidence and duplicate-reference review')
    git('update-ref','refs/heads/'+BRANCH,sha,BASE)
    print('Pushing follow-up',sha,flush=True);print(git('push','origin','refs/heads/'+BRANCH+':refs/heads/'+BRANCH),flush=True)
    assert git('ls-remote','origin','refs/heads/'+BRANCH).split()[0]==sha
    body=pr['body']+'\n\n## Final author-review response\n\nFollow-up to reviews5694285212/5694357196, latter controlling. Four requested repeat keys now each occur once in Chapters1-3: Joseph[11],Kaspar[12],Chao[15],Alvi[21]. Chapters1-3 has34 unique works/34 occurrences, ascending citation groups; whole document61 numbered references. Added Wu2022[10] and Du2021[16] as narrow original-research abstract-supported sources, and full-text-checked Zhao2025[25] methodological review. Clarified Chen/Li attribution, removed Chao from process definition, separated observed dilution from substrate-sensitive cracking, dropped unsupported remelting/stress/porosity compound claims. No full-text status inflation: Wu/Du/Joseph/Li original figure/condition gates remain recorded.\n\nFormal local full build20pages, fatal/undefined/duplicate/missing-character/overfull-hbox0; existing underfull20/vbox2 unchanged. All20pages rendered; Fig1-9/Table1-5 locations unchanged. Source2 and Methods3.2-3.5 byte-identical; Section4/5 and734-file protection checks passed. No broad literature expansion or scientific pipeline rerun.\n\nAudit: `manuscript/workflow_audits/pr11_final_reference_revision_20261029/`. CI is static provenance/citation/syntax checking; local logs establish actual XeLaTeX compilation. Keep Draft and unmerged. Stop literature expansion after this bounded response.\n'
    h.gh('/pulls/11',method='PATCH',json={'body':body})
    result={'base':BASE,'commit':sha,'branch':BRANCH,'pr':pr['html_url'],'draft':True,'merged':False,'file_count':len(files),'pdf_sha256':digest(pdf),'pdf_download':'https://github.com/chenyifan030206-png/hea_v7/raw/'+sha+'/manuscript/latex/main_elsevier.pdf'}
    (A/'PUBLICATION_RESULT.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result),flush=True)
if __name__=='__main__':run()
