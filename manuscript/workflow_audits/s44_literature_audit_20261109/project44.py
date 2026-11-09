"""Read frozen rows and source scripts; never regenerate candidates or scores."""
from audit44 import *
import pandas as pd,numpy as np,bibtexparser
def run():
    f=ROOT/'reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv';df=pd.read_csv(f)
    el=['Fe','Co','Ni','Cr','Al','Ti'];x=df[el].round().astype(int);s=x.Al+x.Ti
    assert np.abs(df[el]-x).to_numpy().max()<1e-9
    narrow=x.Fe.between(18,28)&x.Co.between(15,25)&x.Ni.between(23,36)&x.Cr.between(14,24)&x.Al.between(4,10)&x.Ti.between(2,8)&s.between(6,14)&(x.Al/x.Ti).between(.5,4)&(x.Ni/s).between(2,5)&x[el[:4]].sum(axis=1).between(86,94)
    cols=[c for c in df if 'O1_' in c or 'O2_' in c or 'O3_' in c or 'O4_' in c or 'O5_' in c]
    print('COLUMNS',df.columns.tolist())
    vc=pd.read_csv(ROOT/'manuscript/workflow_audits/s4_4_validation_composition_lineage_audit_20260610/S4_4_7VC_ROLE_TABLE.csv')
    rows=[]
    for _,v in vc.iterrows():
        r=df[df.candidate_id_or_row==v.candidate_id].iloc[0]
        row=dict(alloy={'VC-4':'A','VC-1':'B','VC-5':'C','VC-6':'D'}.get(v.vc_id,'upstream_only'),vc=v.vc_id,candidate_id=v.candidate_id,nominal_composition=v.nominal_composition,pareto_rank=int(r.pareto_front_rank),in_frozen_75885=True,in_review_30271=bool(narrow.loc[r.name]),Ni_over_AlTi=float(r.Ni/(r.Al+r.Ti)),OOD_warning=r.OOD_warning,best_profile=r.best_profile)
        row.update({c:float(r[c]) for c in cols});rows.append(row)
    csvwrite(OUT/'FROZEN_SEVEN_VC_AD_CROSSWALK.csv',rows)
    stats=dict(total=len(df),unique_compositions=len(x.drop_duplicates()),six_element_rows=int((x[el]>0).all(axis=1).sum()),narrow_30271=int(narrow.sum()),integer_roundoff=float(np.abs(df[el]-x).to_numpy().max()),sum100=bool((x.sum(axis=1)==100).all()),ranks={str(k):int(v) for k,v in df.pareto_front_rank.value_counts().items()},domain=df.OOD_warning.value_counts().to_dict(),best_profile=df.best_profile.value_counts().to_dict(),rank0_near=int(((df.pareto_front_rank==0)&(df.OOD_warning=='near_domain')).sum()))
    write(OUT/'FROZEN_COUNTS.json',json.dumps(stats,indent=2));print(json.dumps(stats,indent=2))
    allrefs=[];occ=[]
    for scope in ['local','remote']:
        bib=ROOT/'manuscript/latex/bib/references.bib' if scope=='local' else remote('manuscript/latex/bib/references.bib')
        raw=bib.read_text(encoding='utf-8-sig');entries=bibtexparser.loads(raw).entries
        for e in entries:allrefs.append(dict(scope=scope,key=e['ID'],doi=e.get('doi','').lower().strip(),title=e.get('title','')))
        if scope=='remote':
            clean=''.join(l for l in raw.splitlines(keepends=True) if not re.match(r'^(<<<<<<<|=======|>>>>>>>)',l))
            assert bibtexparser.loads(clean).entries==entries
            write(OUT/'REMOTE_BIB_LOSSLESS_MARKER_REMOVAL_PROPOSAL.patch',''.join(difflib.unified_diff(raw.splitlines(True),clean.splitlines(True),fromfile='a/manuscript/latex/bib/references.bib',tofile='b/manuscript/latex/bib/references.bib')))
        for p in sorted((ROOT/'manuscript/latex/sections').glob('*.tex')):
            rel=p.relative_to(ROOT).as_posix();file=p if scope=='local' else remote(rel)
            text=file.read_text(encoding='utf-8-sig');sub='';n=0
            for ln,line in enumerate(text.splitlines(),1):
                if '\\subsection{' in line:n+=1;sub=str(n)
                for m in re.finditer(r'\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]+)\}',line):
                    for key in m.group(1).split(','):
                        e=next((e for e in entries if e['ID']==key.strip()),{})
                        occ.append(dict(scope=scope,path=rel,line=ln,subsection=sub,key=key.strip(),doi=e.get('doi','').lower(),sentence=line))
    csvwrite(OUT/'ALL_BIB_IDENTITIES.csv',allrefs);csvwrite(OUT/'ALL_SECTION_CITATIONS.csv',occ)
    duplicates=[]
    for scope in ['local','remote']:
        es=[e for e in allrefs if e['scope']==scope]
        for by in ['key','doi']:
            for v,n in collections.Counter(e[by] for e in es if e[by]).items():
                if n>1:duplicates.append(dict(scope=scope,field=by,value=v,count=n,keys=';'.join(e['key'] for e in es if e[by]==v)))
    csvwrite(OUT/'BIB_DUPLICATE_REPORT.csv',duplicates or [dict(scope='both',field='none',value='no duplicate keys/DOIs',count=0,keys='')])
    # Existing coordinate CSV, no PCA or score recalculation.
    co=pd.read_csv(ROOT/'manuscript/latex/figures/fig8/source/fig8_compmap_coordinates_v7.csv')
    write(OUT/'COORDINATE_SOURCE_SCHEMA.json',json.dumps(dict(rows=len(co),columns=co.columns.tolist(),sha256=sha(ROOT/'manuscript/latex/figures/fig8/source/fig8_compmap_coordinates_v7.csv')),indent=2))
if __name__=='__main__':run()
