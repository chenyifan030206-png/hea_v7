from task import *
BRANCH='codex/ch1-3-citation-local-final-20261029'
def run():
    info=json.loads((A/'REMOTE_REVISIONS.json').read_text());base=info['11']['sha'];pr11=h.gh('/pulls/11')
    assert pr11['head']['sha']==base and not pr11['merged'] and h.gh('')['private']
    assert not git('ls-remote','origin','refs/heads/'+BRANCH),'Do not overwrite an existing implementation branch'
    pdf=ROOT/'manuscript/latex/main_elsevier.pdf';q=json.loads((A/'QA_RESULTS.json').read_text());assert digest(pdf)==q['pdf_sha256']
    status={'local_branch':subprocess.check_output(['git','branch','--show-current'],cwd=ROOT).decode().strip(),'local_master':subprocess.check_output(['git','rev-parse','master'],cwd=ROOT).decode().strip(),'cached_origin_master':subprocess.check_output(['git','rev-parse','origin/master'],cwd=ROOT).decode().strip(),'github_master':h.gh('/branches/master')['commit']['sha'],'fetched_pr8':info['8'],'fetched_pr9':info['9'],'publication_parent_pr11':base,'original_index_used':False}
    (A/'REMOTE_SYNC_STATUS.json').write_text(json.dumps(status,indent=2),encoding='utf-8')
    change=[];backup={r['path']:r for r in csv.DictReader((A/'RECOVERABLE_BACKUP_MANIFEST.csv').open(encoding='utf-8-sig'))}
    for path in ['manuscript/latex/bib/references.bib','manuscript/PROJECT_HANDOFF_LOG.md','manuscript/latex/main_elsevier.pdf']:
        change.append({'path':path,'before_sha256':backup[path]['sha256'],'after_sha256':digest(ROOT/path),'role':'one BibTeX formatting field / administrative log / fresh compiled PDF'})
    for p in A.rglob('*'):
        if p.is_file() and not any(x.startswith('.local_') or x=='__pycache__' for x in p.relative_to(A).parts):change.append({'path':p.relative_to(ROOT).as_posix(),'before_sha256':'NEW','after_sha256':digest(p),'role':'task audit/materials/tooling'})
    table('FILES_CHANGED.csv',change)
    # The scientific sources are already current; ship only the actual one-field
    # BibTeX difference plus build/log/audit. Never stage dirty-root deletions.
    p=subprocess.run(['git','--git-dir='+str(G),'lfs','clean','--','manuscript/latex/main_elsevier.pdf'],input=pdf.read_bytes(),capture_output=True,cwd=ROOT)
    assert p.returncode==0 and ('oid sha256:'+digest(pdf)).encode() in p.stdout
    pointer=p.stdout;(A/'PDF_LFS_POINTER.txt').write_bytes(pointer);print(git('lfs','push','--object-id','origin',digest(pdf)),flush=True)
    files={x:ROOT/x for x in ['manuscript/latex/bib/references.bib','manuscript/PROJECT_HANDOFF_LOG.md','manuscript/latex/main_elsevier.pdf']}
    for p in A.rglob('*'):
        rel=p.relative_to(A)
        if not p.is_file() or any(x.startswith('.local_') or x=='__pycache__' for x in rel.parts):continue
        if p.name.startswith('PUBLICATION_'):continue
        files[p.relative_to(ROOT).as_posix()]=p
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'controlled-index');git('read-tree',base,env=env)
    for rel,p in sorted(files.items()):
        blob=git('hash-object','-w','--stdin',data=pointer if rel=='manuscript/latex/main_elsevier.pdf' else p.read_bytes());git('update-index','--add','--cacheinfo','100644,'+blob+','+rel,env=env)
    tree=git('write-tree','--missing-ok',env=env);sha=git('commit-tree',tree,'-p',base,'-m','audit: reconcile PR8-9 citations with latest formal source and rebuild PDF')
    git('branch',BRANCH,sha);print('New integration commit',sha,flush=True);print(git('push','origin','refs/heads/'+BRANCH+':refs/heads/'+BRANCH),flush=True)
    assert git('ls-remote','origin','refs/heads/'+BRANCH).split()[0]==sha
    body='''## Source-first final local reconciliation of PR8/9\n\nRequested review branches were fetched and all8 specified materials read; latest formal Windows source and subsequent PR11 fixes take precedence over older remote paragraphs. This independent PR compares against the latest unmerged PR11 branch to avoid duplicating or rolling back its changes. No merge/rebase/checkout or dirty-index blanket staging.\n\n-27 recoverable local source/Bib/main/PDF backups with SHA256.\n-12 requested repair checks pass; all were already present apart from Cantor volume-range TeX encoding375-377 ->375--377. No prose changes; no references added/deleted.\n-Ten live DOI identities matched;3 optional old candidates checked but not automatically inserted.\n-Fresh actual local XeLaTeX/BibTeX/xdvipdfmx build20pages,61 rendered references (101 pool entries); PDF mtime and changed hash prove rebuild.\n-Ch1-3:34 works/34 occurrences, first-use numbers correct, groups ascending. Full old-formal/PR9-predicted/local-before/final mapping provided.\n-Fatal/undefined/duplicate/missing-character/overfull-hbox0; existing underfull20/vbox2 unchanged. All20pages rendered/reviewed, Fig1-9/Table1-5 positions unchanged.\n-734-file protection check, zero unauthorized changes; all section/main/wrapper/style bytes unchanged, including3.4/3.5/4.1/A-D. No model/data/ranking/image/raw-experiment changes.\n\n## Remaining gates\nWu/Du/Joseph/Li full-text quantitative/condition gates remain open with current bounded abstract support; inactive pool identities not falsely certified;15 old descending groups in protected Section4 remain out of scope. Existing frontmatter/experimental placeholders untouched. CI is static provenance/citation/syntax; real PDF build and visual QA are local.\n\nAudit: `manuscript/workflow_audits/ch1_3_citation_local_final_20261029/`. No automatic merge.\n'''
    pr=h.gh('/pulls',method='POST',json={'title':'Final local citation reconciliation of PR8/9 with fresh formal PDF','head':BRANCH,'base':pr11['head']['ref'],'body':body,'draft':True})
    result={'base':base,'commit':sha,'branch':BRANCH,'base_branch':pr11['head']['ref'],'pr':pr['html_url'],'draft':True,'merged':False,'files_published':len(files),'pdf_sha256':digest(pdf),'pdf_download':'https://github.com/chenyifan030206-png/hea_v7/raw/'+sha+'/manuscript/latex/main_elsevier.pdf'}
    (A/'PUBLICATION_RESULT.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result),flush=True)
if __name__=='__main__':run()
