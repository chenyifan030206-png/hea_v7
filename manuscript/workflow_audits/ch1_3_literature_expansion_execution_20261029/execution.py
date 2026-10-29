"""Controlled literature intake; no model/data operations."""
from pathlib import Path
import sys, importlib.util, json, csv, hashlib, base64, subprocess, re
ROOT=Path(__file__).resolve().parents[3]
A=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('safe_source', ROOT/'manuscript/workflow_audits/s34_final_integration_20261028/s34_task.py')
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
BRANCH='audit/literature-corpus-and-skill-20261029'
PREFIX='manuscript/workflow_audits/ch1_3_literature_expansion_20261029/'
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def table(name,rows):
    keys=list(dict.fromkeys(k for row in rows for k in row))
    with (A/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
def intake():
    repo=h.gh('');assert repo['private'], 'Private repository required'
    v=h.gh('/branches/'+BRANCH);sha=v['commit']['sha']
    tree=h.gh('/git/trees/'+sha,params={'recursive':1});assert not tree.get('truncated')
    paths=[x for x in tree['tree'] if x['type']=='blob' and (x['path'].startswith(PREFIX) or x['path'].startswith('.agents/skills/hea-v7-literature-discovery/'))]
    rows=[]
    for x in paths:
        p=ROOT/x['path']
        if p.exists():
            rows.append({'path':x['path'],'source_commit':sha,'sha256':digest(p),'action':'existing; not overwritten'});continue
        obj=h.gh('/git/blobs/'+x['sha']);data=base64.b64decode(obj['content'])
        assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==x['sha']
        p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
        rows.append({'path':x['path'],'source_commit':sha,'sha256':digest(p),'action':'exact handoff material intake'})
    (A/'REMOTE_BASE.json').write_text(json.dumps({'branch':BRANCH,'sha':sha,'private':True},indent=2),encoding='utf-8')
    table('HANDOFF_INTAKE.csv',rows)
    backups=A/'.local_backups';backups.mkdir(exist_ok=True)
    for p in (ROOT/'manuscript/latex').rglob('*'):
        if p.is_file() and (p.suffix in ('.tex','.bib','.sty','.cls','.png','.svg','.pdf') and 'exp' not in p.relative_to(ROOT/'manuscript/latex').parts):
            rel=p.relative_to(ROOT);rows2=0
            if p.suffix in ('.tex','.bib','.sty','.cls'):
                out=backups/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(p.read_bytes())
    protect=[]
    for base in ['manuscript/latex/sections','manuscript/latex/figures','manuscript/latex/bib','models','datasets','reports/feature_optimized_mainline_v2_refreeze_completion','reports/derived_rep_cand_v1','manuscript/latex/exp']:
        d=ROOT/base
        if d.exists():
            for p in d.rglob('*'):
                if p.is_file():protect.append({'path':p.relative_to(ROOT).as_posix(),'sha256':digest(p)})
    table('PROTECTED_BEFORE.csv',protect)
    print(json.dumps({'remote_sha':sha,'files_intaken':len(rows),'protected_files':len(protect)}))
if __name__=='__main__':intake()
