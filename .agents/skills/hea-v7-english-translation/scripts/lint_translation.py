#!/usr/bin/env python3
"""Read-only advisory linter for manuscript translation. Not a scientific or AI detector."""
import argparse,re,collections,json,pathlib
p=argparse.ArgumentParser();p.add_argument('translation',type=pathlib.Path);p.add_argument('--source',type=pathlib.Path);a=p.parse_args()
s=a.translation.read_text(encoding='utf-8-sig')
# Ignore commented lines; full TeX parsing and semantic checks require human review.
def uncomment(t):return '\n'.join(re.split(r'(?<!\\)%',x,maxsplit=1)[0] for x in t.splitlines())
patterns={
 'stock_or_inflated':r'\b(?:delve|pivotal|transformative|revolutionary|groundbreaking|holistic|seamless|unprecedented|paradigm|unlock|remarkable|multifaceted|underscores?|leverag(?:e|es|ed|ing))\b',
 'filler':r'\b(?:it is worth (?:noting|mentioning) that|it should be noted that|provides? valuable insights|paves? the way|lays? (?:a|the) foundation|plays? (?:a|an) (?:crucial|important) role)\b',
 'old_or_abstract_terms':r'\b(?:evidence[- ]lines?|ductility[- ]safety(?: evidence)?|hardness[- ]benefit(?: evidence)?|global optimum|AI-discovered alloy|collaborative evidence)\b',
 'legacy_sample_check':r'\bVC[-–](?:S?\d+)\b',
 'spelling':r'\b(?:modelling|characterisation|behaviour|centred|normalisation|optimisation|analysed|laser-cladded)\b',
 'verify_science_claim':r'\b(?:statistically significant|single[- ]phase FCC|confirmed (?:B2|Laves|L1)|fracture toughness|uniform elongation|independent specimens|nested cross-validation)\b',
 'incorrect_shap':r'\bShapley (?:Additional|Additive) Explanations\b', # exact canonical stylization may be a harmless variant
 'untranslated_chinese':r'[\u4e00-\u9fff]{2,}',
}
flags=[]
for i,line in enumerate(s.splitlines(),1):
 line=uncomment(line)
 for kind,pat in patterns.items():
  for m in re.finditer(pat,line,re.I):
   if kind=='incorrect_shap' and 'additional' not in m.group().lower():continue
   flags.append({'line':i,'kind':kind,'match':m.group()})
# Label/refs/citations: compare multisets of keys, not order. This cannot test whether citations attach to the right claims.
def keys(t):
 result=collections.Counter()
 for cmd,arg in re.findall(r'\\(cite\w*|ref|eqref|label|input|includegraphics)(?:\[[^\]]*\])?\{([^{}]+)\}',uncomment(t)):
  for key in arg.split(',') if cmd.startswith('cite') else [arg]:result[(cmd,key.strip())]+=1
 return result
out={'file':str(a.translation),'advisory_flags':flags,'note':'Flags require manual review. No automated edits. Check numeric values, units, comparisons, evidence strength, terminology and figure correspondence manually.'}
if a.source:
 old=keys(a.source.read_text(encoding='utf-8-sig'));new=keys(s)
 def rows(c):return [{'command':k[0],'key':k[1],'count':v} for k,v in c.items()]
 out['missing_protected_keys']=rows(old-new);out['new_protected_keys']=rows(new-old)
print(json.dumps(out,ensure_ascii=False,indent=2))
