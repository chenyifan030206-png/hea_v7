"""Fast-forward the same Draft PR with additional actually reviewed native fields."""
from core_review import *

def run():
    result=json.loads((OUT/'PUBLICATION_RESULT.json').read_text());parent=result['commit'];branch=result['branch'];pr=h.gh('/pulls/'+str(result['number']))
    assert h.gh('')['private'] and pr['draft'] and not pr['merged'] and pr['head']['sha']==parent
    baseline=json.loads((OUT/'BASELINE.json').read_text());assert command(['git','rev-parse','HEAD']).strip()==baseline['head'];assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==baseline['index_sha256']
    for r in readcsv(OUT/'PROTECTED_HASHES.csv'):
        p=Path(r['path']);p=p if p.is_absolute() else ROOT/p;assert sha(p)==r['sha256_before']
    files={}
    for p in sorted(OUT.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts or p.name.startswith('PUBLICATION_') or p.name in ['REMOTE_DELIVERY_VERIFICATION.json','FILES_PUBLISHED.csv']:continue
        files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    table('FILES_PUBLISHED.csv',[dict(path=p,bytes=len(v),sha256=hashlib.sha256(v).hexdigest()) for p,v in files.items()]);p=OUT/'FILES_PUBLISHED.csv';files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'s43-s45-research-followup-index');git('read-tree',parent,env=env)
    for path,data in files.items():
        assert path.startswith(OUT.relative_to(ROOT).as_posix()+'/') and len(data)<50*1024*1024
        oid=git('hash-object','-w','--stdin',data=data);git('update-index','--add','--cacheinfo','100644,'+oid+','+path,env=env)
    tree=git('write-tree','--missing-ok',env=env);commit=git('commit-tree',tree,'-p',parent,'-m','audit: complete remaining native section survey and document stitched TIFF decode limit')
    changed=git('diff-tree','--no-commit-id','--name-only','-r',commit).splitlines();assert changed and all(x.startswith(OUT.relative_to(ROOT).as_posix()+'/') for x in changed)
    git('update-ref','refs/heads/'+branch,commit,parent);print(git('-c','http.postBuffer=268435456','-c','http.version=HTTP/1.1','push','origin','refs/heads/'+branch+':refs/heads/'+branch),flush=True)
    assert git('ls-remote','origin','refs/heads/'+branch).split()[0]==commit
    body=pr['body'].replace('51 original image fields visually reviewed','87 original image fields visually reviewed').replace('245 prepared preview items are NOT245 independently interpreted scientific images','281 prepared preview items are NOT281 independently interpreted scientific images')
    body+='\n\n## Native-section survey completion\nThe remaining36 unique July15/22 native section fields were also actually viewed, reaching87 reviewed originals (84 acquisitionTIF fields plus3 optical/position images). All named canonical A-D native acquisition-series frames are included; duplicate/historical/derived pictures are inventoried rather than treated as independent experiments. A stitchedTIFF native decoder exits Windows process3221226505; A/Bstitched headers/hashes registered but full stitched decoding not claimed, no repair/resave. Additional report/contacts and decoder boundary are delivered. Still no formal source/figure/data edits.\n'
    h.gh('/pulls/'+str(result['number']),method='PATCH',json={'body':body})
    result.update(commit=commit,previous_audit_commit=parent,parent=PIN,files=len(files));out('PUBLICATION_RESULT.json',json.dumps(result,indent=2));print(json.dumps(result),flush=True)
if __name__=='__main__':run()
