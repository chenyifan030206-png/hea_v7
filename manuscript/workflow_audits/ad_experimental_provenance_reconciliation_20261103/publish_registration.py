"""Add exact originals and a new audit; never stage/switch the dirty source checkout."""
from reconcile_core import *
from close_registration import run as validate
BRANCH='codex/ad-experimental-provenance-20261103'

def protected():
    b=json.loads((OUT/'BASELINE.json').read_text());assert command(['git','rev-parse','HEAD']).strip()==b['head'];assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==b['index_sha256']
    for r in readcsv(OUT/'PROTECTED_BEFORE.csv'):
        p=Path(r['path']);p=p if p.is_absolute() else ROOT/p;assert sha(p)==r['sha256_before'],r['path']

def write_commit(parent,files,message):
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'ad-original-reconciliation-controlled-index');git('read-tree',parent,env=env)
    for path,data in files.items():
        assert len(data)<50*1024*1024,path
        oid=git('hash-object','-w','--stdin',data=data);git('update-index','--add','--cacheinfo','100644,'+oid+','+path,env=env)
    tree=git('write-tree','--missing-ok',env=env);return git('commit-tree',tree,'-p',parent,'-m',message)

def push(commit,parent=None):
    if parent:git('update-ref','refs/heads/'+BRANCH,commit,parent)
    else:git('branch',BRANCH,commit)
    print(git('-c','http.postBuffer=268435456','-c','http.version=HTTP/1.1','push','origin','refs/heads/'+BRANCH+':refs/heads/'+BRANCH),flush=True)
    assert git('ls-remote','origin','refs/heads/'+BRANCH).split()[0]==commit

