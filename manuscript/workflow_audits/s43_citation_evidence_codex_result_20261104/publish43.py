"""Publish additive audit only via an isolated index; never commit the author's checkout."""
from qa43 import *

def publish():
    verify();assert h.gh('')['private'];pr=h.gh('/pulls/37')
    assert pr['head']['sha']==PIN and pr['state']=='open' and pr['draft'] and not pr['merged']
    assert not (OUT/'PUBLICATION_RESULT.json').exists(),'Publication already recorded; do not duplicate PR'
    originaltree=json.loads((OUT/'PINNED_TREE.json').read_text(encoding='utf-8'))['tree'];prefix=OUT.relative_to(ROOT).as_posix()+'/'
    assert not any(r['path'].startswith(prefix) for r in originaltree)
    files=[p for p in sorted(OUT.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and not p.name.startswith('PUBLICATION_') and p.name!='DELIVERY_MANIFEST.csv']
    assert not any(p.suffix.lower() in ['.pdf','.html','.bin'] for p in files)
    for p in files:
        assert p.stat().st_size<4*1024*1024,str(p)
        s=p.read_text(encoding='utf-8-sig')
        assert not re.search(r'\b(?:ghp_|gho_|github_pat_)[A-Za-z0-9_]{20,}',s),'Credential-like string detected'
    table('DELIVERY_MANIFEST.csv',[dict(path=p.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=sha(p)) for p in files]);files.append(OUT/'DELIVERY_MANIFEST.csv')
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'s43-citation-review-controlled-index')
    git('fetch','--depth=1','--filter=blob:none','origin','refs/heads/'+BASE+':refs/remotes/origin/'+BASE)
    assert git('rev-parse','refs/remotes/origin/'+BASE).strip()==PIN
    git('read-tree',PIN,env=env)
    for p in files:
        data=p.read_bytes();oid=git('hash-object','-w','--stdin',data=data).strip();assert oid==blobid(data)
        git('update-index','--add','--cacheinfo','100644,'+oid+','+p.relative_to(ROOT).as_posix(),env=env)
    tree=git('write-tree','--missing-ok',env=env).strip()
    changed=git('-c','core.quotepath=false','diff','--name-only',PIN,tree).splitlines()
    assert len(changed)==len(files) and all(s.startswith(prefix) for s in changed)
    # A prior audit-only upload stopped during directory-tree validation, before PR creation.
    # Advance that known commit normally; never force or rewrite it.
    prior='04c2aa4c18e9ba97a7b701b01f3f945ef046bb4c'
    assert git('rev-parse',BRANCH).strip()==prior
    assert h.gh('/git/ref/heads/'+BRANCH)['object']['sha']==prior
    commit=git('commit-tree',tree,'-p',prior,'-m','review: validate additive evidence delivery and preserve original source blobs',env=env).strip()
    git('update-ref','refs/heads/'+BRANCH,commit,prior)
    git('-c','http.postBuffer=268435456','-c','http.version=HTTP/1.1','push','origin','refs/heads/'+BRANCH+':refs/heads/'+BRANCH)
    remote=h.gh('/git/trees/'+commit,params={'recursive':'1'});assert not remote.get('truncated');by={r['path']:r for r in remote['tree']}
    for r in originaltree:
        if r['type']=='blob':assert by[r['path']]['sha']==r['sha'],'Existing Git blob changed: '+r['path']
    for p in files:assert by[p.relative_to(ROOT).as_posix()]['sha']==blobid(p.read_bytes())
    body='''## Issue36 / PR37 — research author review only

Parent handoff pinned at `'''+PIN+'''`. This PR targets PR37's research branch so its diff contains only the new audit directory. No formal manuscript integration or compilation.

### Actual results
- All15 original published reference identities checked; all29 original citation appearances receive separate claim verdicts.
- Ten original references have fulltext L3 evidence; four remain abstract-only L2; An2023 has primary identity plus a secondary deposited abstract, not primary fulltext. Seven original citation appearances remain PENDING.
- G01: Yin2020 `10.1038/s41467-020-16083-1`, L3 within random-FCC misfit/elasticity scope.
- G02: Zhang2026 `10.1038/s41524-025-01942-6`, L3 within atomistic pinning/CRSS scope.
- G03 remains **[CITATION_PENDING:G03]**. Yue Ti-series fulltext unavailable; Lu2026 fulltext is a feedstock/aging comparison, not a silent substitute for alloying. A separate unapplied author scope option is supplied.
- Complete locked author text retained: ten prose paragraphs plus heading (eleven blocks). All SHAP decimal values/panel references retained. Seven explicit localized evidence-scope changes appear in the author diff, not the formal source.
-17 cited review identities,18 library records including the nonadopted Lu candidate;12 identity-verified unapplied BibTeX proposals. JIF2025 gates remain PENDING, not fabricated.

### Key evidence corrections
Lee uses breakdown/CP, not SHAP; Liang B1/B2 is a misfit grouping, not a crystallographic phase; Feng crack evidence is cyclic loading, with ductile-transformable B2; Ren does not prove melting-point dispersion causes elongation. No external paper establishes A-D B2/Laves/dislocation walls.

### Protection and checks
All1494 protected source SHA256s unchanged; original checkout HEAD and index unchanged. Remote Git tree verification confirms no pre-existing path/blob changed, only audit additions. No TeX/Bib/PDF/Figure7/model/data write; no compilation/training/SHAP recomputation/candidate rerun; no copyrighted fulltext PDF uploaded. Root handoff untouched; task-local handoff provided. No merge.

Start with `manuscript/workflow_audits/s43_citation_evidence_codex_result_20261104/README.md`, then the complete author text,29-row verdict CSV, gap closure table, source library and pending list. Author approval is required before any formal integration.

Refs #36. Do not close the scientific evidence issue while G03/five primary fulltexts remain unresolved.
'''
    result=h.gh('/pulls',method='POST',json=dict(title='Review: Section4.3 all-citation evidence audit and G01–G03 gates',head=BRANCH,base=BASE,body=body,draft=True))
    assert result['draft'] and not result.get('merged_at')
    info=dict(commit=commit,url=result['html_url'],number=result['number'],base=BASE,head=BRANCH,files=len(files),remote_tree_verified=True,merged=False,draft=True)
    out('PUBLICATION_RESULT.json',json.dumps(info,indent=2));print(json.dumps(info),flush=True)
    # Do not rewrite tracked delivery files after committing them.
    state=json.loads((OUT/'BASELINE.json').read_text(encoding='utf-8'))
    assert command(['git','rev-parse','HEAD']).strip()==state['head']
    assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==state['index_sha256']
    return info

if __name__=='__main__':publish()
