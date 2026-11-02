"""Append actual remote verification/CI evidence to the same unmerged Draft PR."""
from core42 import *

def run():
    v=json.loads((OUT/'PUBLICATION_RESULT.json').read_text());check=json.loads((OUT/'REMOTE_DELIVERY_VERIFICATION.json').read_text());commit=v['commit'];branch=v['branch']
    assert git('ls-remote','origin','refs/heads/'+branch).split()[0]==commit
    text=f'''# Post-publication delivery verification |2026-11-02

Implementation commit `{commit}`; Draft PR `{v['pr']}`, base `{v['base']}`. No PR merged. A subsequent audit-only commit adds this verification; manuscript/PDF content is unchanged.

Actual PDF{v['pdf_pages']} pages,{v['pdf_bytes']} bytes. Downloaded the GitHub LFS object again and matched SHA256 `{v['pdf_sha256']}` against formal local PDF. Confirmed uploaded S4.2 matches local approved subsection; remote non4.2 prefix/suffix and bibliography remain identical to parent. Local non4.2 Results bytes and1489 protected artifacts unchanged. Original checkout HEAD/index unchanged.

IMPORTANT reproducibility limitation: local S4.1's pre-existing phrase `不同颜色代表不同的预测任务` differs from parent's `不同颜色区分对应的预测任务`. Remote non4.2 source is deliberately not overwritten. Four other substantive protected dependency differences are Fig1 PNG/caption, Fig2 PNG and Fig7 PNG; no such file was modified/uploaded. Therefore actual LOCAL PDF is verified, but a remote checkout is not claimed byte-equivalent or identically rebuildable. SOURCE_DIFF.patch is exact local task diff; PUBLICATION_SCOPE_NOTICE.md explains transport scope.

CI for implementation commit: Literature integration checks FAILED, completed. URL: https://github.com/chenyifan030206-png/hea_v7/actions/runs/41458260753 . Job125320409980 fails in historical `ch1_3_literature_expansion_execution_20261029/validate_integration.py`, line9, whole-file SHA assertion for Results.tex. Current authorized S4.2 edit naturally differs from that old hash. No modification of historical integrity tables/workflow was authorized or made. CI_JOB_125320409980.log is the actual runner log. This is distinct from successful real XeLaTeX/BibTeX compile; never report green CI.

First normal source push failed curl65 seek callback; normal retry with per-command http.postBuffer268435456 and HTTP/1.1 succeeded. No force, reset, merge, rebase, clean or global Git config edits.

Scientific pending items remain: macro .752 skips unknown label, all-nine .71349; eight prevalence disagreements; Fig5 protocol-layer mixing/FS0 featurecount inconsistency; UTS rounded-baseline delta;11 inherited descending groups outside4.2. Source/BibTeX identities not silently corrected and no new citations. Numeric/citation/protection details are in the accompanying CSVs and reports. No claim of final scientific clearance.
'''
    out('FINAL_DELIVERY_CHECK.md',text)
    paths=['FINAL_DELIVERY_CHECK.md','REMOTE_DELIVERY_VERIFICATION.json','CI_JOB_125320409980.log','close42.py']
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'s42-final-verification-index');git('read-tree',commit,env=env)
    for name in paths:
        p=OUT/name;data=p.read_bytes();oid=git('hash-object','-w','--stdin',data=data);git('update-index','--add','--cacheinfo','100644,'+oid+','+p.relative_to(ROOT).as_posix(),env=env)
    tree=git('write-tree','--missing-ok',env=env);new=git('commit-tree',tree,'-p',commit,'-m','audit: record downloaded PDF hash verification and inherited CI hash failure')
    assert all(p.startswith(OUT.relative_to(ROOT).as_posix()+'/') for p in git('diff-tree','--no-commit-id','--name-only','-r',new).splitlines())
    git('update-ref','refs/heads/'+branch,new,commit);print(git('-c','http.postBuffer=268435456','-c','http.version=HTTP/1.1','push','origin','refs/heads/'+branch+':refs/heads/'+branch),flush=True)
    assert git('ls-remote','origin','refs/heads/'+branch).split()[0]==new
    v['implementation_commit']=commit;v['commit']=new;v['pdf_download']='https://github.com/chenyifan030206-png/hea_v7/raw/'+new+'/manuscript/latex/main_elsevier.pdf';out('PUBLICATION_RESULT.json',json.dumps(v,indent=2))
    msg=f'''Delivery verified: actual formal PDF20 pages/58 references; downloaded LFS SHA256 `{v['pdf_sha256']}` matches local. Implementation `{commit}`, audit-only follow-up `{new}`. Figure4/5/6 physical11/12/13; all20 pages inspected. Actual compile succeeds; zero fatal/undefined-citation/reference/duplicate-label/missing-character/overfull-hbox.18 underfullhbox and two inherited overfullvbox remain.

CI implementation run FAILED: https://github.com/chenyifan030206-png/hea_v7/actions/runs/41458260753 . Historical20261029 whole-Results hash assertion, not LaTeX failure. Actual log and PDF verification committed in audit. No historical hash or workflow bypass.

Author decision remains required for phase macro .752 omitting unknown phase (nine-label .71349), eight prevalence conflicts and Fig5 protocol-layer mixing. Approved numbers/images retained, not scientifically cleared.11 inherited out-of-scope descending citation groups recorded. Local/parent protected S4.1 phrase and four image/caption differences explicitly documented; remote non4.2 content not overwritten. No remote rebuild equivalence claimed. PR stays Draft/unmerged.
'''
    h.gh('/issues/'+str(v['number'])+'/comments',method='POST',json={'body':msg});print(json.dumps(v),flush=True)
if __name__=='__main__':run()
