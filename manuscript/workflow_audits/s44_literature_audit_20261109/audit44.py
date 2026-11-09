"""Additive S4.4 evidence audit; no manuscript, model, or figure mutation."""
from pathlib import Path
import sys,json,base64,hashlib,csv,re,os,collections,difflib
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/s43_final_integration_20261104'))
from core39 import h,git,G,sha,blobid
PIN='a0b0ca23fa48867f5dc30b75984c33c576d1b901'
BRANCH='codex/s44-literature-pool-workflow-20261109'
PREFIX='manuscript/material_pool_repository/literature_pools/s4_4_candidate_prioritization_20261109/'
CACHE=Path.home()/'.codex/task_sources/hea_s44_20261109'
def write(p,s):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def csvwrite(p,rows):
    rows=list(rows);p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def remote(path):
    p=CACHE/'remote'/path
    if not p.exists():
        r=h.gh('/contents/'+path,params={'ref':PIN});data=base64.b64decode(r['content']);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
    return p
def intake():
    t=h.gh('/git/trees/'+PIN,params={'recursive':'1'});assert not t.get('truncated')
    write(CACHE/'tree.json',json.dumps(t))
    paths=['README.md','AGENTS.md','manuscript/README.md','manuscript/PROJECT_HANDOFF_LOG.md','manuscript/material_pool_repository/MATERIAL_POOL_REPOSITORY_INDEX.md','manuscript/section_writing_protocol.md','manuscript/skills/literature_round_protocol.md','manuscript/skills/claim_evidence_alignment_protocol.md','manuscript/skills/reviewer_self_check_protocol.md']
    paths += ['manuscript/latex/drafts/_writing_training/'+n for n in ['CODEX_SECTION_DRAFTING_PROTOCOL.md','CITATION_DISCIPLINE_RULES.md','HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md']]
    paths += [x['path'] for x in t['tree'] if x['type']=='blob' and x['path'].startswith(PREFIX)]
    for p in paths:remote(p)
    baseline=[]
    roots=['manuscript/latex','models','reports/derived_rep_cand_v1','reports/feature_optimized_mainline_v2_refreeze_completion']
    for root in roots:
        for p in (ROOT/root).rglob('*'):
            if p.is_file():baseline.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),bytes=p.stat().st_size))
    csvwrite(OUT/'PROTECTED_BEFORE.csv',baseline)
    write(OUT/'BASELINE.json',json.dumps(dict(remote_commit=PIN,branch=BRANCH,local_head=git_original('rev-parse','HEAD'),local_index_sha256=sha(ROOT/'.git/index')),indent=2))
    csvwrite(OUT/'RULES_READ.csv',[dict(path=p,sha256=sha(remote(p)),source=PIN) for p in paths])
def git_original(*args):
    import subprocess
    return subprocess.check_output(['git',*args],cwd=ROOT,text=True,encoding='utf-8').strip()
if __name__=='__main__':
    if sys.argv[1]=='intake':intake()
