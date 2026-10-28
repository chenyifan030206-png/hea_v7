"""Assemble exact PR sources/dependencies for verification, never author science here."""
import s34_task as t
import subprocess,re,hashlib,shutil,json
from pathlib import Path

def gitbytes(path):return subprocess.check_output(['git','show',t.BASE+':'+path],cwd=t.T)
def run():
    out=t.A/'remote_build';out.mkdir(exist_ok=True)
    lines=subprocess.check_output(['git','-c','core.quotepath=false','ls-tree','-r','--format=%(objectname) %(path)',t.BASE,'manuscript/latex'],cwd=t.T,text=True,encoding='utf-8')
    blobs=dict(line.split(' ',1)[::-1] for line in lines.splitlines());records=[];loaded={}
    def materialize(rel):
        path='manuscript/latex/'+rel
        if rel in loaded:return loaded[rel]
        formal=t.L/rel;dest=out/rel;dest.parent.mkdir(parents=True,exist_ok=True)
        if rel in ['sections/03_materials_methods.tex','bib/references.bib']:
            data=(t.T/path).read_bytes();origin='scoped PR patch'
        else:
            assert path in blobs,'Missing original-repository dependency: '+path
            data=None
            if formal.exists():
                raw=formal.read_bytes()
                if hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==blobs[path]:data=raw
            if data is None:data=gitbytes(path);origin='exact remote Git blob'
            else:origin='formal asset verified equal to remote Git blob'
            if data.startswith(b'version https://git-lfs.github.com/spec/v1'):
                fields=dict(x.split(' ',1) for x in data.decode().splitlines() if ' ' in x)
                assert formal.exists() and 'sha256:'+t.sha(formal)==fields['oid'],'Required LFS object needs authorized hydration: '+path
                data=formal.read_bytes();origin='formal asset verified against remote LFS SHA256'
        dest.write_bytes(data);records.append({'path':path,'source':origin,'remote_base':t.BASE,'sha256':t.sha(dest),'bytes':len(data)})
        loaded[rel]=data;return data
    active={}
    def readtex(rel):
        if rel in active:return
        data=materialize(rel);s=data.decode('utf-8-sig');active[rel]=s
        clean=re.sub(r'(?<!\\)%[^\n]*','',s)
        for target in re.findall(r'\\(?:input|include)\{([^}]+)\}',clean):readtex(target if target.endswith('.tex') else target+'.tex')
    readtex('main_elsevier.tex');materialize('bib/references.bib')
    macros={}
    for s in active.values():
        macros.update(re.findall(r'\\newcommand\{\\(\w+)\}\{([^{}]+)\}',s))
    for rel,s in active.items():
        for path in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}',re.sub(r'(?<!\\)%[^\n]*','',s)):
            for name,value in macros.items():path=path.replace('\\'+name,value)
            choices=[path] if Path(path).suffix else [path+ext for ext in ['.pdf','.png','.jpg','.jpeg']]
            found=next((p for p in choices if 'manuscript/latex/'+p in blobs),None)
            assert found,('Unresolved active graphic',rel,path)
            materialize(found)
    t.table('PR_BUILD_DEPENDENCIES.csv',records)
    print('Exact PR verification assembly:',len(active),'active TeX;',len(records),'files. No other remote source edits.')
if __name__=='__main__':run()
