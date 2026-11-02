"""Update existing unmerged PR25 with authorized Fig4 layout/image and formal PDF."""
from layout_fix import *
import os,base64
BRANCH='codex/s41-author-final-integration-20261102'
def run():
    baseline=json.loads((OUT/'BASELINE.json').read_text());q=json.loads((OUT/'QA_RESULTS.json').read_text());parent=baseline['parent_commit']
    assert h.gh('')['private'];pr=h.gh('/pulls/25');assert pr['head']['sha']==parent and pr['draft'] and not pr['merged']
    assert sha(LATEX/'main_elsevier.pdf')==q['pdf_sha256'] and sha(LATEX/'figures/fig4/fig4.png')==baseline['image_sha256']
    assert command(['git','rev-parse','HEAD']).strip()==baseline['head']
    assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==baseline['index_sha256']
    git('fetch','--depth=1','--filter=blob:none','origin','refs/heads/'+BRANCH+':refs/remotes/origin/'+BRANCH)
    pdfpath='manuscript/latex/main_elsevier.pdf'
    p=subprocess.run(['git','--git-dir='+str(G),'lfs','clean','--',pdfpath],input=(ROOT/pdfpath).read_bytes(),capture_output=True,cwd=ROOT)
    assert p.returncode==0 and ('oid sha256:'+q['pdf_sha256']).encode() in p.stdout
    (OUT/'PDF_LFS_POINTER.txt').write_bytes(p.stdout);print(git('lfs','push','--object-id','origin',q['pdf_sha256']),flush=True)
    imagepath='manuscript/latex/figures/fig4/fig4.png';wrapper='manuscript/latex/figures/fig4/fig4_data_task_role.tex'
    logpath='manuscript/PROJECT_HANDOFF_LOG.md';remote=base64.b64decode(h.gh('/contents/'+logpath,params={'ref':parent})['content']).decode('utf-8')
    line=next(x for x in (ROOT/logpath).read_text(encoding='utf-8').splitlines() if x.startswith('- 2026-11-02: Author-supplied Fig4 placement repaired'))
    marker='## 14. Recent action log';assert marker in remote and line not in remote
    files={pdfpath:p.stdout,imagepath:(ROOT/imagepath).read_bytes(),wrapper:(ROOT/wrapper).read_bytes(),logpath:remote.replace(marker,marker+'\n\n'+line,1).encode('utf-8')}
    for f in OUT.rglob('*'):
        if not f.is_file() or any(s.startswith('.local') or s=='__pycache__' for s in f.relative_to(OUT).parts):continue
        if f.name.startswith(('PUBLICATION_','preview-')):continue
        files[f.relative_to(ROOT).as_posix()]=f.read_bytes()
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'fig4-layout-only-index');git('read-tree',parent,env=env)
    for path,data in files.items():
        blob=git('hash-object','-w','--stdin',data=data);git('update-index','--add','--cacheinfo','100644,'+blob+','+path,env=env)
    tid=git('write-tree','--missing-ok',env=env);commit=git('commit-tree',tid,'-p',parent,'-m','latex: keep supplied Figure4 near S4.1 with bounded float height')
    changed=git('diff-tree','--no-commit-id','--name-only','-r',commit).splitlines()
    assert all(x in [pdfpath,imagepath,wrapper,logpath] or x.startswith('manuscript/workflow_audits/fig4_float_placement_fix_20261102/') for x in changed)
    git('update-ref','refs/heads/'+BRANCH,commit,parent);print(git('push','origin','refs/heads/'+BRANCH+':refs/heads/'+BRANCH),flush=True)
    body=f'''Integrates the author-approved five-paragraph Section4.1 with eight verified references and restores the supplied Figure4 immediately after the section's first-reference page. Adds only Rickman2018/2019; the six existing citation keys are reused. Keep Draft/unmerged, based on PR24.

Figure4 now appears on physical page11 (printed9), following S4.1 on physical10. Figure5/6 return to12/13; Table3/4 remain9. The existing Figure4 wrapper gains only a maximum image height0.85\\textheight with keepaspectratio; caption/label/input and scientific image pixels are unchanged. The author-supplied local Fig4 PNG is synchronized to the formal remote figure path with identical SHA256{q['image_sha256']}.

Fresh actual formal XeLaTeX/BibTeX PDF: {q['pages']} pages,64 references; S4.1 numbers35–42 unchanged. Fatal/undefined/duplicate-label/missing-character/overfull-hbox/oversized-Figure4 warnings0. Remaining inherited diagnostics are recorded in the exact log, not suppressed. Figure4 full page and surrounding pages were rendered and visually checked. The reader lock was released before the successful formal build.

Author-approved prose, all other sections, raw/frozen data, models, SHAP and rankings remain unchanged by the layout follow-up.1491 hashes checked,1489 unchanged; only wrapper/PDF changed locally. Original working HEAD/index preserved; no PR merged. Source/image and actual PDF are uploaded, with remote SHA verification recorded.

Scientific author decisions remain: original closing interpretability-gain claim retained pending evidence, phase precedent scope, exact-vector composition count definition, Figure4a generator provenance and two full-text/JAC metric access gaps. Earlier audits are historical; latest placement/build evidence is in manuscript/workflow_audits/fig4_float_placement_fix_20261102/.

CI: inherited Literature integration checks uses an outdated whole-Results-file hash and has failed independently of successful local compilation. No historical workflow/hash was changed to mask it. Other pre-existing remote/local figure dependencies remain registered in the prior audit; no remote reproduction claim is made for them.
'''
    h.gh('/pulls/25',method='PATCH',json={'title':'S4.1 final integration and Figure4 placement with actual formal PDF','body':body})
    v=dict(commit=commit,parent=parent,branch=BRANCH,pr=pr['html_url'],number=25,pdf_sha256=q['pdf_sha256'],pdf_bytes=q['pdf_bytes'],pdf_pages=q['pages'],image_sha256=q['image_sha256'],pdf_download='https://github.com/chenyifan030206-png/hea_v7/raw/'+commit+'/'+pdfpath)
    (OUT/'PUBLICATION_RESULT.json').write_text(json.dumps(v,indent=2),encoding='utf-8');print(json.dumps(v),flush=True)
if __name__=='__main__':run()
