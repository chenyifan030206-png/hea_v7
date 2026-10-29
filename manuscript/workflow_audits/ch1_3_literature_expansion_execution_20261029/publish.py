"""Publish scoped source-first objects in a separate bare repository, never the dirty worktree index."""
from execution import *
import os,shutil
G=A/'.local_publication.git';HEAD='codex/ch1-3-literature-integration-20261029'
def git(*args,data=None,env=None):
    p=subprocess.run(['git','--git-dir='+str(G),*args],input=data,capture_output=True,env=env)
    if p.returncode:raise RuntimeError(p.stderr.decode('utf-8',errors='replace')[-1800:])
    return p.stdout.decode('utf-8',errors='replace').strip()
def init():
    assert h.gh('')['private']
    if not G.exists():subprocess.run(['git','init','--bare',str(G)],check=True,capture_output=True)
    for key in ['user.name','user.email']:
        value=subprocess.check_output(['git','config','--get',key],cwd=ROOT).decode().strip();git('config',key,value)
    pr=h.proxy()
    if pr:git('config','http.proxy',pr['https'])
    if not git('remote'):git('remote','add','origin','https://github.com/chenyifan030206-png/hea_v7.git')
    git('config','remote.origin.promisor','true');git('config','remote.origin.partialclonefilter','blob:none')
    print('Fetching specified handoff branch into isolated object store',flush=True)
    print(git('fetch','--depth=1','--filter=blob:none','origin','refs/heads/'+BRANCH),flush=True)
    expected=json.loads((A/'REMOTE_BASE.json').read_text())['sha'];assert git('rev-parse','FETCH_HEAD')==expected
    print('isolated source baseline ready',expected,flush=True)
def commit(parent,files,message):
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'controlled-index')
    git('read-tree',parent,env=env)
    for rel,p in sorted(files.items()):
        data=p.read_bytes()
        if rel=='manuscript/latex/main_elsevier.pdf':
            clean=subprocess.run(['git','--git-dir='+str(G),'lfs','clean','--',rel],input=data,capture_output=True,cwd=ROOT)
            assert clean.returncode==0,clean.stderr.decode(errors='replace')[-800:]
            data=clean.stdout
            assert data.startswith(b'version https://git-lfs.github.com/spec/v1\n')
            assert ('oid sha256:'+digest(p)).encode() in data
            assert ('size '+str(p.stat().st_size)).encode() in data
            (A/'PDF_LFS_POINTER.txt').write_bytes(data)
        blob=git('hash-object','-w','--stdin',data=data)
        git('update-index','--add','--cacheinfo','100644,'+blob+','+rel,env=env)
    # Unchanged blobs belong to the promised remote baseline. Do not download
    # unrelated historical binary evidence merely to validate their presence.
    tree=git('write-tree','--missing-ok',env=env)
    return git('commit-tree',tree,'-p',parent,'-m',message)
