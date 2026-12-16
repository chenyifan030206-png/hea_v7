#!/usr/bin/env python3
"""Reproduce lexical audit of the supplied PDF corpus; no paper text is redistributed."""
import re, csv, subprocess, hashlib, sys, unicodedata
from pathlib import Path
from collections import Counter
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/mnt/data')
out=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parents[1]/'references'
out.mkdir(parents=True,exist_ok=True)
# The known duplicate has identical DOI; exclude by name even if PDF metadata differs.
patterns={
 'high-entropy alloy':r'high[ -]entropy alloys?', 'machine learning':r'machine[ -]learning', 'surrogate model':r'surrogate model(?:s|ling|ing)?', 'composition space':r'composit(?:ion|ional) (?:design )?space', 'feature selection':r'feature selection', 'descriptor':r'descriptors?', 'multi-objective':r'multi[ -]objective', 'Pareto front':r'pareto fronts?', 'experimental validation':r'experimental validation', 'strength–ductility trade-off':r'strength[ -]ductility trade[ -]offs?', 'balance between strength and ductility':r'balance between strength and ductility', 'strength–ductility synergy':r'strength[ -]ductility synergy', 'laser cladding':r'laser cladding', 'laser-clad':r'laser[ -]clad(?:ded)?\b', 'as-deposited':r'as[ -]deposited', 'phase formation':r'phase formation', 'phase constitution':r'phase constitution', 'phase structure':r'phase structures?', 'phase composition':r'phase compositions?', 'solid solution strengthening':r'solid[ -]solution strengthening', 'atomic size mismatch':r'atomic[ -]size (?:misfit|mismatch)', 'valence electron concentration':r'valence electron concentration', 'dendritic':r'dendritic', 'interdendritic':r'inter[ -]?dendritic', 'cellular':r'cellular', 'elemental distribution':r'elemental distribution', 'elemental segregation':r'elemental segregation', 'dilution rate':r'dilution rate', 'microhardness':r'microhardness', 'yield strength':r'yield strength', 'ultimate tensile strength':r'ultimate tensile strength', 'total elongation':r'total elongation', 'uniform elongation':r'uniform elongation', 'elongation to failure':r'elongation (?:to|at) failure', 'engineering stress':r'engineering stress', 'work hardening':r'work[ -]hardening', 'strain hardening':r'strain[ -]hardening', 'dislocation storage':r'dislocation storage', 'dislocation motion':r'dislocation motion', 'fracture surface':r'fracture surfaces?', 'fracture morphology':r'fracture morpholog(?:y|ies)', 'dimples':r'dimples?', 'tearing ridges':r'tearing ridges?', 'cleavage':r'cleavage', 'microvoid coalescence':r'micro[ -]?void coalescence', 'consistent with':r'consistent with', 'in agreement with':r'in agreement with', 'attributed to':r'attributed to', 'may be attributed to':r'may be attributed to', 'suggests that':r'suggests? that', 'indicates that':r'indicates? that', 'reveals that':r'reveals? that', 'as shown in':r'as shown in', 'compared with/to':r'compared (?:with|to)', 'in this study/work':r'in this (?:study|work)', 'we':r'we', 'however':r'however', 'therefore':r'therefore', 'furthermore':r'furthermore', 'moreover':r'moreover', 'not only':r'not only', 'rather than':r'rather than', 'significantly':r'significantly', 'delve':r'delv(?:e|es|ed|ing)', 'pivotal':r'pivotal', 'crucial':r'crucial', 'underscore':r'underscor(?:e|es|ed|ing)', 'leverage':r'leverag(?:e|es|ed|ing)', 'remarkable':r'remarkable', 'paradigm':r'paradigm', 'robust':r'robust', 'seamless':r'seamless', 'holistic':r'holistic', 'transformative':r'transformative', 'it should be noted':r'it should be noted', 'provides valuable insights':r'provides? valuable insights', 'paves the way':r'paves? the way', 'applicability domain':r'applicability[ -]domain', 'evidence line':r'evidence[ -]lines?', 'reference profile':r'reference profiles?', 'ductility safety':r'ductility[ -]safety', 'phase compatibility':r'phase[ -]compatibility', 'hardness benefit':r'hardness[ -]benefit', 'strength threshold':r'strength[ -]threshold', 'out-of-fold':r'out[ -]of[ -]fold', 'feature importance':r'feature importance', 'SHAP value':r'shap values?', 'precision–recall':r'precision[ -]recall', 'full width at half maximum':r'full width at half maximum', 'energy absorption':r'energy absorption', 'columnar dendrites':r'columnar dendrites?', 'equiaxed dendrites':r'equiaxed dendrites?', 'columnar-to-equiaxed transition':r'columnar[ -]to[ -]equiaxed transition', 'elemental partitioning':r'elemental partitioning', 'strain localization':r'strain locali[sz]ation', 'dislocation accumulation':r'dislocation accumulation', 'solidification microstructure':r'solidification microstructure', 'coherent nanoprecipitates':r'coherent nanoprecipitates?', 'slip resistance':r'slip resistance'}
