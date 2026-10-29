"""Citation-key normalization and provenance reporting, without touching protected science."""
from acquire import *
import bibtexparser,difflib,html
L=ROOT/'manuscript/latex';BACK=A/'.local_backups/manuscript/latex'
FILES=['sections/01_introduction.tex','sections/02_collaborative_screening_framework.tex','sections/03_materials_methods.tex']
def text(p):return p.read_text(encoding='utf-8-sig')
def cited(t):return list(re.finditer(r'\\cite\w*\*?(?:\[[^]]*\])*\{([^}]+)\}',t))
def normalize():
    # Mechanical canonical-key redirection and per-group sorting; no bibliography-order edits.
    order={}
    for rel in FILES:
        p=L/rel;s=text(p).replace('Schultz2025ApplicabilityDomain','Schultz2025_ApplicabilityDomain')
        if rel.endswith('01_introduction.tex'):
            s=s.replace('Fe、Co、Ni、Cr 参与构成主要固溶体','Fe、Co、Ni 和 Cr 参与构成主要固溶体')
        def group(m):
            ks=[k.strip() for k in m[1].split(',')]
            for k in ks:
                if k not in order:order[k]=len(order)+1
            return m[0].replace(m[1],','.join(sorted(ks,key=order.get)))
        out=re.sub(r'\\cite\w*\*?(?:\[[^]]*\])*\{([^}]+)\}',group,s)
        if out!=text(p):
            original=p.read_bytes();newline='\r\n' if b'\r\n' in original else '\n'
            p.write_bytes(out.replace('\r\n','\n').replace('\n',newline).encode('utf-8'))
    table('STATIC_FIRST_USE_AFTER.csv',[{'key':k,'predicted_number':v} for k,v in order.items()])
    before=text(BACK/'sections/03_materials_methods.tex');after=text(L/'sections/03_materials_methods.tex')
    tail='\\subsection{Candidate prioritization and validation-composition selection}'
    assert before[before.index(tail):]==after[after.index(tail):],'S3.4/3.5 changed'
    # Protected subsection byte comparison, independently of text normalization.
    b=(BACK/'sections/03_materials_methods.tex').read_bytes();a=(L/'sections/03_materials_methods.tex').read_bytes();m=tail.encode()
    assert b[b.index(m):]==a[a.index(m):]
    diff=''
    for rel in FILES+['bib/references.bib']:
        diff+=''.join(difflib.unified_diff(text(BACK/rel).splitlines(True),text(L/rel).splitlines(True),fromfile='before/'+rel,tofile='after/'+rel))
    (A/'FORMAL_SOURCE_DIFF.patch').write_text(diff,encoding='utf-8')
    old={e['ID']:e for e in bibtexparser.loads(text(BACK/'bib/references.bib')).entries}
    new={e['ID']:e for e in bibtexparser.loads(text(L/'bib/references.bib')).entries}
    changes=[]
    for k in sorted(old.keys()|new.keys()):
        if old.get(k)!=new.get(k):changes.append({'key':k,'action':'ADD' if k not in old else 'QUARANTINE_UNUSED_DOI_MISMATCH' if k not in new else 'REPAIR','before':json.dumps(old.get(k),ensure_ascii=False),'after':json.dumps(new.get(k),ensure_ascii=False),'verification':'Crossref identity cache + primary PDF where available; see BIB_IDENTITY_ALL_ENTRIES.csv'})
    table('BIBTEX_CHANGELOG.csv',changes)
    writer=bibtexparser.bwriter.BibTexWriter();db=bibtexparser.bibdatabase.BibDatabase()
    db.entries=[e for k,e in old.items() if k not in new]
    (A/'QUARANTINED_UNUSED_ENTRIES.bib').write_text(bibtexparser.dumps(db,writer),encoding='utf-8')
    db.entries=[e for k,e in new.items() if k not in old]
    (A/'BIB_PROPOSALS.bib').write_text(bibtexparser.dumps(db,writer),encoding='utf-8')
    print('new Bib entries',len(db.entries),'quarantined',len(old.keys()-new.keys()))
if __name__=='__main__':normalize()
