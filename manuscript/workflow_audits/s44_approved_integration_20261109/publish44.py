"""Publish source-preservation baseline and narrow S4.4 Draft PR. No original index use."""
from integrate44 import *
def put_files(parent,files,indexname,message):
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/indexname);git('read-tree',parent,env=env)
    for path,data in files.items():
        assert len(data)<100*1024*1024,path
        oid=git('hash-object','-w','--stdin',data=data).strip();assert oid==blobid(data)
        git('update-index','--add','--cacheinfo','100644,'+oid+','+path,env=env)
    tr=git('write-tree','--missing-ok',env=env).strip()
    return git('commit-tree',tr,'-p',parent,'-m',message).strip()
def active_graphics():
    images={}
    for line in (LATEX/'main_elsevier.fls').read_text(encoding='utf-8',errors='replace').splitlines():
        if not line.startswith('INPUT '):continue
        name=line[6:];p=Path(name);p=p if p.is_absolute() else LATEX/p
        try:p=p.resolve();rel=p.relative_to(ROOT).as_posix()
        except ValueError:continue
        if '/figures/' in rel and p.is_file() and p.suffix.lower() in ['.png','.jpg','.jpeg','.pdf','.eps']:
            images[rel]=p.read_bytes()
    assert len(images)>=9 and 'manuscript/latex/figures/fig8/fig8.png' in images and 'manuscript/latex/figures/fig9/fig9.png' in images
    return images