def run():
    validate();protected();assert h.gh('')['private']
    old=h.gh('/pulls/31');assert old['head']['sha']==PIN and old['draft'] and not old['merged']
    assert not git('ls-remote','origin','refs/heads/'+BRANCH),'Existing branch: no overwrite'
    print(git('fetch','--depth=1','--filter=blob:none','origin','refs/heads/'+BASE+':refs/remotes/origin/'+BASE),flush=True)
    plan=readcsv(OUT/'ORIGINAL_SYNC_DECISION_MANIFEST.csv');adds=[r for r in plan if r['sync_action']=='ADD_ORIGINAL'];assert len(adds)==98
    oldtree={r['path']:r for r in json.loads((OUT/'PINNED_GIT_TREE.json').read_text())['tree'] if r['type']=='blob'}
    files={};ap=OUT.relative_to(ROOT).as_posix()+'/'
    for p in sorted(OUT.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts or p.name.startswith('PUBLICATION_') or p.name=='FILES_PUBLISHED.csv':continue
        files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    for r in adds:
        path=r['path'];assert path.startswith(PREFIX) and path not in oldtree and not Path(path).name.startswith('~$');data=(ROOT/path).read_bytes();assert hashlib.sha256(data).hexdigest()==r['local_sha256'];files[path]=data
    table('FILES_PUBLISHED.csv',[dict(path=p,bytes=len(v),sha256=hashlib.sha256(v).hexdigest(),role='ORIGINAL_BYTE_COPY' if p.startswith(PREFIX) else 'NEW_AUDIT') for p,v in files.items()]);p=OUT/'FILES_PUBLISHED.csv';files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    commit=write_commit(PIN,files,'audit: reconcile experimental originals and register A-D specimen evidence; additive raw-source sync only')
    parts=[p for p in git('diff-tree','--no-commit-id','--name-status','-r','-z',commit).split('\0') if p]
    changes=list(zip(parts[::2],parts[1::2]));assert len(parts)%2==0
    assert changes and all(status=='A' for status,path in changes),'Only additive paths permitted'
    assert all(path in files for status,path in changes)
    out('PUBLICATION_PROGRESS.json',json.dumps(dict(first_commit=commit,branch=BRANCH,stage='COMMIT_CREATED'),indent=2));print('Prepared additive commit '+commit+'; files '+str(len(files)),flush=True)
    push(commit)
    tree=h.gh('/git/trees/'+commit,params={'recursive':'1'});assert not tree.get('truncated');newtree={r['path']:r for r in tree['tree'] if r['type']=='blob'}
    assert all(newtree[p]['sha']==r['sha'] for p,r in oldtree.items()),'An inherited file changed'
    for path,data in files.items():assert newtree[path]['sha']==blobid(data),path
    expcount=sum(p.startswith(PREFIX) for p in newtree);assert expcount==356
    receipt=dict(parent=PIN,verified_original_delivery_commit=commit,originals_added=98,priority_originals_added=51,parent_experimental_paths=258,result_experimental_paths=expcount,all258_parent_experimental_blobs_unchanged=True,all_parent_files_unchanged=True,all_uploaded_blobs_match_expected_Git_object_bytes=True,original_payload_SHA256='FILES_PUBLISHED.csv and ORIGINAL_SYNC_DECISION_MANIFEST.csv',new_LFS_required=False,protected_local_files=1494,formal_TeX_BibTeX_PDF_changed=False,checkout_HEAD_index_unchanged=True)
    out('REMOTE_SYNC_VERIFICATION.json',json.dumps(receipt,indent=2));out('PUBLISH_RECEIPT.md',f'''# Verified original delivery

Remote private branch`{BRANCH}` first data commit`{commit}` was actually retrieved through the GitHub Git-tree API.98 original path blobs match exact expected Git object IDs and recorded sourceSHA256. All parent files/blobs unchanged, including all258 prior experimental paths. Resultexp tree356files. No deletions/overwrites. All1494 local protected paths and originalHEAD/index rechecked. Second receipt-only commit records this already-performed verification; no source changes in that commit.
''')
    receiptfiles={p.relative_to(ROOT).as_posix():p.read_bytes() for p in [OUT/'REMOTE_SYNC_VERIFICATION.json',OUT/'PUBLISH_RECEIPT.md']}
    final=write_commit(commit,receiptfiles,'audit: record verified remote original-data delivery and unchanged parent tree');push(final,commit);protected()
    body=f'''## Scope and baseline
Pinned PR31 `{PIN}`; new audit plus98 additive byte-for-byte experimental original paths only. No inherited file modified/deleted, no formalTeX/BibTeX/PDF build/write, no model/SHAP/screening run. Private repo rechecked. Dirty local master HEAD/index untouched; separate Git object/index publication. Draft, do not merge.

## Actual reconciliation
349 local versus258 pinned expfiles;147local-only,56remote-only,202shared.184shared byte-identical,18exactCRLF-only differences, including GBKCSV and ANSI-RTF.doc. No samepath content conflict. Remote-only50raw-identical aliases+5newline aliases+1nonA-D G1unique field all retained.98original additions verified by actual GitHub tree, now356expfiles.51priority additions:October29,CD-XRD6,Jiangxi16 (native reportPDFs included). Two archives35members all already extracted identically;46derived files deferred and1Office lock excluded. No oversizednewGitblob/newLFS needed.

## Specimen findings and open gates
A20valid points recovered(mean378.935,SD8.324236965),B10valid(mean472.6,SD3.186778241) and5historicBedge exclusions retained. First10A reproduce376.770 arithmetically but are NOT approved as spatially fixed10. C/D raw10/SD still not located after nativeDOCX/XLSX/PPT/archive search; no generated points.

Full A-D trace/family/coupon ledger, same-scale full-raster candidates and nativeEDS original media delivered. Pixel arrays/palette/dimensions unchanged; no contact sheet substitutes for originals. ABfracture500x20um andCD200x50um remain separate pairs; exact coupons/depth unresolved. OctoberB2section is not SeptemberB2fracture. BCnominal1atFe-toCo is not an isolated measured perturbation: nativeM1Wt% also differs inTi/Ni/Cr; actualROI units cannot be treated as nominalat.%. No B2/cleavage/dislocation/HDI causality asserted.

28 gradedL3/L4 literature-to-experiment mechanism links and all60Fig7display-attribution links registered; L1/L2 not promoted. Existing source fulltext container hashes reconciled separately from extractedTXT; copyrighted fulltexts not uploaded.1494protected files hash-identical. No new/repeat experiment requested. Stop for author specimen/mechanism review before4.3–4.5 writing.

Audit: `{ap}`. Exact sync exclusions and unresolved decisions are explicit. Local original handoff remains protected; task handoff is audit-local.
'''
    pr=h.gh('/pulls',method='POST',json=dict(title='Audit: reconcile original experiments and A–D specimen provenance; additive raw-data sync',head=BRANCH,base=BASE,body=body,draft=True))
    result=dict(commit=final,original_delivery_commit=commit,parent=PIN,branch=BRANCH,base=BASE,pr=pr['html_url'],number=pr['number'],draft=pr['draft'],merged=pr['merged'],originals=98,remote_exp_files=356,audit=ap)
    out('PUBLICATION_RESULT.json',json.dumps(result,indent=2));print(json.dumps(result),flush=True)

if __name__=='__main__':run()
