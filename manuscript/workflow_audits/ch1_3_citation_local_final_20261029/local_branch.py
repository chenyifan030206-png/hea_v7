"""Register the published branch in the original repo without checkout/index edits."""
from task import *
from urllib.parse import urlparse
def call(*args):return subprocess.run(['git',*args],cwd=ROOT,capture_output=True)
def run():
    pub=json.loads((A/'PUBLICATION_RESULT.json').read_text());branch=pub['branch']
    remote=call('remote','get-url','origin').stdout.decode().strip();u=urlparse(remote)
    assert u.hostname=='github.com' and not u.username and u.path.rstrip('/') in ['/chenyifan030206-png/hea_v7','/chenyifan030206-png/hea_v7.git'],'Unexpected origin; do not fetch/stage elsewhere'
    head=call('rev-parse','HEAD').stdout;index=hashlib.sha256(call('ls-files','--stage','-z').stdout).hexdigest()
    exists=call('show-ref','--verify','--quiet','refs/heads/'+branch).returncode==0
    if not exists or call('rev-parse','refs/heads/'+branch).stdout.decode().strip()!=pub['commit']:
        r=call('fetch','--filter=blob:none','origin','refs/heads/'+branch+':refs/heads/'+branch)
        if r.returncode:raise RuntimeError('Controlled non-force branch fetch failed: '+r.stderr.decode(errors='replace')[-1200:])
    assert call('rev-parse','refs/heads/'+branch).stdout.decode().strip()==pub['commit']
    assert call('rev-parse','HEAD').stdout==head
    assert hashlib.sha256(call('ls-files','--stage','-z').stdout).hexdigest()==index
    result={'branch':branch,'commit':pub['commit'],'registered_in_original_local_repo':True,'head_unchanged':True,'logical_index_unchanged':True,'checkout_performed':False}
    (A/'PUBLICATION_LOCAL_BRANCH_CHECK.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result))
if __name__=='__main__':run()
