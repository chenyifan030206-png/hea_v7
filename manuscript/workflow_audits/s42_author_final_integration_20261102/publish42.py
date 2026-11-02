"""Publish explicit S4.2 files using independent bare Git index; never touch dirty checkout."""
from core42 import *
BRANCH='codex/s42-author-final-integration-20261102'

def run():
    assert h.gh('')['private'];pr=h.gh('/pulls/27');assert pr['head']['sha']==PIN and not pr['merged']
    assert not git('ls-remote','origin','refs/heads/'+BRANCH),'Branch already exists; do not overwrite'
    q=json.loads((OUT/'QA_RESULTS.json').read_text());baseline=json.loads((OUT/'BASELINE.json').read_text())
    assert sha(LATEX/'main_elsevier.pdf')==q['pdf_sha256']
    assert command(['git','rev-parse','HEAD']).strip()==baseline['local_head']
    assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==baseline['index_sha256']
    git('fetch','--depth=1','--filter=blob:none','origin','refs/heads/'+BASE+':refs/remotes/origin/'+BASE)
    tree=h.gh('/git/trees/'+PIN,params={'recursive':'1'});assert not tree.get('truncated');by={r['path']:r for r in tree['tree']}
    def remote(path):return base64.b64decode(h.gh('/git/blobs/'+by[path]['sha'])['content'])
    secpath='manuscript/latex/sections/04_results_discussion.tex';pdfpath='manuscript/latex/main_elsevier.pdf';logpath='manuscript/PROJECT_HANDOFF_LOG.md'
    local=(ROOT/secpath).read_bytes();remote_source=remote(secpath).decode('utf-8');a=remote_source.replace('\r\n','\n');b=local.decode('utf-8').replace('\r\n','\n')
    start='\\subsection{Feature-optimized surrogate performance and final out-of-fold diagnostics}';end='\\subsection{SHAP-based descriptor attribution'
    assert a.split(end,1)[1]==b.split(end,1)[1],'Protected remote Results suffix differs; stop'
    # Preserve BOTH local and remote protected S4.1: publish a subsection-only patch.
    ap=a.split(start,1)[0];bp=b.split(start,1)[0]
    assert ap.replace('不同颜色区分对应的预测任务','不同颜色代表不同的预测任务')==bp,'Unexpected protected S4.1 divergence; stop'
    target=b[b.index(start):b.index(end)];newline='\r\n' if '\r\n' in remote_source else '\n'
    published=(remote_source[:remote_source.index(start)]+target.replace('\n',newline)+remote_source[remote_source.index(end):]).encode('utf-8')
    out('PUBLICATION_SCOPE_NOTICE.md','# Scoped source publication\n\nLocal S4.1 already says `不同颜色代表不同的预测任务`, while PR25/27 says `不同颜色区分对应的预测任务`. This difference existed before this task. Both protected versions are preserved: local source unchanged outside4.2; remote Results file receives ONLY the author-approved4.2 replacement. The actual built PDF uses latest LOCAL source. Consequently the published Results file is target-subsection equivalent, not whole-file byte-equivalent to local Results; no remote checkout reproducibility claim. Parent/local protected dependency differences are separately listed. Local approved4.1 and Figure4 placement are not rolled back. Further cross-source S4.1 alignment needs separate authorization.\n')
    bibpath='manuscript/latex/bib/references.bib';assert remote(bibpath).decode('utf-8').replace('\r\n','\n')==(ROOT/bibpath).read_text(encoding='utf-8'),'Do not replace parent bibliography'
    alignment=[]
    for p in sorted(deps()[0]):
        path=p.relative_to(ROOT).as_posix()
        if path==secpath:continue
        data=p.read_bytes();oid=hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest();entry=by.get(path);kind='EXACT_MATCH' if entry and oid==entry['sha'] else 'SUBSTANTIVE_PROTECTED_DIFFERENCE'
        if kind!='EXACT_MATCH' and entry and p.suffix in ['.tex','.bib','.sty']:
            if remote(path).decode('utf-8').replace('\r\n','\n')==p.read_text(encoding='utf-8'):kind='LINE_ENDINGS_ONLY'
        alignment.append(dict(path=path,local_sha256=sha(p),parent_blob=entry['sha'] if entry else 'MISSING',difference_kind=kind,action='PROTECTED_NOT_UPLOADED'))
    table('LOCAL_REMOTE_DEPENDENCY_ALIGNMENT.csv',alignment)
    print('Protected substantive local/parent dependency differences:',[r['path'] for r in alignment if r['difference_kind']=='SUBSTANTIVE_PROTECTED_DIFFERENCE'],flush=True)
    proc=subprocess.run(['git','--git-dir='+str(G),'lfs','clean','--',pdfpath],input=(LATEX/'main_elsevier.pdf').read_bytes(),capture_output=True,cwd=ROOT)
    assert proc.returncode==0 and ('oid sha256:'+q['pdf_sha256']).encode() in proc.stdout
    (OUT/'PDF_LFS_POINTER.txt').write_bytes(proc.stdout)
    print('Uploading actual formal PDF via Git LFS',flush=True);print(git('lfs','push','--object-id','origin',q['pdf_sha256']),flush=True)
    oldlog=remote(logpath).decode('utf-8');bullet=next(x for x in (ROOT/logpath).read_text(encoding='utf-8').splitlines() if x.startswith('- 2026-11-02: PR27 author-locked Section4.2'))
    marker='## 14. Recent action log';assert marker in oldlog and bullet not in oldlog
    files={secpath:published,pdfpath:proc.stdout,logpath:oldlog.replace(marker,marker+'\n\n'+bullet,1).encode('utf-8')}
    for p in OUT.rglob('*'):
        if not p.is_file() or any(x.startswith('.local') or x=='__pycache__' for x in p.relative_to(OUT).parts):continue
        if p.name.startswith('PUBLICATION_') or p.name in ['REMOTE_DELIVERY_VERIFICATION.json']:continue
        files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    table('FILES_PUBLISHED.csv',[dict(path=k,sha256=hashlib.sha256(v).hexdigest(),bytes=len(v)) for k,v in sorted(files.items())]);p=OUT/'FILES_PUBLISHED.csv';files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'s42-author-final-controlled-index');git('read-tree',PIN,env=env)
    for path,data in sorted(files.items()):
        assert len(data)<50*1024*1024,path
        oid=git('hash-object','-w','--stdin',data=data);git('update-index','--add','--cacheinfo','100644,'+oid+','+path,env=env)
    treeid=git('write-tree','--missing-ok',env=env);commit=git('commit-tree',treeid,'-p',PIN,'-m','manuscript: integrate author-locked S4.2, audit OOF metric provenance and build formal PDF')
    changed=git('diff-tree','--no-commit-id','--name-only','-r',commit).splitlines();assert all(p.startswith('manuscript/workflow_audits/s42_author_final_integration_20261102/') or p in [secpath,pdfpath,logpath] for p in changed)
    git('branch',BRANCH,commit);print(git('push','origin','refs/heads/'+BRANCH+':refs/heads/'+BRANCH),flush=True);assert git('ls-remote','origin','refs/heads/'+BRANCH).split()[0]==commit
    body='''## Source-first integration
Author-approved PR27 seven-paragraph Section4.2 precisely integrated into latest formal local manuscript; no polishing or external references added. Before4.2 and from4.3 onward local raw bytes unchanged. Remote Results receives a subsection-only patch, preserving remote protected content too. One pre-existing S4.1 phrase differs between local and PR27; recorded explicitly, not silently uploaded outside scope. The actual PDF uses latest local source; full-file remote/local byte identity and remote reproducibility are NOT claimed. S4.1, Figure4 float correction, Figure5/6 images/captions/wrappers and105-entry references.bib protected. Independent index/object publication, not a commit of the dirty original checkout. Draft, no merge of any PR.

## Actual build and complete visual QA
Forced XeLaTeX/BibTeX/latexmk exit0; actual PDF20 physical pages,58 printed references (64 before). Figure4/5/6 remain physical11/12/13; Tables3/4 remain9. All20 physical pages rendered and visually reviewed; six key pages also160dpi. Zero fatal/undefined cite/ref/duplicate label/missing glyph/overfull hbox. Underfullhbox18 (20 before), inherited two5.6866pt overfullvbox and four float-only-page warning instances. Converter duplicate page-destination and xeCJK monofont warnings explicitly recorded. PDF uploaded through LFS with exact SHA in audit.105 source entries preserved; six formerly-exclusive4.2 works naturally leave printed bibliography. Crosswalk and full citation frequencies supplied.

## IMPORTANT: scientific decisions pending, not silently corrected
- Fig6(d) macro .752 omits unknown phase because table `unknown_phase_present` differs from predictions `unknown_phase`; all-nine-label score-averaged AP is .7134898194. Approved .752/.180 sentence and graph preserved pending author authorization.
- Eight label prevalences disagree with4957-record source/Fig4; denominator/version unresolved.
- Fig5 mixes benchmark baselines with score-averaged final OOF endpoints; phase same-protocol optimized is about .92482, distinct from .93160 final diagnostic. Feature-count and rounded-baseline UTS gain distinctions documented.
- Eleven inherited descending citation groups in protected4.3/4.4 recorded, not edited. First-use numbering1–58 itself is valid; no cited DOI aliases.

No model loaded/trained, SHAP recalculated, candidates rescored or figures regenerated. Existing OOF CSV metrics checked read-only in audit only; frozen artifacts unchanged.1491 paths checked,1489 protected paths unchanged. Local/remote protected dependency differences recorded; do not infer remote rebuild reproducibility. Scientific clearance is NOT claimed. Audit: manuscript/workflow_audits/s42_author_final_integration_20261102/.
'''
    pr=h.gh('/pulls',method='POST',json={'title':'S4.2 author-locked integration, metric-provenance audit and actual formal PDF','head':BRANCH,'base':BASE,'body':body,'draft':True})
    result=dict(commit=commit,parent=PIN,branch=BRANCH,base=BASE,pr=pr['html_url'],number=pr['number'],draft=pr['draft'],merged=pr['merged'],files=len(changed),pdf_sha256=q['pdf_sha256'],pdf_bytes=q['pdf_bytes'],pdf_pages=q['pages'],pdf_download='https://github.com/chenyifan030206-png/hea_v7/raw/'+commit+'/'+pdfpath)
    out('PUBLICATION_RESULT.json',json.dumps(result,indent=2));print(json.dumps(result),flush=True)
if __name__=='__main__':run()