def prepare():
    assert h.gh('/pulls/40')['head']['sha']==BASE
    assert h.gh('/pulls/42')['state']=='open' and not h.gh('/pulls/42')['merged']
    git('fetch','--depth=1','--filter=blob:none','origin','refs/heads/codex/s43-final-integration-20261104:refs/remotes/origin/codex/s43-final-integration-20261104')
    basefiles={r['path']:(OUT/r['backup']).read_bytes() for r in csv.DictReader((OUT/'LOCAL_SOURCE_BASELINE_FILES.csv').open(encoding='utf-8-sig'))}
    basefiles[HAND]=(OUT/'backups'/HAND).read_bytes()
    images=active_graphics();basefiles.update(images)
    baseline=put_files(BASE,basefiles,'s44-author-baseline.index','chore: preserve latest author source baseline before S4.4 integration')
    git('update-ref','refs/heads/'+BASEBRANCH,baseline,'0'*40)
    # Save exact scope delta before publication; source snapshots are not authored edits.
    baseline_diff=git('-c','core.quotepath=false','diff','--name-only',BASE,baseline).splitlines()
    table('BASELINE_SYNC_MANIFEST.csv',[dict(path=p,sha256=hashlib.sha256(basefiles[p]).hexdigest(),reason='pre-existing formal author bytes synchronized, no local edits') for p in baseline_diff])
    taskfiles={p:(ROOT/p).read_bytes() for p in [S4,BIB,F8,F9,PDF,HAND]}
    # Every graphically referenced image must retain its baseline/source bytes.
    assert all((ROOT/p).read_bytes()==data for p,data in images.items())
    for p in OUT.rglob('*'):
        if not p.is_file() or any(x in p.parts for x in ['backups','__pycache__']):continue
        if p.suffix=='.pyc' or p.name in ['PUBLICATION.json','REMOTE_VERIFY.json']:continue
        taskfiles[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    commit=put_files(baseline,taskfiles,'s44-approved-integration.index','manuscript: integrate author-approved S4.4 and A-D figure captions')
    git('update-ref','refs/heads/'+BRANCH,commit,'0'*40)
    diff=git('-c','core.quotepath=false','diff','--name-only',baseline,commit).splitlines()
    forbidden=[p for p in diff if p.startswith('manuscript/latex/') and p not in [S4,BIB,F8,F9,PDF]]
    assert not forbidden,forbidden
    original_source=(OUT/'backups'/S4).read_bytes();updated=(ROOT/S4).read_bytes();pre,old,post=split_s44(original_source)
    a=updated.index('\\subsection{适用域约束下'.encode());b=updated.index(b'\\subsection{',a+12);assert updated[:a]==pre and updated[b:]==post
    result=dict(base_parent=BASE,preservation_baseline=baseline,base_branch=BASEBRANCH,commit=commit,branch=BRANCH,changed_files=diff,baseline_sync_files=baseline_diff,pdf_sha256=sha(ROOT/PDF),expected_task_blobs={k:blobid(v) for k,v in taskfiles.items()},image_blobs={k:blobid(v) for k,v in images.items()})
    write('PUBLICATION.json',json.dumps(result,ensure_ascii=False,indent=2))
    print('BASELINE',baseline,'COMMIT',commit,'PR_CHANGED',len(diff),'BASELINE_SYNC',len(baseline_diff),flush=True)
    git('push','origin','refs/heads/'+BASEBRANCH+':refs/heads/'+BASEBRANCH)
    git('push','origin','refs/heads/'+BRANCH+':refs/heads/'+BRANCH)
    print('PUSHED both branches; no default update or merge',flush=True)
def pr():
    d=json.loads((OUT/'PUBLICATION.json').read_text())
    body='''## Scope
Author-approved S4.4 integration from attached locked text; no prose polishing. Existing PR42 research and all other PRs remain unmerged.

This PR compares against an explicit local-author-source preservation baseline branch, because the current formal Introduction and4.1 contain pre-existing author edits absent from PR40. They were preserved byte-for-byte before this controlled change, not authored or reverted by this task. See BASELINE_SYNC_MANIFEST.csv. Original dirty master checkout/index unchanged.

## Changes and checks
- Only4.4 inside Results changed;4.1–4.3 prefix and4.5–4.7 suffix byte-identical. Entire Methods3.4/3.5 unchanged.
- Supplied A–D4-row table and approved Fig8/Fig9 captions; Fig9 references existing author PNG. No image redrawn, edited or rescaled at source. Fig8/9 labels preserved.
- Existing118Bib entries retained;4 missing verified references appended. Six approved keys render60–65;65 printed references total.
- Actual new formal20-pagePDF compiled with latexmk/XeLaTeX/BibTeX and visually reviewed.0fatal/undefined cite/undefined ref/duplicate label/overfullhbox/missingchar.17underfullhbox (prior20);2existingFig7vbox warnings (unchanged). CJKfont/mono fallback and converter destination warnings recorded honestly.
-4.4 startsphysical15, Fig8/Table/Fig9physical16, ends17. Table label automatically rendersTable5, NOT forcedTable3, because Methods already hasTables1–4. No counter hacks.
- B/C15.6% retained; complete-precision15.7085% versus rounded-score15.6398% recorded. Role extraction agrees with frozen shortlist.3.4minimalpatch is a proposal only; current counts already corrected.
-916 non-authorized existing files pass SHA256 protection; frozen models, scores/ranks/profiles/SHAP, experimental raw files and source image bytes unchanged. No retraining/scoring/reranking.

## Deliverables
Audit: manuscript/workflow_audits/s44_approved_integration_20261109/. Includes author-prose comparison, exactdiff, source trace,6-reference check, actualcitationnumbers, complete compiler/BibTeXlogs,20-page render/contactsheet and protected hashes. Backups retained locally, not uploaded. Full final PDF under manuscript/latex/main_elsevier.pdf.

Remain Draft/unmerged; stop for independent scientific and layout review. No new large literature search.
'''
    p=h.gh('/pulls',method='POST',json=dict(title='S4.4 author-approved integration, A–D captions and formal PDF',head=BRANCH,base=BASEBRANCH,draft=True,body=body))
    d['pr_url']=p['html_url'];d['pr_number']=p['number'];write('PUBLICATION.json',json.dumps(d,ensure_ascii=False,indent=2));print(p['html_url'])
def retry():
    d=json.loads((OUT/'PUBLICATION.json').read_text())
    # Previous tips were local only; source stays fixed, add the final precision note.
    files={p:(ROOT/p).read_bytes() for p in [S4,BIB,F8,F9,PDF,HAND]}
    for p in OUT.rglob('*'):
        if p.is_file() and not any(x in p.parts for x in ['backups','__pycache__']) and p.suffix!='.pyc' and p.name not in ['PUBLICATION.json','REMOTE_VERIFY.json']:
            files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    new=put_files(d['preservation_baseline'],files,'s44-approved-integration.index','manuscript: integrate approved S4.4 with source precision audit')
    git('update-ref','refs/heads/'+BRANCH,new,d['commit'])
    d['commit']=new;d['expected_task_blobs']={k:blobid(v) for k,v in files.items()}
    d['changed_files']=git('-c','core.quotepath=false','diff','--name-only',d['preservation_baseline'],new).splitlines()
    write('PUBLICATION.json',json.dumps(d,ensure_ascii=False,indent=2));print('FINAL LOCAL COMMIT',new,flush=True)
    for branch in [BASEBRANCH,BRANCH]:
        git('-c','http.version=HTTP/1.1','-c','pack.window=0','push','--no-thin','origin','refs/heads/'+branch+':refs/heads/'+branch)
        print('PUSHED',branch,flush=True)
def verify():
    d=json.loads((OUT/'PUBLICATION.json').read_text());head=d['commit']
    assert h.gh('/git/ref/heads/'+BRANCH)['object']['sha']==head
    assert h.gh('/git/ref/heads/'+BASEBRANCH)['object']['sha']==d['preservation_baseline']
    tree=h.gh('/git/trees/'+head,params={'recursive':'1'});assert not tree.get('truncated')
    bs=h.gh('/git/trees/'+d['preservation_baseline'],params={'recursive':'1'});assert not bs.get('truncated')
    new={x['path']:x['sha'] for x in tree['tree'] if x['type']=='blob'};old={x['path']:x['sha'] for x in bs['tree'] if x['type']=='blob'}
    assert all(new[k]==v for k,v in d['expected_task_blobs'].items())
    bad=[k for k,v in old.items() if k not in d['expected_task_blobs'] and new.get(k)!=v];assert not bad,bad
    assert all(new[k]==v for k,v in d['image_blobs'].items())
    p=h.gh('/pulls/'+str(d['pr_number']));assert p['draft'] and not p['merged'] and p['state']=='open'
    assert not h.gh('/pulls/42')['merged']
    runs=h.gh('/commits/'+head+'/check-runs').get('check_runs',[])
    result=dict(commit=head,pr=p['html_url'],draft=True,unmerged=True,source_images_match=True,preserved_baseline_blobs=len(old)-len([k for k in old if k in d['expected_task_blobs']]),all_expected_blobs_match=True,pdf_bytes=(ROOT/PDF).stat().st_size,pdf_sha256=sha(ROOT/PDF),checks=[dict(name=x['name'],status=x['status'],conclusion=x['conclusion'],url=x['html_url']) for x in runs],pdf_download='https://github.com/chenyifan030206-png/hea_v7/raw/'+head+'/'+PDF)
    write('REMOTE_VERIFY.json',json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':{'prepare':prepare,'pr':pr,'verify':verify,'retry':retry}[sys.argv[1]]()
