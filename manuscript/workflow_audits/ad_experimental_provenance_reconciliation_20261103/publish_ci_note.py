"""Attach honest inherited-CI triage without changing its policy or manuscript."""
from reconcile_core import *
from publish_registration import protected,write_commit,push

def run():
    result=json.loads((OUT/'PUBLICATION_RESULT.json').read_text());parent=result['commit'];pr=h.gh('/pulls/'+str(result['number']));assert pr['head']['sha']==parent and pr['draft'] and not pr['merged'];protected()
    for name,text in {
        'README.md':'\n## Actual inherited CI warning\n\nThe existing literature-integrationCI failed at its historical expected hash for04_results_discussion.tex. CI_INHERITED_PROTECTED_HASH_COMPARISON.csv proves pinnedPR31 already differs from that old expectation, while current remote blob equals pinnedPR31 exactly. No manuscript/workflow/hash policy modified to suppress the failure. Actual joblog, status and first-error triage supplied. Local task-specific provenance/pixel/hash checks pass; inheritedCI must not be reported as green.\n',
        'AUTHOR_REVIEW_SUMMARY_ZH.md':'\n## CI实况\n\nGitHub旧文献检查未通过，首条错误为04_results_discussion.tex历史保护哈希不符。已通过远端实际blob和规范化SHA256证明该差异在PR31基准已存在，本次该文件没有变化。保存完整日志和对比表，不修改正文、工作流或保护期望来压绿CI。此问题与当前原件对账、像素一致性和1494文件保护检查分别报告。\n',
        'TASK_HANDOFF.md':'\nInheritedCI: old chapter1-3 expected hash for04 already stale at pinnedPR31; current remote04 unchanged. Failure/log/hash comparison registered, not bypassed or silently fixed. Task-specific protection checks pass; do not claim inheritedCI pass.\n'
    }.items():
        p=OUT/name;s=p.read_text(encoding='utf-8');out(name,s+text)
    log=(OUT/'CI_JOB_LOG.txt').read_text(encoding='utf-8');assert not re.search(r'(?:github_pat_|gh[pousr]_)[A-Za-z0-9_]{20,}',log),'Do not publish a credential'
    rows=readcsv(OUT/'PENDING_DECISION_LEDGER.csv');rows.append(dict(id='G08',subject='Inherited literature CI expected hash',status='OPEN_OUTSIDE_SCOPE',evidence='Old normalized hash differs already at pinnedPR31; current04blob unchanged',decision_needed='Separately review historical CI baseline policy; no source/hash assertion weakening in this task',blocked_claim='InheritedCI passes',new_experiment_requested='NO'));table('PENDING_DECISION_LEDGER.csv',rows)
    files={}
    for p in sorted(OUT.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts or p.name.startswith('PUBLICATION_') or p.name in ['FILES_PUBLISHED.csv','AUDIT_FINAL_FILE_MANIFEST.csv']:continue
        files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    table('AUDIT_FINAL_FILE_MANIFEST.csv',[dict(path=p,bytes=len(v),sha256=hashlib.sha256(v).hexdigest()) for p,v in files.items()]);p=OUT/'AUDIT_FINAL_FILE_MANIFEST.csv';files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    commit=write_commit(parent,files,'audit: record inherited citation-CI baseline mismatch without changing protected source')
    changed=git('-c','core.quotepath=false','diff-tree','--no-commit-id','--name-only','-r',commit).splitlines();assert all(p.startswith(OUT.relative_to(ROOT).as_posix()+'/') for p in changed)
    push(commit,parent);protected()
    tree=h.gh('/git/trees/'+commit,params={'recursive':'1'});assert not tree.get('truncated');by={r['path']:r for r in tree['tree'] if r['type']=='blob'}
    assert all(by[p]['sha']==blobid(data) for p,data in files.items());old={r['path']:r for r in json.loads((OUT/'PINNED_GIT_TREE.json').read_text())['tree'] if r['type']=='blob'};assert all(by[p]['sha']==r['sha'] for p,r in old.items());assert sum(p.startswith(PREFIX) for p in by)==356
    h.gh('/pulls/'+str(result['number']),method='PATCH',json={'body':pr['body']+'\n\n## Actual CI warning, not hidden\nInherited literature-integration job fails its historical expected hash for04_results_discussion.tex. PinnedPR31 normalized hash already differs from that old expectation; current remote04blob is exactly pinnedPR31. Full real joblog/first error/hash comparison supplied. No manuscript/workflow/protection expectation changed to force a green status. Task-local1494hash/pixel/raw-sync checks pass separately. This CI policy issue remains an explicit out-of-scope gate.\n'})
    result.update(commit=commit,previous_commit=parent,ci_status='Inherited old protected-hash check failed; current rerun may still be pending; see CI_STATUS.csv and comparison')
    out('PUBLICATION_RESULT.json',json.dumps(result,indent=2));print(json.dumps(result),flush=True)

if __name__=='__main__':run()
