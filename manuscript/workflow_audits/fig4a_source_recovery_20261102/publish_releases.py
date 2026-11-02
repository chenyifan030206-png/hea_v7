"""Publish only six explicitly requested frozen releases to a private draft branch."""
from pathlib import Path
import base64, csv, hashlib, json, os, subprocess, sys
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'manuscript/workflow_audits/ch1_3_citation_local_final_20261029'))
from task import h, git, G

BASE = 'codex/s41-local-final-build-20261102'
PIN = '9322ecd4e48ff7610a31c00cb97084df5d35b415'
BRANCH = 'codex/fig4a-release-sources-20261102'

def run():
    assert h.gh('')['private'], 'Do not publish research data to a public repository.'
    assert h.gh('/branches/' + BASE)['commit']['sha'] == PIN, 'Base branch moved; recheck provenance.'
    assert not git('ls-remote', 'origin', 'refs/heads/' + BRANCH), 'Never overwrite an existing branch.'
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT).decode().strip()
    index = hashlib.sha256(subprocess.check_output(['git', 'ls-files', '--stage', '-z'], cwd=ROOT)).hexdigest()
    with (OUT / 'DATA_RELEASE_PROVENANCE.csv').open(encoding='utf-8-sig', newline='') as f:
        releases = list(csv.DictReader(f))
    assert len(releases) == 6
    git('fetch', '--depth=1', '--filter=blob:none', 'origin', 'refs/heads/' + BASE + ':refs/remotes/origin/' + BASE)
    tree = h.gh('/git/trees/' + PIN, params={'recursive': '1'})
    assert not tree.get('truncated')
    existing = {r['path']: r for r in tree['tree']}
    logpath = 'manuscript/PROJECT_HANDOFF_LOG.md'
    oldlog = base64.b64decode(h.gh('/contents/' + logpath, params={'ref': PIN})['content']).decode('utf-8')
    line = next(s for s in (ROOT / logpath).read_text(encoding='utf-8').splitlines()
                if s.startswith('- 2026-11-02: Located the six frozen Figure4a task releases'))
    marker = '## 14. Recent action log'
    assert marker in oldlog and line not in oldlog
    files = {logpath: oldlog.replace(marker, marker + '\n\n' + line, 1).encode('utf-8')}
    for row in releases:
        rel = row['path']
        assert rel not in existing, 'Avoid overwriting an existing remote release: ' + rel
        data = (ROOT / rel).read_bytes()
        assert hashlib.sha256(data).hexdigest() == row['sha256']
        files[rel] = data
    for p in OUT.rglob('*'):
        if not p.is_file() or '__pycache__' in p.parts or p.name.startswith('PUBLICATION_'):
            continue
        files[p.relative_to(ROOT).as_posix()] = p.read_bytes()
    env = os.environ.copy()
    env['GIT_INDEX_FILE'] = str(G / 'fig4a-release-controlled-index')
    git('read-tree', PIN, env=env)
    for rel, data in sorted(files.items()):
        oid = git('hash-object', '-w', '--stdin', data=data)
        git('update-index', '--add', '--cacheinfo', '100644,' + oid + ',' + rel, env=env)
    tree_id = git('write-tree', '--missing-ok', env=env)
    commit = git('commit-tree', tree_id, '-p', PIN, '-m', 'data: provide frozen task releases for Fig.4a repair')
    changed = git('diff-tree', '--no-commit-id', '--name-only', '-r', commit).splitlines()
    assert all(p.startswith('manuscript/workflow_audits/fig4a_source_recovery_20261102/')
               or p in [r['path'] for r in releases] or p == logpath for p in changed)
    git('branch', BRANCH, commit)
    git('push', 'origin', 'refs/heads/' + BRANCH + ':refs/heads/' + BRANCH)
    assert git('ls-remote', 'origin', 'refs/heads/' + BRANCH).split()[0] == commit
    body = '''## Fig.4a source data

Provide the six existing frozen task CSV releases at `data/releases/` so the corrected Fig.4a script can access real task records. All six files match the SHA256 values captured by the 2026-10-28 Fig.4a audit. The source provenance table records row counts and undefined-ratio denominators.

The previous workspace lacked these files because `data/` is ignored; this private branch includes only the six explicitly requested CSVs. The original local files, scientific manuscript, models, rankings, figures and experimental records are unchanged.

The legacy v4 figure script still loses cross-task membership during global deduplication and filters out entire rows with undefined ratios. The data upload does not silently claim that the script or formal figure is repaired. Use a separately reviewed corrected script; no figure is generated or promoted in this PR.

Based on `codex/s41-local-final-build-20261102` at `9322ecd4e48ff7610a31c00cb97084df5d35b415`. Keep Draft and unmerged. The existing unrelated historical Results-file hash CI issue is inherited from the parent.
'''
    pr = h.gh('/pulls', method='POST', json={'title': 'Provide verified frozen task releases for Fig.4a redraw',
            'head': BRANCH, 'base': BASE, 'body': body, 'draft': True})
    result = dict(commit=commit, parent=PIN, branch=BRANCH, pull_request=pr['html_url'],
                  number=pr['number'], draft=pr['draft'], merged=pr['merged'], files=len(changed),
                  original_head_unchanged=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip()==head,
                  original_index_unchanged=hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==index)
    assert result['original_head_unchanged'] and result['original_index_unchanged']
    (OUT / 'PUBLICATION_RESULT.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result), flush=True)

if __name__ == '__main__':
    run()
