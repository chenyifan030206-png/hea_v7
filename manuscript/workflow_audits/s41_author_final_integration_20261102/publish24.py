"""Publish only authorized author S4.1/BibTeX/PDF/audit via isolated Git index."""
from core24 import *
BRANCH='codex/s41-author-final-integration-20261102'
def run():
    assert h.gh('')['private']
    pr24=h.gh('/pulls/24');assert not pr24['merged'] and pr24['head']['sha']==PIN
    assert not git('ls-remote','origin','refs/heads/'+BRANCH),'Do not overwrite an existing branch'
    q=json.loads((OUT/'QA_RESULTS.json').read_text());baseline=json.loads((OUT/'BASELINE.json').read_text())
    assert sha(LATEX/'main_elsevier.pdf')==q['pdf_sha256']
    assert command(['git','rev-parse','HEAD']).strip()==baseline['local_head']
    assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==baseline['index_sha256']
    git('fetch','--depth=1','--filter=blob:none','origin','refs/heads/'+BASE+':refs/remotes/origin/'+BASE)
    tree=h.gh('/git/trees/'+PIN,params={'recursive':'1'});assert not tree.get('truncated');by={r['path']:r for r in tree['tree']}
    def remote(path):return base64.b64decode(h.gh('/git/blobs/'+by[path]['sha'])['content'])
    secpath='manuscript/latex/sections/04_results_discussion.tex';bibpath='manuscript/latex/bib/references.bib';pdfpath='manuscript/latex/main_elsevier.pdf';logpath='manuscript/PROJECT_HANDOFF_LOG.md'
    remote_sec=remote(secpath);local_sec=(ROOT/secpath).read_bytes()
    a=remote_sec.decode('utf-8').replace('\r\n','\n');b=local_sec.decode('utf-8').replace('\r\n','\n');mark='\\subsection{Feature-optimized'
    assert a.split(mark,1)[1]==b.split(mark,1)[1],'Do not overwrite protected remote Results suffix'
    assert a.split('\\subsection{Data adequacy',1)[0]==b.split('\\subsection{Data adequacy',1)[0]
    oldbib=remote(bibpath);backup=(OUT/'.local_backup'/bibpath).read_bytes()
    assert oldbib.decode('utf-8').replace('\r\n','\n')==backup.decode('utf-8').replace('\r\n','\n'),'Parent references diverged; stop rather than roll back corrections'
    alignment=[]
    active,_=deps()
    for p in sorted(active):
        path=p.relative_to(ROOT).as_posix()
        if path in [secpath,bibpath]:continue
        data=p.read_bytes();oid=hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest();entry=by.get(path)
        alignment.append(dict(path=path,local_sha256=sha(p),parent_git_blob=entry['sha'] if entry else 'MISSING',exact_bytes_match=bool(entry and oid==entry['sha']),action='PROTECTED; not synchronized in this scoped task'))
    table('LOCAL_REMOTE_DEPENDENCY_ALIGNMENT.csv',alignment)
    print('Protected local-vs-parent dependency byte differences:',sum(not r['exact_bytes_match'] for r in alignment),flush=True)
    pdf=LATEX/'main_elsevier.pdf'
    proc=subprocess.run(['git','--git-dir='+str(G),'lfs','clean','--',pdfpath],input=pdf.read_bytes(),capture_output=True,cwd=ROOT)
    assert proc.returncode==0 and ('oid sha256:'+q['pdf_sha256']).encode() in proc.stdout
    (OUT/'PDF_LFS_POINTER.txt').write_bytes(proc.stdout)
    print('Uploading actual57MB PDF through Git LFS',flush=True);print(git('lfs','push','--object-id','origin',q['pdf_sha256']),flush=True)
    oldlog=remote(logpath).decode('utf-8');bullet=next(x for x in (ROOT/logpath).read_text(encoding='utf-8').splitlines() if x.startswith('- 2026-11-02: PR24 author-locked Section4.1 integrated'))
    marker='## 14. Recent action log';assert marker in oldlog and bullet not in oldlog
    # Local source is authoritative. Parent and local protected text matched above.
    files={secpath:local_sec,bibpath:(ROOT/bibpath).read_bytes(),pdfpath:proc.stdout,logpath:oldlog.replace(marker,marker+'\n\n'+bullet,1).encode('utf-8')}
    for p in OUT.rglob('*'):
        if not p.is_file() or any(x.startswith('.local') or x=='__pycache__' for x in p.relative_to(OUT).parts):continue
        if p.name.startswith('PUBLICATION_'):continue
        files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    table('FILES_PUBLISHED.csv',[dict(path=k,sha256=hashlib.sha256(v).hexdigest(),bytes=len(v)) for k,v in files.items()])
    p=OUT/'FILES_PUBLISHED.csv';files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'s41-author-final-controlled-index');git('read-tree',PIN,env=env)
    for path,data in sorted(files.items()):
        assert len(data)<50*1024*1024,path
        oid=git('hash-object','-w','--stdin',data=data);git('update-index','--add','--cacheinfo','100644,'+oid+','+path,env=env)
    treeid=git('write-tree','--missing-ok',env=env);commit=git('commit-tree',treeid,'-p',PIN,'-m','manuscript: integrate author-locked S4.1 and verify eight references with formal PDF')
    changed=git('diff-tree','--no-commit-id','--name-only','-r',commit).splitlines()
    assert all(p.startswith('manuscript/workflow_audits/s41_author_final_integration_20261102/') or p in [secpath,bibpath,pdfpath,logpath] for p in changed)
    git('branch',BRANCH,commit);print(git('push','origin','refs/heads/'+BRANCH+':refs/heads/'+BRANCH),flush=True)
    assert git('ls-remote','origin','refs/heads/'+BRANCH).split()[0]==commit
    body='''Integrates the author-approved five-paragraph Section4.1 from PR24 into the latest formal local manuscript and publishes the PDF actually built with XeLaTeX/BibTeX. Adds only the two missing Rickman references; all eight DOI identities verified, six papers checked in full text and two at publisher-abstract level. Draft/unmerged, based on PR24.

Actual PDF:23 physical pages,64 printed references; S4.1 citations35–42. Zero fatal/undefined-citation/undefined-reference/duplicate-label/missing-character/overfull-hbox/BibTeX errors. All23 pages rendered and inspected.1491 hashes checked,1488 unchanged and3 authorized files changed. Other Results subsections and Sections1–3/5 remain byte-identical. Models/data/ranks/images/wrappers were not modified. PDF uploaded with LFS; pointer/hash verification accompanies delivery.

Open decisions are explicit: author’s original closing interpretability-improvement claim retained pending evidence/author decision; phase precedents are indirect for the exact Al/Ti system; composition count2563 uses exact unrounded full atomic vectors; newer pre-existing Figure4a lacks a reviewed generation manifest. No silent scientific rewrite.

Layout is NOT cleared: Figure4 drifts from physicalp11 to18 (first referencep10), Figure5/6 to19/20; one float-too-large warning3.68805pt,20 underfullhbox and2 overfullvbox warnings. All figure/caption content remains visible. Proposed wrapper-only height correction is documented but not applied because the task reserves float changes for separate approval. Sparse float pages and inherited placeholders remain visible in screenshots.

Six protected local image/caption dependencies may differ from this older remote parent; exact dependency alignment CSV records actual count/paths. They were used by the real local build and not overwritten remotely. Do not claim remote checkout reproduction or green CI without actual results. Li2023/Zhao2024 full text and official JAC2025 JIF remain pending.

Audit: manuscript/workflow_audits/s41_author_final_integration_20261102/. Keep all prior PRs and this PR unmerged.
'''
    pr=h.gh('/pulls',method='POST',json={'title':'S4.1 author-approved final backfill, eight-reference audit and actual PDF','head':BRANCH,'base':BASE,'body':body,'draft':True})
    result=dict(commit=commit,parent=PIN,branch=BRANCH,base=BASE,pr=pr['html_url'],number=pr['number'],draft=pr['draft'],merged=pr['merged'],files=len(changed),pdf_sha256=q['pdf_sha256'],pdf_bytes=q['pdf_bytes'],pdf_pages=q['pages'],pdf_download='https://github.com/chenyifan030206-png/hea_v7/raw/'+commit+'/'+pdfpath)
    out('PUBLICATION_RESULT.json',json.dumps(result,indent=2));print(json.dumps(result),flush=True)
if __name__=='__main__':run()
