"""Publish real local PDF and scoped audit against PR18 using an isolated Git index."""
from task41 import *
BRANCH='codex/s41-local-final-build-20261102'

def run():
    assert h.gh('')['private']
    pr18=h.gh('/pulls/18');assert pr18['head']['sha']==PIN and not pr18['merged']
    assert not git('ls-remote','origin','refs/heads/'+BRANCH),'Never overwrite existing implementation branch'
    baseline=json.loads((OUT/'BASELINE.json').read_text());q=json.loads((OUT/'QA_RESULTS.json').read_text());pdf=LATEX/'main_elsevier.pdf'
    assert sha(pdf)==q['pdf_sha256']
    assert command(['git','rev-parse','HEAD']).strip()==baseline['local_head']
    assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==baseline['index_sha256']
    # Parent already has the approved normalized source. Do not create unrelated
    # line-ending changes or synchronize old figure differences without permission.
    for path,n in [('manuscript/latex/sections/04_results_discussion.tex','PR18_04_results_discussion.tex'),('manuscript/latex/bib/references.bib','PR18_references.bib')]:
        assert (ROOT/path).read_text(encoding='utf-8')==(CACHE/n).read_text(encoding='utf-8')
    p=subprocess.run(['git','--git-dir='+str(G),'lfs','clean','--','manuscript/latex/main_elsevier.pdf'],input=pdf.read_bytes(),capture_output=True,cwd=ROOT)
    assert p.returncode==0 and ('oid sha256:'+sha(pdf)).encode() in p.stdout
    pointer=p.stdout;(OUT/'PDF_LFS_POINTER.txt').write_bytes(pointer)
    print('Uploading real PDF via LFS',sha(pdf),pdf.stat().st_size,flush=True)
    print(git('lfs','push','--object-id','origin',sha(pdf)),flush=True)
    logpath='manuscript/PROJECT_HANDOFF_LOG.md';original=base64.b64decode(h.gh('/contents/'+logpath,params={'ref':PIN})['content']).decode('utf-8')
    bullet=next(x for x in (ROOT/logpath).read_text(encoding='utf-8').splitlines() if x.startswith('- 2026-11-02: Section4.1 reviewed minimal citation correction applied'))
    marker='## 14. Recent action log';assert marker in original and bullet not in original
    wf='.github/workflows/s41-local-final-build-qa.yml'
    files={logpath:original.replace(marker,marker+'\n\n'+bullet,1).encode('utf-8'),'manuscript/latex/main_elsevier.pdf':pointer,wf:(ROOT/wf).read_bytes()}
    for p in OUT.rglob('*'):
        if not p.is_file() or any(x.startswith('.local') or x=='__pycache__' for x in p.relative_to(OUT).parts):continue
        if p.name.startswith('PUBLICATION_'):continue
        files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    table('FILES_PUBLISHED.csv',[dict(path=p,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),role='LFS pointer / local build audit / administrative log / scoped static CI') for p,b in files.items()])
    p=OUT/'FILES_PUBLISHED.csv';files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'s41-final-controlled-index');git('read-tree',PIN,env=env)
    for path,data in sorted(files.items()):
        assert len(data)<50*1024*1024,path
        oid=git('hash-object','-w','--stdin',data=data);git('update-index','--add','--cacheinfo','100644,'+oid+','+path,env=env)
    tree=git('write-tree','--missing-ok',env=env);commit=git('commit-tree',tree,'-p',PIN,'-m','manuscript: verify local S4.1 citations and publish freshly compiled formal PDF')
    paths=git('diff-tree','--no-commit-id','--name-only','-r',commit).splitlines()
    assert all(p.startswith('manuscript/workflow_audits/s41_local_final_build_20261102/') or p in [logpath,wf,'manuscript/latex/main_elsevier.pdf'] for p in paths)
    git('branch',BRANCH,commit);print('Implementation commit',commit,flush=True)
    print(git('push','origin','refs/heads/'+BRANCH+':refs/heads/'+BRANCH),flush=True)
    assert git('ls-remote','origin','refs/heads/'+BRANCH).split()[0]==commit
    body='''## Actual formal local Section4.1 integration and PDF build

Stacked on PR18 / fix/s41-minimal-citations-20261102 at ab061e31e47816c5bbf992d04e02a557b05ebea3. Keep Draft and unmerged.

- Backed up latest dirty local formal source/PDF and active dependencies before editing; did not copy old GitHub sections over local manuscript.
- Applied exactly3 reviewed citation swaps and2 short phrases within4.1; appended only Borg2020 and Zhang2025. He2025/Zhao2024 reused canonical keys.103 pool entries,0 duplicate keys/DOIs,0 overlap with current34 Ch1-3 works.
- Parent already contains the same normalized4.1/BibTeX; child therefore publishes actual new PDF/audits/log rather than adding newline-only source changes.
- Actual independent forced serial latexmk/XeLaTeX/BibTeX build exit0 after reader lock released/editor build ended.20pages,62 printed references. Six actual numbers: Xu35, Borg36, Li37, Zhang38, He39, Zhao40; groups ascending and AUX/BBL first-use order verified, actual PDF p10/p19 inspected.
- Fatal/undefined citations/references/duplicate labels/missing glyphs/overfullhbox/BibTeX warnings0. Underfullhbox20->18; inherited overfullvbox2 unchanged. Full console/log/aux/bbl/blg and all20-page renders included.
-1485 hashes checked:1482 unchanged,3 authorized targets differ.4.2-4.7 suffix,3.4/3.5,figures,models,scores/ranks and A-D/raw experiments unchanged. No retraining,recalculation,figure edit or other PR merge.

## Explicit unresolved limits

-Figure4a task-membership/dedup plotting bug remains unresolved; clean compilation is not scientific sign-off.
-Li2023 JAC publisher/Clarivate-direct2025 JIF remains pending. University-library JCR certificate corroborates6.7 separately. Other5 official metric checks clear; no fabricated metric or unrelated substitute.
-Local Fig1 caption and Fig1/2/7 PNGs already differed from older parent before task. They remain protected unchanged and were used in actual formal PDF; protected remote figure paths are NOT overwritten. Thus this is the real local build but not a claim that the older parent checkout reproduces its four differing dependencies. Exact manifests and unapplied caption diff included. Separate authorization needed for broader figure sync.
-Protected historical seven-VC prose and experimental/conclusion placeholders are not silently rewritten.

Fresh PDF is uploaded through Git LFS. Pointer and a new isolated remote download are verified against SHA2568f42b92e345c3dd04d1c01b2432b574c943b68fb1e3fe865db7b5a33df24aeef. Local source-only backup/full-text caches are excluded. Static CI verifies audit integrity, not a remote typesetting build or unresolved scientific truth.

Audit: manuscript/workflow_audits/s41_local_final_build_20261102/.
'''
    pr=h.gh('/pulls',method='POST',json={'title':'S4.1 final local citation integration, actual formal PDF and evidence/build QA','head':BRANCH,'base':BASE,'body':body,'draft':True})
    result=dict(commit=commit,parent=PIN,branch=BRANCH,base_branch=BASE,pr=pr['html_url'],number=pr['number'],draft=pr['draft'],merged=pr['merged'],files_changed=len(paths),pdf_sha256=sha(pdf),pdf_bytes=pdf.stat().st_size,pdf_download='https://github.com/chenyifan030206-png/hea_v7/raw/'+commit+'/manuscript/latex/main_elsevier.pdf',original_head_unchanged=command(['git','rev-parse','HEAD']).strip()==baseline['local_head'],original_index_unchanged=hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==baseline['index_sha256'])
    assert result['original_head_unchanged'] and result['original_index_unchanged']
    out('PUBLICATION_RESULT.json',json.dumps(result,indent=2));print(json.dumps(result),flush=True)
if __name__=='__main__':run()
