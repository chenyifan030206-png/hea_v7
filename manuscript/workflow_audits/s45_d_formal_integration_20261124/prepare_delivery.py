"""Prepare a scoped stacked review without staging or switching the author worktree."""
import csv
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from integrate import git, out, root, latex, sha

BASE = '4d605e858e0e81e57bc406e8afdda0ec5ca72744'
PREFIX = 'manuscript/latex/'
TEX = PREFIX + 'sections/04_results_discussion.tex'
BIB = PREFIX + 'bib/references.bib'
FIG = PREFIX + 'figures/sem/D/Dcombo.png'
PDF = PREFIX + 'main_elsevier.pdf'
LOG = 'manuscript/PROJECT_HANDOFF_LOG.md'
INTAKE = 'manuscript/workflow_audits/s45_d_formal_intake_20261124/README.md'
BASE_BRANCH = 'codex/s45-d-local-source-baseline-20261124'
HEAD_BRANCH = 'codex/s45-d-formal-integration-20261124'


def prepare(backup):
    assert git('rev-parse', 'origin/master').decode().strip() == BASE
    index = Path(git('rev-parse', '--git-path', 'index').decode().strip())
    if not index.is_absolute():
        index = root / index
    index_sha = sha(index)
    for rel in (TEX, BIB):
        assert (root / rel).read_bytes().startswith((backup / Path(rel).name).read_bytes())
    with (out / 'PROTECTED_BEFORE.csv').open(encoding='utf-8') as file:
        rows = list(csv.DictReader(file))
    with (out / 'PROTECTED_HASH_CHECK.csv').open('w', encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['path', 'sha256_before', 'sha256_after'])
        writer.writeheader()
        for row in rows:
            now = sha(root / row['path'])
            assert now == row['sha256'], row['path']
            writer.writerow(dict(path=row['path'], sha256_before=row['sha256'], sha256_after=now))
    for name in ('main_elsevier.log', 'main_elsevier.blg'):
        shutil.copyfile(latex / name, out / name)
    inputs = {PREFIX + 'main_elsevier.tex', BIB, LOG, INTAKE}
    for line in (latex / 'main_elsevier.fls').read_text(encoding='utf-8', errors='replace').splitlines():
        if line.startswith('INPUT ./') and Path(line).suffix in ('.tex', '.sty', '.cls', '.bst', '.png', '.jpg', '.pdf'):
            inputs.add(PREFIX + line.removeprefix('INPUT ./'))
    inputs.remove(FIG)
    assert TEX in inputs and all('/exp/' not in p for p in inputs)
    with tempfile.TemporaryDirectory(prefix='hea-d-git-index-') as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / 'index'))
        def run(*args):
            return subprocess.check_output(['git', *args], cwd=root, env=env).decode('utf-8').strip()
        def fetch_hash(rel, path):
            return run('hash-object', '-w', '--path='+rel, str(path))
        def stage(rel, path):
            oid = fetch_hash(rel, path)
            run('update-index', '--add', '--cacheinfo', '100644', oid, rel)
        run('read-tree', BASE)
        # Capture only active dependencies (no experiment, model, draft, or unrelated dirty working files).
        for rel in sorted(inputs):
            src = backup / Path(rel).name if rel in (TEX, BIB, LOG, INTAKE) else root / rel
            stage(rel, src)
        tree = run('write-tree', '--missing-ok')
        left = run('commit-tree', tree, '-p', BASE, '-m', 'review baseline: isolate existing active HEA manuscript inputs before Alloy D')
        baseline_paths = run('diff-tree', '--no-commit-id', '--name-only', '-r', BASE, left).splitlines()
        assert set(baseline_paths) <= inputs
        (out / 'COMPARISON_BASELINE_FILES.txt').write_text('\n'.join(baseline_paths)+'\n', encoding='utf-8')
        audit_paths = {p.relative_to(root).as_posix() for p in out.iterdir() if p.is_file() and p.name != 'PUBLICATION.json'}
        allowed = {TEX, BIB, FIG, PDF, LOG, INTAKE} | audit_paths
        for rel in sorted(allowed):
            stage(rel, root / rel)
        tree = run('write-tree', '--missing-ok')
        right = run('commit-tree', tree, '-p', left, '-m', 'manuscript: integrate author-approved Alloy D discussion and Fig. 10')
        review_paths = run('diff-tree', '--no-commit-id', '--name-only', '-r', left, right).splitlines()
        assert set(review_paths) == allowed
        assert sha(index) == index_sha
        for branch, new in ((BASE_BRANCH, left), (HEAD_BRANCH, right)):
            run('update-ref', 'refs/heads/'+branch, new, '0'*40)
        print(json.dumps(dict(base_commit=left, review_commit=right, baseline_files=baseline_paths, review_files=review_paths), indent=2))


if __name__ == '__main__':
    import sys
    prepare(Path(sys.argv[1]))
