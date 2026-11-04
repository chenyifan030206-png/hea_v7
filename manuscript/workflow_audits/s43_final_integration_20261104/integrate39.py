"""Exact approved source integration; technical normalization only."""
from core39 import *
import bibtexparser

def run():
    assert (OUT/'BASELINE.json').exists()
    original=(OUT/'intake/SECTION_4_3_AUTHOR_APPROVED_ZH.md').read_text(encoding='utf-8')
    text=original.split('\n\n',1)[1].strip().replace('\\~','~').replace('\\ref{fig}','\\ref{fig:shap_descriptor_attribution}')
    text=re.sub(r'(\\cite\{[^}]+)\uFF0C',lambda m:m.group(1)+',',text)
    text=re.sub(r'。~(\\cite\{[^}]+\})。',r'~\1。',text)
    text=text.replace('Ni×Al','Ni\\(\\times\\)Al')
    paras=text.split('\n\n');assert len(paras)==10
    # Preserve the existing figure input at the first logical task boundary.
    paras.insert(3,'\\input{figures/fig7/fig7}')
    normalized='\\subsection{SHAP-based descriptor attribution of task-wise surrogate responses}\n\\label{subsec:shap_descriptor_attribution}\n\n'+'\n\n'.join(paras)+'\n\n'
    old=backup_path(S4).read_bytes();pre,section,post=split_s43(old)
    newline='\r\n' if b'\r\n' in old else '\n';new=pre+normalized.replace('\n',newline).encode('utf-8')+post
    assert split_s43(new)[0]==pre and split_s43(new)[2]==post
    keys=list(dict.fromkeys(k for g in re.findall(r'\\cite\{([^}]+)\}',normalized) for k in g.split(',')));assert len(keys)==18
    bibold=backup_path(BIB).read_bytes();db=bibtexparser.loads(bibold.decode('utf-8'));by={r['ID']:r for r in db.entries}
    proposals=bibtexparser.loads((PRIOR/'BIBTEX_PROPOSALS_UNAPPLIED.bib').read_text(encoding='utf-8')).entries
    m=json.loads((CACHE/'Zhuang2025.crossref.json').read_bytes())['message']
    z=dict(ENTRYTYPE='article',ID='Zhuang2025_TiEnhancedCladding',author=' and '.join(a['family']+', '+a.get('given','') for a in m['author']),title='{'+m['title'][0]+'}',journal=m['container-title'][0],year='2025',volume=m['volume'],pages=m['page'],doi=m['DOI'])
    proposals.append(z);byproposal={r['ID']:r for r in proposals};dois={r.get('doi','').strip().lower():r['ID'] for r in db.entries if r.get('doi')}
    additions=[];keymap={};metadata=[]
    for k in keys:
        if k in by:keymap[k]=k;continue
        r=byproposal[k];d=r.get('doi','').lower()
        if d in dois:keymap[k]=dois[d];continue
        additions.append(r);keymap[k]=k;dois[d]=k
    for k,v in keymap.items():
        if k!=v:normalized=normalized.replace(k,v)
    # Append individual verified entries without rewriting/reordering the existing database.
    def emit(e):return '@'+e['ENTRYTYPE']+'{'+e['ID']+',\n'+',\n'.join('  '+k+' = {'+v+'}' for k,v in e.items() if k not in ['ENTRYTYPE','ID','url'])+'\n}\n'
    append='\n% Section 4.3 author-approved integration, Issue 39 (2026-11-04).\n\n'+'\n'.join(emit(e) for e in additions)
    bibnew=bibold+append.encode('utf-8')
    # Existing Toda author encoding is a verified metadata repair in an actually cited entry.
    toda=by.get('TodaCaraballo2015_SSH',{});a=toda.get('author','')
    if '铆' in a:
        corrected='Toda-Caraballo, Isaac and Rivera-D{\\\'i}az-del-Castillo, Pedro E. J.'
        s=bibnew.decode('utf-8');assert s.count(a)==1;s=s.replace(a,corrected);bibnew=s.encode('utf-8');metadata.append(dict(key='TodaCaraballo2015_SSH',field='author',before=a,after=corrected,source='Crossref DOI10.1016/j.actamat.2014.11.014 and Lancaster author record'))
    # Caption-only swap, independently checked against actual png and frozen mapping.
    wold=backup_path(WRAP).read_bytes();a=b'(c) YS-high, (d) UTS-high';b=b'(c) UTS-high, (d) YS-high';assert wold.count(a)==1;wnew=wold.replace(a,b)
    (ROOT/S4).write_bytes(pre+normalized.replace('\n',newline).encode('utf-8')+post)
    (ROOT/BIB).write_bytes(bibnew);(ROOT/WRAP).write_bytes(wnew)
    table('BIB_ADDITIONS.csv',[dict(key=e['ID'],doi=e.get('doi',''),title=e['title'],metadata_source='Crossref and publisher identity; prior PR38 records or fresh Zhuang lookup',support_grade='L2' if e['ID']==z['ID'] else 'See CITATION_CROSSWALK; metadata validity is separate from claim validity') for e in additions])
    if metadata:table('BIB_METADATA_REPAIRS.csv',metadata)
    table('AUTHOR_KEY_MAP.csv',[dict(author_key=k,actual_key=v) for k,v in keymap.items()])
    out('SECTION_4_3_TECHNICALLY_NORMALIZED.tex',normalized)
    diff=lambda a,b,n:''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=n+'.before',tofile=n+'.after'))
    out('AUTHOR_TO_TEX_DIFF.patch',diff(original,normalized,'approved-author-to-active-tex'))
    out('ACTIVE_BASELINE_DIFF.patch',diff(old.decode('utf-8'),(ROOT/S4).read_text(encoding='utf-8'),'04_results_discussion.tex'))
    out('BIB_DIFF.patch',diff(bibold.decode('utf-8'),bibnew.decode('utf-8'),'references.bib'))
    out('FIG7_CAPTION_DIFF.patch',diff(wold.decode('utf-8'),wnew.decode('utf-8'),'fig7.tex'))
    out('TECHNICAL_NORMALIZATION.md','# Exact-author normalization\n\nOnly approved subsection replaced. Ten prose paragraphs and all decimal values retained. Changes: existing subsection/label retained; escaped tilde normalized; figure placeholder bound to existing label; fullwidth citation delimiter changed to comma; citations moved before terminal punctuation without duplicate full stop; Ni×Al encoded as inline multiplication; existing Fig7 input retained between paragraphs3 and4. No PR38 prose adopted, Lee/Feng/other scientific concerns not rewritten.\n\nFigure7 inspected via immutable original and read-only reduced preview: (c) UTS-high; (d) YS-high. Caption swap only; all dimensions and other caption wording unchanged.\n')
    print('Integrated10 paragraphs;18 keys;',len(additions),'Bib additions;',len(metadata),'existing metadata repairs',flush=True)

if __name__=='__main__':run()
