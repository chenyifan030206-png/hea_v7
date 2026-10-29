"""Offline CI checks. Passing these checks does not certify scientific evidence."""
from pathlib import Path
import re,json,hashlib,sys,collections
ROOT=Path(__file__).resolve().parents[3];A=Path(__file__).resolve().parent;L=ROOT/'manuscript/latex'
def check():
    expected=json.loads((A/'EXPECTED_PROTECTED_SCOPE.json').read_text(encoding='utf-8'))
    for r in expected['files']:
        data=(ROOT/r['path']).read_bytes().replace(b'\r\n',b'\n')
        assert hashlib.sha256(data).hexdigest()==r['sha256'],r['path']
    b=(L/'sections/03_materials_methods.tex').read_bytes();start=expected['methods_tail_start'].encode()
    assert hashlib.sha256(b[b.index(start):]).hexdigest()==expected['methods_tail_sha256']
    bib=(L/'bib/references.bib').read_text(encoding='utf-8-sig');keys=re.findall(r'@\w+\s*\{\s*([^,]+),',bib)
    assert len(keys)==len(set(keys)),'duplicate BibTeX keys'
    dois=re.findall(r'\bdoi\s*=\s*\{([^}]+)\}',bib,re.I);assert len(dois)==len(set(x.lower() for x in dois)),'duplicate DOI entries'
    visited=set();uses=[]
    def walk(p):
        if p in visited:return
        visited.add(p);s=re.sub(r'(?<!\\)%[^\n]*','',p.read_text(encoding='utf-8-sig'))
        for m in re.finditer(r'\\(?:input|include|includegraphics)\s*(?:\[[^]]*\])?\s*\{([^}]+)\}|\\cite\w*\*?(?:\[[^]]*\])*\{([^}]+)\}',s):
            if m[2]:uses.extend(k.strip() for k in m[2].split(','));continue
            rel=m[1];target=L/rel
            if '\\' in rel:continue
            candidates=[target]+[Path(str(target)+e) for e in ['.tex','.pdf','.png','.jpg','.jpeg']]
            q=next((x for x in candidates if x.is_file()),None);assert q is not None,'missing LaTeX dependency '+rel
            if q.suffix=='.tex':walk(q)
    walk(L/'main_elsevier.tex')
    assert not (set(uses)-set(keys)),sorted(set(uses)-set(keys))
    order={};groups=0
    for rel in ['01_introduction.tex','02_collaborative_screening_framework.tex','03_materials_methods.tex']:
        s=(L/'sections'/rel).read_text(encoding='utf-8-sig')
        assert not re.search(r'^(<<<<<<<|=======|>>>>>>>)',s,re.M)
        for m in re.finditer(r'\\cite\w*\{([^}]+)\}',s):
            ns=[]
            for k in m[1].split(','):
                order.setdefault(k,len(order)+1);ns.append(order[k])
            assert ns==sorted(ns),(rel,ns)
            groups+=1
    print(json.dumps({'active_tex_files':len(visited),'all_unique_citation_keys':len(set(uses)),'ch1_3_unique_keys':len(order),'ch1_3_groups':groups,'protected_checks':'PASS','missing_citations':0,'duplicate_doi':0}))
if __name__=='__main__':check()
