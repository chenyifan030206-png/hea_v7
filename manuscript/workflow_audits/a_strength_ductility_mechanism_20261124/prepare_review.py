"""Commit the dossier and one log entry without using the author's index."""
import os
import subprocess
import tempfile
from pathlib import Path

from collect import ROOT, OUT, relative

BRANCH = 'refs/heads/research/s45-a-strength-ductility-20261124'
LOG = 'manuscript/PROJECT_HANDOFF_LOG.md'

def prepare():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp)/'index'),
                   PYTHONDONTWRITEBYTECODE='1')
        def git(*args, data=None):
            return subprocess.check_output(['git', *args], cwd=ROOT, env=env, input=data)
        base = git('rev-parse','origin/master').decode().strip()
        git('read-tree',base)
        log = git('show',base+':'+LOG)
        marker = b'## 14. Recent action log'
        assert log.count(marker)==1
        note, = [row for row in (ROOT/LOG).read_bytes().splitlines()
                 if row.startswith(b'- 2026-11-24: Alloy A Section 4.5 research dossier')]
        changed=log.replace(marker,marker+b'\n\n'+note)
        oid=git('hash-object','-w','--stdin',data=changed).decode().strip()
        git('update-index','--add','--cacheinfo','100644',oid,LOG)
        files=sorted(relative(p) for p in OUT.iterdir() if p.is_file())
        git('add','-f','--',*files)
        expected=set(files)|{LOG}
        assert set(git('diff','--cached','--name-only',base).decode().splitlines())==expected
        git('diff','--cached','--check',base)
        tree=git('write-tree','--missing-ok').decode().strip()
        sha=git('commit-tree',tree,'-p',base,'-m','research: collect Alloy A strength-ductility evidence').decode().strip()
        git('update-ref',BRANCH,sha,'0'*40)
        print(sha)

if __name__=='__main__':
    prepare()