rows=[]; counts=[]; locations=[]
for f in sorted(root.glob('*.pdf')):
 if f.name=='s41524-024-01457-6-1.pdf':continue
 raw=subprocess.check_output(['pdftotext','-enc','UTF-8',str(f),'-']).decode('utf-8',errors='replace')
 pages=raw.split('\f'); body=[]; stop=False
 for i,p in enumerate(pages,1):
  if not p.strip():continue
  # Stop at the bibliography heading, not reference mentions in prose.
  p=unicodedata.normalize('NFKC',p); p=re.sub(r'\u00ad\s*\n\s*','',p).replace('\u00ad','').replace('\u200b','')
  if f.name=='s41586-025-09160-2.pdf':
   if i==6:p=p.split('Online content')[0]
   if i==7:p=p.split('Data availability')[0]
   if i>=8:break
  p=re.sub(r'(?<=\w)[‐‑−–—-]\s*\n\s*(?=[a-z])','-',p)
  m=re.search(r'^\s*(?:\d+\.?\s*)?(?:References|REFERENCES|Bibliography)\s*$',p,re.M)
  if m:p=p[:m.start()];stop=True
  p=re.sub(r'[‐‑−–—]','-',p);p=re.sub(r'\s+',' ',p).strip().lower()
  body.append((i,p))
  if stop:break
 t=' '.join(p for _,p in body);wc=len(re.findall(r"[a-z]+(?:[-'][a-z]+)*",t))
 rows.append([f.name,len([p for p in pages if p.strip()]),len(body),wc,'manual: main+Methods' if f.name=='s41586-025-09160-2.pdf' else ('yes' if stop else 'no'),hashlib.sha256(f.read_bytes()).hexdigest()])
 for label,pat in patterns.items():
  n=len(re.findall(r'(?<![a-z])(?:'+pat+r')(?![a-z])',t,re.I));counts.append([f.name,label,n]);
  if n:locations.append([f.name,label,','.join(str(i) for i,p in body if re.search(r'(?<![a-z])(?:'+pat+r')(?![a-z])',p,re.I))])
for name,header,data in [('corpus_manifest.csv',['file','pdf_pages','pages_before_references','approx_word_tokens','references_heading_found','sha256'],rows),('phrase_counts_by_paper.csv',['file','phrase','count'],counts),('phrase_page_index.csv',['file','phrase','pdf_pages'],locations)]:
 with (out/name).open('w',encoding='utf-8-sig',newline='') as f:w=csv.writer(f);w.writerow(header);w.writerows(data)
agg=Counter(); docs=Counter()
for _,label,n in counts:agg[label]+=n;docs[label]+=bool(n)
with (out/'phrase_summary.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['phrase','count','papers_with_match','per_10000_tokens']);total=sum(r[3] for r in rows);w.writerows([label,agg[label],docs[label],round(agg[label]*10000/total,2)] for label in patterns)
print('papers',len(rows),'pages',sum(r[1] for r in rows),'body pages',sum(r[2] for r in rows),'approx tokens',total,'patterns',len(patterns))
for r in rows:print(r[:5])
for k,v in agg.most_common():print(k,v,docs[k])
