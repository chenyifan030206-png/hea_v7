"""Scope, author-text, data and bibliography checks. No model execution."""
from integrate44 import *
import pandas as pd,numpy as np,bibtexparser
def run():
    before=(OUT/'backups'/S4).read_bytes();pre,old,post=split_s44(before);now=(ROOT/S4).read_bytes()
    a=now.index('\\subsection{适用域约束下'.encode());b=now.index(b'\\subsection{',a+12)
    assert now[:a]==pre and now[b:]==post
    assert (ROOT/'manuscript/latex/sections/03_materials_methods.tex').read_bytes()==(OUT/'backups/manuscript/latex/sections/03_materials_methods.tex').read_bytes()
    text=norm(now[a:b]);expected=(OUT/'SECTION_4_4_INTEGRATED.tex').read_text(encoding='utf-8')
    assert norm(now[a:b])==expected
    assert set(k for x in re.findall(r'\\cite\{([^}]+)\}',text) for k in x.split(','))==set(KEYS)
    # Compare visible prose to the sealed source after only enumerated syntax transforms.
    author=(OUT/'AUTHOR_PROSE_BASELINE.md').read_text(encoding='utf-8')
    def canonical(s):
        s=s.replace('\\\\','\\')
        s=re.sub(r'\\begin\{table\*\}.*?\\end\{table\*\}','',s,flags=re.S)
        s=re.sub(r'\*\*Table 3\..*?(?=图 9 并列展示)','',s,flags=re.S)
        s=re.sub(r'\\subsection\{[^}]+\}|\\label\{[^}]+\}|\\input\{[^}]+\}','',s)
        s=s.replace('多目标合金设计需要同时考虑性能目标与设计约束~\\cite{Khatamsaz2023_ConstrainedMOBO}。','')
        for x,y in [(r'Fig.~\ref{fig:candidate_prioritization}','图8'),(r'Fig.~\ref{fig:validation_evidence_heatmap}','图9'),(r'Table~\ref{tab:validation_compositions}','表3')]:s=s.replace(x,y)
        s=s.replace('–','--').replace('—','--').replace(r'\%','%').replace('{,}',',')
        return re.sub(r'\s+','',s)
    assert canonical(text)==canonical(author),'Author prose changed beyond enumerated transforms'
    diffs=[]
    for rel in [S4,F8,F9,BIB]:
        x=(OUT/'backups'/rel).read_bytes();y=(ROOT/rel).read_bytes()
        diffs.extend(difflib.unified_diff(norm(x).splitlines(True),norm(y).splitlines(True),fromfile='a/'+rel,tofile='b/'+rel))
    write('FORMAL_SOURCE_DIFF.patch',''.join(diffs))
    write('AUTHOR_TEXT_DIFFERENCES.md','''# Sealed-text integration differences

Exact normalized prose comparison passed after the following authorized transformations only:
1. Decode doubled pasted LaTeX backslashes; normalize math/ranges/percent signs and grouped thousands.
2. Replace literal Figure8/9 and Table3 numbers with preserved label references.
3. Insert the one permitted citation-bearing sentence: 多目标合金设计需要同时考虑性能目标与设计约束 (Khatamsaz2023_ConstrainedMOBO), after the first priority-definition sentence. No other Chinese sentence added, removed, reordered or polished.
4. Preserve the author's unnumbered mean-response display; insert existing figure wrappers at relevant paragraph boundaries.
5. Convert the four-row Markdown table to a full-width booktabs/tabularx table, same10columns and20scores, without adding old seven-VC entries.
6. Use the supplied Chinese subsection title; keep the existing section label. English captions follow the supplied text with only TeX dashes/math and corrected T5 parentheses. Fig9 uses the confirmed localPNG, not the absent historicalPDF. Image bytes are unchanged.

B/C15.6% is intentionally retained; complete-precision source drop15.7085042363%, displayed0.844/0.712 drop15.6398104265%. No frozen score changed. Outside4.4 prefix/suffix of the Results file are byte-identical, and all Methods bytes are unchanged.

Automatic table number is not hard-coded: Methods already contains Tables1–4, so this preserved label renders Table5, not the author's informal Table3. Global renumbering is not authorized.
''')
    method=norm((ROOT/'manuscript/latex/sections/03_materials_methods.tex').read_bytes())
    sentence='最终结合式~\\eqref{eq:vc_profile_score} 的参考剖面评分、式~\\eqref{eq:vc_consensus_score} 的共识得分、Pareto rank 及成分差异，确定 A--D 四组承担不同验证角色的名义合金成分。'
    assert sentence in method
    addition='首先选取冻结综合排序中的首位成分作为 B；在其后 299 条候选中，选择与 B 的成分 L1 距离大于 0 且不超过 2 at.\\% 的首个候选作为 C。在冻结综合排序前 1000 条候选中，分别按 $T_3$ 和 $T_4$ 降序考察 D 和 A；所选成分与此前非局部扰动候选的成分 L1 距离不低于 2 at.\\%。'
    proposal=method.replace(sentence,sentence+addition,1)
    write('S34_MINIMAL_PROPOSAL.patch',''.join(difflib.unified_diff(method.splitlines(True),proposal.splitlines(True),fromfile='a/manuscript/latex/sections/03_materials_methods.tex',tofile='b/manuscript/latex/sections/03_materials_methods.tex')))
    write('S34_CONSISTENCY_REVIEW.md','''# Section3.4 read-only consistency and proposal

Latest formal3.4 already states broad75884grid+1reference=75885, separate30271 narrow intersection, and D ratio34/6>5.0. Therefore the handoff's warning of an unresolved count/window mismatch is stale for the formal local source, though it applies to older remote versions. No count-window rewrite proposed or applied.

Actual upstream select_shortlist(full) source was inspected read-only: primary=full.iloc[0]; C=first nonzero L1distance<=2 within full.iloc[1:300]; D=first diverse candidate among top1000 sorted descendingO3; A=first diverse candidate among top1000 sorted descendingO4. Diversity rejects L1distance<2 to already selected non-neighbor entries and skips the neighbor role in this check. Frozen shortlist confirms B/C/D/A IDs46825/41073/13154/28842 and original full ranks1/7/614/430. This matches the author paragraph's role order, while best_profile for A is ductility_safe, distinct from its assigned phase-safe role. Do not confuse these labels.

S34_MINIMAL_PROPOSAL.patch adds only the missing extraction details after existing final selection sentence, pending separate author approval. NOT applied. It documents the existing frozen procedure, not a newly run selection algorithm. In T4 ties, retain frozen ordering; do not imply a unique globalT4 maximum or rerank with new tie-breaking. No 3.4 scientific bytes changed.

Other scientific boundary notes, not prose rewrites: mean-response values are unweighted averages; profile weights belong to later prioritization, not Pareto sorting. 2D display uses PCA/asinh/jitter/epsilon beyond rawclr and cannot prove all high-dimensional metric distances or chemical mechanism. Counts refer to frozen full pool, not all narrow-window experiments. No claim that nominal Fe/Co perturbation alone establishes a measured coating mechanism.
''')
    # Current primary-source metadata re-check, without GitHub credentials.
    ev={r['bib_key']:r for r in csv.DictReader((PRIOR/'CODEX_REFERENCE_DOI_AUDIT.csv').open(encoding='utf-8-sig'))}
    meta=[]
    for key in KEYS:
        doi=ev[key]['doi'];response=h.public_get('https://api.crossref.org/works/'+doi);response.raise_for_status();m=response.json()['message'];assert m['DOI'].lower()==doi.lower()
        assert re.sub(r'[^a-z0-9]','',m['title'][0].lower())==re.sub(r'[^a-z0-9]','',ev[key]['title'].lower())
        meta.append(dict(key=key,doi=doi,title=m['title'][0],authors='; '.join(x.get('given','')+' '+x.get('family','') for x in m.get('author',[])),journal=m['container-title'][0],year=m['published']['date-parts'][0][0],volume=m.get('volume',''),pages=m.get('page',m.get('article-number','')),source_url='https://api.crossref.org/works/'+doi,status='identity_rechecked; evidence level from PR42',evidence_locator=ev[key]['actual_result_and_locator']))
    table('SIX_REFERENCE_RECHECK.csv',meta)
    trace=[]
    for r in meta:trace.append(dict(item=r['key'],source=r['source_url'],sha256='',locator=r['evidence_locator'],use='approved citation identity and prior-reviewed claim'))
    for rel in ['reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv','reports/derived_rep_cand_v1/12_REP_CAND_SHORTLIST.csv','configs/candidate_space.yaml','src/hea_v7/candidate_space.py','manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/scripts/run_rep_cand_v1.py','manuscript/latex/figures/fig8/fig8.png','manuscript/latex/figures/fig9/fig9.png']:
        trace.append(dict(item='project artifact',source=rel,sha256=sha(ROOT/rel),locator='whole artifact; frozen ID mapping in AD_FROZEN_VALUE_CHECK.csv',use='read-only exact source'))
    trace.append(dict(item='author locked text',source=str(SOURCE),sha256=sha(SOURCE),locator='Section3 / approved Chinese text and captions',use='unique prose baseline'))
    table('SOURCE_TRACE_MAP.csv',trace)
    print('PASS source scope and exact author prose; 6 DOI identities rechecked')
if __name__=='__main__':run()