def publish():
    assert h.gh('')['private'];base=json.loads((A/'REMOTE_BASE.json').read_text())['sha']
    # Current formal sources were already author-approved before this audit. Keep
    # their pre-existing differences from the old handoff in a separate baseline commit.
    before={str(p.relative_to(A/'.local_backups')).replace('\\','/'):p for p in (A/'.local_backups/manuscript/latex/sections').glob('0[123]*.tex')}
    before['manuscript/latex/bib/references.bib']=A/'.local_backups/manuscript/latex/bib/references.bib'
    baseline=commit(base,before,'sync: preserve latest approved formal source before literature integration')
    # Follow the existing .gitattributes rule; upload the actual PDF LFS object
    # before exposing a Git commit referring to it. No credentials leave GitHub.
    pdf=ROOT/'manuscript/latex/main_elsevier.pdf'
    clean=subprocess.run(['git','--git-dir='+str(G),'lfs','clean','--','manuscript/latex/main_elsevier.pdf'],input=pdf.read_bytes(),capture_output=True,cwd=ROOT)
    assert clean.returncode==0,clean.stderr.decode(errors='replace')[-800:]
    assert ('oid sha256:'+digest(pdf)).encode() in clean.stdout
    (A/'PDF_LFS_POINTER.txt').write_bytes(clean.stdout)
    print(git('lfs','push','--object-id','origin',digest(pdf)),flush=True)
    files={rel:ROOT/rel for rel in before}
    files['manuscript/PROJECT_HANDOFF_LOG.md']=ROOT/'manuscript/PROJECT_HANDOFF_LOG.md'
    files['manuscript/latex/main_elsevier.pdf']=ROOT/'manuscript/latex/main_elsevier.pdf'
    for p in A.rglob('*'):
        rel=p.relative_to(A)
        if not p.is_file() or any(x.startswith('.local_') or x in ('.remote_baseline','__pycache__') for x in rel.parts):continue
        if p.name=='PUBLICATION_RESULT.json':continue
        files[p.relative_to(ROOT).as_posix()]=p
    files['.github/workflows/literature-integration.yml']=A/'LITERATURE_CI_WORKFLOW.yml'
    final=commit(baseline,files,'audit: integrate evidence-graded Chapters 1-3 references and compiled PDF')
    existing=git('ls-remote','origin','refs/heads/'+HEAD)
    assert not existing,'Implementation branch exists; do not overwrite without review'
    git('update-ref','refs/heads/'+HEAD,final)
    print('Pushing new review branch only',final,flush=True)
    print(git('push','origin','refs/heads/'+HEAD+':refs/heads/'+HEAD),flush=True)
    assert git('ls-remote','origin','refs/heads/'+HEAD).split()[0]==final
    body='''## Source-first literature integration\n\nBased on the designated audit handoff branch, without merging PR8/9 or overwriting the newer formal source. Two separate commits distinguish preservation of the latest already-approved Windows source from this task citation changes. The exact task-only diff is FORMAL_SOURCE_DIFF.patch.\n\n- 319 initial DOI candidates; 303 identity-cleared corpus records with separate L1/L2/L3/L4 gates.\n- 17 user research PDFs found by SHA256; CAPTCHA excluded; ten additional lawful full texts obtained.\n- Six theme queries; twelve-seed one-hop graph with explicit429/bounded-forward limits.\n- Five newly cited BibTeX entries, four existing studies newly used in Chapters1-3, four unused wrong-DOI entries quarantined, Rao author encoding corrected.\n- 21 legacy anchors reconciled against the actual formal manuscript; no old paragraphs restored.\n- 20-page formal XeLaTeX/BibTeX PDF; fatal/undefined/duplicate/overfull-hbox zero; existing warnings documented.\n- 3.4/3.5, Section4/5, figures, scientific models, scores and raw experiments unchanged.\n\n## Evidence gates still open\nJoseph2022 and Li2023 numerical/state-specific assertions still require full-text review; Cantor full-text not obtained; the composite processing-defect statement still needs a narrower primary source. Corpus L1 records are not adoption approvals. Two inactive uncertain identities remain pending. No claim that every discovered DOI or all forward citations were exhaustively read.\n\nDo not merge automatically. Copyrighted source PDFs/raw scholarly caches are local only.\n'''
    pr=h.gh('/pulls',method='POST',json={'title':'Chapters 1-3: evidence-graded literature corpus and controlled integration','head':HEAD,'base':BRANCH,'body':body,'draft':True})
    result={'branch':HEAD,'base_branch':BRANCH,'base_commit':base,'formal_source_alignment_commit':baseline,'commit':final,'pr':pr['html_url'],'draft':pr['draft'],'merged':False,'files_published':len(files),'pdf_sha256':digest(pdf),'pdf_download':'https://media.githubusercontent.com/media/chenyifan030206-png/hea_v7/'+final+'/manuscript/latex/main_elsevier.pdf'}
    (A/'PUBLICATION_RESULT.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result),flush=True)
if __name__=='__main__':{'init':init,'publish':publish}[sys.argv[1]]()
