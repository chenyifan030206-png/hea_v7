"""Read-only comparison of local formal dependencies to the reviewed parent."""
from task41 import *
from PIL import Image

def run():
    tree={r['path']:r for r in h.gh('/git/trees/'+PIN,params={'recursive':'1'})['tree']};rows=[]
    active,missing=deps();assert not missing
    for p in sorted(active):
        path=p.relative_to(ROOT).as_posix();r=tree.get(path);data=p.read_bytes();oid=hashlib.sha1(('blob '+str(len(data))+'\0').encode()+data).hexdigest()
        status='EXACT_BYTES';note='Parent already has same formal dependency';remote_sha='';remote_size=''
        if r is None:status='PARENT_MISSING';note='Not silently uploaded outside authorized scope'
        elif oid!=r['sha']:
            v=h.gh('/git/blobs/'+r['sha']);remote=base64.b64decode(v['content']);remote_sha=hashlib.sha256(remote).hexdigest();remote_size=len(remote)
            if p.suffix in ['.tex','.bib'] and data.decode('utf-8').replace('\r\n','\n')==remote.decode('utf-8').replace('\r\n','\n'):
                status='TEXT_IDENTICAL_LINE_ENDINGS_ONLY';note='No remote scientific-source edit required; local CRLF/mixed baseline preserved'
            else:
                status='PRE_EXISTING_LOCAL_REMOTE_DIFFERENCE';note='Local file was protected unchanged this task; do not replace local source with parent, or silently change protected remote figure'
                if p.suffix=='.png':
                    q=CACHE/('PARENT_'+p.parent.name+'_'+p.name);q.write_bytes(remote)
                    with Image.open(p) as a,Image.open(q) as b:note+='; local pixels='+str(a.size)+'; parent pixels='+str(b.size)
        rows.append(dict(path=path,status=status,local_sha256=hashlib.sha256(data).hexdigest(),local_bytes=len(data),parent_commit=PIN,parent_git_blob=r['sha'] if r else '',parent_sha256=remote_sha,parent_bytes=remote_size,decision=note))
        table('LOCAL_REMOTE_DEPENDENCY_ALIGNMENT.csv',rows);print(path,status,flush=True)
    assert not any(r['status']=='PARENT_MISSING' for r in rows)
    out('REMOTE_SCOPE_LIMITATION.md','''# Parent versus actual local formal dependencies

The actual new PDF was compiled from the protected local formal source, not from an old GitHub snapshot. The reviewed parent already contains the same normalized section text/main/BibTeX, including the completed three citation swaps/two short phrases and two BibTeX additions. These are not applied twice on GitHub. Local line endings are preserved; no unrelated newline-only source churn is introduced in the child PR.

Read-only dependency comparison found **pre-existing local/parent differences in Fig1, Fig2 and Fig7 PNG files and the Fig1 wrapper**, as registered in LOCAL_REMOTE_DEPENDENCY_ALIGNMENT.csv (exact hash, dimensions and parent commit). These files were present with their current local hashes at intake and remain unchanged. This task neither redraws nor replaces them, and it does not upload replacements over protected remote figure paths. The local Fig1 caption uses the current four-alloy A-D completed-methods route; the older parent caption still mentions TEM/EPMA/indentation-crack assessment. It was NOT copied back into local formal science. See the unapplied pre-existing dependency diff.

Consequently the uploaded PDF is the genuinely built local formal artifact, but the parent GitHub checkout's three images and Fig1 caption do not exactly reproduce that PDF. Do not claim a byte-identical remote-source build. This is an explicit pre-existing synchronization limitation, outside the allowed4.1/BibTeX scope. Figure4/5/6 data and images match the parent exactly; all local figure and wrapper hashes are unchanged. A separate author-authorized figure/caption synchronization would be required to close the four-path gap. No older GitHub image/caption was copied into the manuscript.
''')
if __name__=='__main__':run()
