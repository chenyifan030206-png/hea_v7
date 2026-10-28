"""Apply scoped changes independently to the clean original-repository baseline."""
import s41_task as t
import re,shutil,subprocess,difflib,json
T=t.api.T
assert subprocess.check_output(['git','branch','--show-current'],cwd=T,text=True).strip()=='codex/s41-final-integration-20261028'
base=subprocess.check_output(['git','rev-parse','HEAD'],cwd=T,text=True).strip();assert base=='17ec2eef80a209b430c0e2909d0ed045953dc238'
def backup(rel):
    p=T/rel;dst=t.A/'.local_backups/remote'/rel;dst.parent.mkdir(parents=True,exist_ok=True)
    if not dst.exists():shutil.copy2(p,dst)
    return dst.read_bytes()
rel='manuscript/latex/sections/04_results_discussion.tex';old=backup(rel);i=old.index(t.START);j=old.index(t.END)
author=(t.A/'handoff_package/AUTHOR_APPROVED_SECTION_4_1.tex').read_bytes();new=old[:i]+author.rstrip()+b'\n\n'+old[j:];(T/rel).write_bytes(new)
assert old[:i]==new[:i] and old[j:]==new[new.index(t.END):]
rel='manuscript/latex/bib/references.bib';bibold=backup(rel);s=bibold.decode('utf-8-sig').replace('\r\n','\n');formal=(t.L/'bib/references.bib').read_text(encoding='utf-8-sig')
# Keep unrelated historical entries untouched. Synchronize only the seven checked entries.
for key in t.KEYS:
    pattern=r'@article\{'+re.escape(key)+r',.*?\n\}'
    replacement=re.search(pattern,formal,re.S);assert replacement
    assert len(re.findall(pattern,s,re.S))==1
    s=re.sub(pattern,lambda m:replacement[0],s,count=1,flags=re.S)
before_cleanup=s
markers=re.findall(r'(?m)^(?:<<<<<<<[^\n]*|=======|>>>>>>>[^\n]*)\n?',s)
assert len(markers)==3 and '<<<<<<< HEAD\n=======\n' in s
s=re.sub(r'(?m)^(?:<<<<<<<[^\n]*|=======|>>>>>>>[^\n]*)\n?','',s)
(T/rel).write_text(s,encoding='utf-8',newline='\n')
t.write('REMOTE_BIB_METADATA_DIFF.patch',''.join(difflib.unified_diff(bibold.decode('utf-8-sig').replace('\r\n','\n').splitlines(True),before_cleanup.splitlines(True),fromfile='baseline/references.bib',tofile='checked_metadata/references.bib')))
t.write('REMOTE_BIB_HISTORICAL_MARKER_CLEANUP.diff',''.join(difflib.unified_diff(before_cleanup.splitlines(True),s.splitlines(True),fromfile='before_marker_cleanup',tofile='after_marker_cleanup')))
prev=t.A.parent/'s35_table4_single_column_20261028/remote_build';dest=t.A/'remote_build';dest.mkdir(exist_ok=True)
paths=set()
for line in (prev/'main_elsevier.fls').read_text(encoding='utf-8').splitlines():
    if not line.startswith('INPUT '):continue
    p=t.Path(line[6:])
    if p.is_absolute():continue
    if (prev/p).is_file() and p.suffix.lower() in ['.tex','.sty','.bib','.png','.pdf','.jpg','.jpeg','.eps','.bst','.cls'] and not str(p).startswith('main_elsevier.'):
        paths.add(p.as_posix())
paths.update(['main_elsevier.tex','bib/references.bib'])
manifest=[]
for rel in sorted(paths):
    src=prev/rel
    if rel in ['sections/04_results_discussion.tex','bib/references.bib']:src=T/'manuscript/latex'/rel
    dst=dest/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
    # Verify every dependency is identical to the version being proposed.
    blob=subprocess.run(['git','show','HEAD:manuscript/latex/'+rel],cwd=T,capture_output=True)
    if blob.returncode==0 and rel not in ['sections/04_results_discussion.tex','bib/references.bib']:
        if blob.stdout.startswith(b'version https://git-lfs.github.com/spec/v1'):
            oid=re.search(rb'oid sha256:([0-9a-f]{64})',blob.stdout)[1].decode();assert oid==t.sha(dst),rel
        elif dst.suffix in ['.tex','.sty','.bib','.bst','.cls']:
            assert blob.stdout.replace(b'\r\n',b'\n')==dst.read_bytes().replace(b'\r\n',b'\n'),rel
        else:assert t.hashlib.sha256(blob.stdout).hexdigest()==t.sha(dst),rel
    manifest.append({'path':rel,'sha256':t.sha(dst),'verified_against':'scoped changed file' if rel in ['sections/04_results_discussion.tex','bib/references.bib'] else 'exact prior accepted Git blob'})
t.table('REMOTE_BUILD_DEPENDENCIES.csv',manifest)
t.js('TRANSPORT_SCOPE.json',{'base':base,'branch':'codex/s41-final-integration-20261028','remote_other_section_bytes_preserved':True,'unrelated_remote_bibliography_entries_preserved':True,'historical_marker_lines_removed':3,'dependencies':len(manifest),'formal_wholesale_copy':False})
print('Scoped transport patch and exact-PR build dependencies prepared:',len(manifest))
