"""Explicit scoped publication and real PDF LFS upload; no original-worktree commit."""
from core39 import *

def publish():
    q=json.loads((OUT/'QA_RESULTS.json').read_text(encoding='utf-8'));baseline=json.loads((OUT/'BASELINE.json').read_text(encoding='utf-8'))
    assert sha(ROOT/PDF)==q['pdf_sha256'];assert h.gh('')['private'];assert not git('ls-remote','origin','refs/heads/'+BRANCH),'Never overwrite another branch'
    assert command(['git','rev-parse','HEAD']).strip()==baseline['head'];assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==baseline['index_sha256']
    git('fetch','--depth=1','--filter=blob:none','origin','refs/heads/'+REF+':refs/remotes/origin/'+REF);assert git('rev-parse','refs/remotes/origin/'+REF).strip()==PIN
    tree=json.loads((OUT/'PINNED_TREE.json').read_text(encoding='utf-8'));by={r['path']:r for r in tree['tree'] if r['type']=='blob'}
    def remote(path):
        p=CACHE/(path.replace('/','_')+'.remote')
        if not p.exists():p.write_bytes(base64.b64decode(h.gh('/git/blobs/'+by[path]['sha'])['content']))
        data=p.read_bytes();assert blobid(data)==by[path]['sha'];return data
    # Compare and preserve BOTH local and remote non-target subsection bytes.
    local=(ROOT/S4).read_bytes();lp,ls,lt=split_s43(local);bp,bs,bt=split_s43(backup_path(S4).read_bytes());assert lp==bp and lt==bt
    original_remote=remote(S4);rp,rs,rt=split_s43(original_remote);nl=b'\r\n' if b'\r\n' in original_remote else b'\n';published_s4=rp+ls.replace(b'\r\n',b'\n').replace(b'\n',nl)+rt
    assert remote(BIB).decode('utf-8').replace('\r\n','\n')==backup_path(BIB).read_text(encoding='utf-8'),'Parent BibTeX divergence requires review'
    oldwrap=remote(WRAP);assert b'(c) YS-high, (d) UTS-high' in oldwrap;newwrap=oldwrap.replace(b'(c) YS-high, (d) UTS-high',b'(c) UTS-high, (d) YS-high')
    # Actual protected dependency divergences predate this task; never synchronize them without authorization.
    out('PUBLICATION_SCOPE_NOTICE.md','# Scoped local/remote source protection\n\nActual compiled PDF comes from latest LOCAL formal source. Remote Results receives ONLY the approved4.3 subsection; its non-target prefix/suffix remains byte-identical to the handoff parent. Local Results non-target prefix/suffix also remains byte-identical to its backup. A pre-existing4.1 wording difference is retained in each, not silently resolved. Main.tex and most wrapper differences are CRLF-only; the local Fig1 caption and Fig1/2/7 image versions also differ from the parent and are protected, not uploaded. See LOCAL_PARENT_ALIGNMENT.csv. Therefore full-tree remote rebuild reproducibility is NOT claimed. Aligning those protected dependencies requires separate authorization; the delivered PDF is a real local build, not a remote CI build.\n\nFigure7 caption correction is based on actual local pixels and frozen task mapping; onlyc/d text patched in the parent wrapper. No image bytes changed. The current PDF is uploaded through the existing LFS rule with a SHA256-equal object.\n')
    bullet=next(x for x in (ROOT/HAND).read_text(encoding='utf-8').splitlines() if x.startswith('- 2026-11-04: Issue39 author-approved'))
    oldlog=remote(HAND).decode('utf-8');marker='## 14. Recent action log';assert marker in oldlog and bullet not in oldlog
    proc=subprocess.run(['git','--git-dir='+str(G),'lfs','clean','--',PDF],input=(ROOT/PDF).read_bytes(),capture_output=True,cwd=ROOT)
    assert proc.returncode==0 and ('oid sha256:'+q['pdf_sha256']).encode() in proc.stdout
    (OUT/'PDF_LFS_POINTER.txt').write_bytes(proc.stdout)
    print('Uploading actual57MB PDF via Git LFS',flush=True);print(git('lfs','push','--object-id','origin',q['pdf_sha256']),flush=True)
    files={S4:published_s4,BIB:(ROOT/BIB).read_bytes(),WRAP:newwrap,PDF:proc.stdout,HAND:oldlog.replace(marker,marker+'\n\n'+bullet,1).encode('utf-8')}
    prefix=OUT.relative_to(ROOT).as_posix()+'/'
    for p in OUT.rglob('*'):
        if not p.is_file():continue
        rel=p.relative_to(OUT)
        if any(x in ['backups','__pycache__'] for x in rel.parts) or p.name.startswith('PUBLICATION_') or p.name in ['FILES_PUBLISHED.csv','SECTION_4_3_TECHNICALLY_NORMALIZED.tex']:continue
        if rel.parts[0]=='pdf_pages' and (len(rel.parts)<2 or rel.parts[1]!='final'):continue
        data=p.read_bytes();assert len(data)<50*1024*1024,p
        if p.suffix.lower() in ['.md','.txt','.json','.csv','.py','.patch']:
            assert not re.search(rb'\b(?:ghp_|gho_|github_pat_)[A-Za-z0-9_]{20,}',data),'Credential-like string'
        files[p.relative_to(ROOT).as_posix()]=data
    # Scope notice is a deliverable, unlike local-only publication receipts.
    p=OUT/'PUBLICATION_SCOPE_NOTICE.md';files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    table('FILES_PUBLISHED.csv',[dict(path=k,bytes=len(v),sha256=hashlib.sha256(v).hexdigest()) for k,v in sorted(files.items())]);p=OUT/'FILES_PUBLISHED.csv';files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'s43-final-formal-controlled-index');git('read-tree',PIN,env=env)
    for path,data in sorted(files.items()):
        oid=git('hash-object','-w','--stdin',data=data).strip();assert oid==blobid(data);git('update-index','--add','--cacheinfo','100644,'+oid+','+path,env=env)
    treeid=git('write-tree','--missing-ok',env=env).strip();commit=git('commit-tree',treeid,'-p',PIN,'-m','manuscript: integrate approved Section 4.3, reconcile citations and build formal PDF').strip()
    changed=git('-c','core.quotepath=false','diff-tree','--no-commit-id','--name-only','-r',commit).splitlines();assert all(p in ALLOWED or p.startswith(prefix) for p in changed)
    git('branch',BRANCH,commit);print(git('-c','http.version=HTTP/1.1','push','origin','refs/heads/'+BRANCH+':refs/heads/'+BRANCH),flush=True)
    assert git('ls-remote','origin','refs/heads/'+BRANCH).split()[0]==commit
    rtree=h.gh('/git/trees/'+commit,params={'recursive':'1'});assert not rtree.get('truncated');after={r['path']:r for r in rtree['tree'] if r['type']=='blob'}
    assert all(after[k]['sha']==r['sha'] for k,r in by.items() if k not in ALLOWED)
    assert all(after[k]['sha']==blobid(v) for k,v in files.items())
    body='''## Issue39 — source-first author-approved4.3 integration
Unique author source pinned a9f3864bd710c68491ba3b015dd979bf23f5afe4, not PR38 prose. Latest LOCAL official source patched only within4.3;10 paragraphs and all decimal SHAP values canonical-equivalent after permitted TeX typography and three same-group numeric-order fixes.13 BibTeX additions, one verified Toda author-encoding repair; no duplicate DOI/key. Caption-only Figure7 correction (c)UTS-high,(d)YS-high confirmed from actual image; no image/data change. Project action log records this task. Draft only, no merge.

## Actual build and visual QA
Serial xelatex -> bibtex -> xelatex -> xelatex final steps all exit0. Actual formal PDF21 physical pages,65 printed references,118 BibTeX entries;18 Section4.3 identities/32 appearances. All21 pages rendered and reviewed; pages1-18 pixel-identical to earlier reviewed render after bibliography-only cleanup; final19-21 rechecked.4.3 startsphysical12; Figure7physical14 (printed12),4.4 begins samephysical15 right column. Figures4/5/6 remain11/12/13. No fatal, undefined citation/reference, duplicate label, missing glyph or overfull hbox.20 underfullhbox(previous18);two inherited overfullvbox unchanged. One intermediate VSCode auto-build collision caused truncated aux; waited for it to finish, then successful serial rebuild, no settings change. Full failed/final logs retained. PDF uploaded as exact SHA256 LFS object.

## Scientific issues explicitly not silently changed
Zhuang2025 DOI10.1016/j.apsusc.2025.163085 identity and publisher abstract verified;L2 supports broad Ti/B2 refinement/homogenization-hardness association, not fulltext quantitative closure.12 used sources retain priorL3;five areL2;An remains identity plus secondary abstract. Five old primary fulltext gaps remain. Approved Lee joint SHAP citation, Feng cyclic-to-generic scope, Liang BCC model scope and Ren causality issues are separately flagged with optional author suggestions; no rewriting approved scientific conclusions. Two descending citation groups remain in protected4.4 and are not edited. JIF2025 not invented.

## Protection and inherited source differences
1494 hashes checked,1489 protected unchanged;only allowed five targets differ. Local4.1/4.2 and4.4+ bytes unchanged; Sections1-3/5, all image/SHAP pixels, models, T1-T5, Pareto/profiles/candidates/A-D/raw data untouched. Original dirty checkout HEAD/index unchanged; isolated publication index used. Remote Results non-target bytes also protected. Pre-existing remote/local4.1 phrase and Fig1 caption/Fig1/2/7 image-version differences are NOT synchronized outside scope. Thus this is an actual LOCAL PDF build, and full-tree remote reproducibility is not claimed; PUBLICATION_SCOPE_NOTICE.md records this limitation.

Audit: manuscript/workflow_audits/s43_final_integration_20261104/. See exact author/Bib/caption diffs, citation numbers, claim evidence, all-page PNGs, build logs, protected hashes and pending list. Refs #39. Keep unmerged for author scientific review.
'''
    pr=h.gh('/pulls',method='POST',json=dict(title='S4.3 author-approved formal integration, citation audit and compiled PDF',head=BRANCH,base=REF,body=body,draft=True));assert pr['draft'] and not pr.get('merged_at')
    result=dict(commit=commit,pr=pr['html_url'],number=pr['number'],branch=BRANCH,base=REF,pdf_download='https://github.com/chenyifan030206-png/hea_v7/raw/'+commit+'/'+PDF,pdf_sha256=q['pdf_sha256'],pdf_pages=q['pages'],printed_references=q['printed_references'],files=len(files),draft=True,merged=False,remote_tree_verified=True)
    out('PUBLICATION_RESULT.json',json.dumps(result,indent=2));print(json.dumps(result),flush=True)
    return result
if __name__=='__main__':publish()
