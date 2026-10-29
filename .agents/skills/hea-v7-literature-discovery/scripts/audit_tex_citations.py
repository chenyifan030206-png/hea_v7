#!/usr/bin/env python3
"""Static first-use and BibTeX duplicate screen; do NOT confuse predictions with a rendered PDF.
From repo root: python .agents/skills/hea-v7-literature-discovery/scripts/audit_tex_citations.py
"""
import csv,pathlib,re,sys,collections
root=pathlib.Path(__file__).resolve().parents[4]
texroot=root/"manuscript/latex/sections"
source=[texroot/x for x in ("01_introduction.tex","02_collaborative_screening_framework.tex","03_materials_methods.tex")]
bib=(root/"manuscript/latex/bib/references.bib").read_text(encoding="utf-8-sig")
entry=re.compile(r"@\w+\s*\{\s*([^,]+),([\s\S]*?)\n\}",re.I)
keys={};doi_to_keys=collections.defaultdict(list)
for m in entry.finditer(bib):
    key=m.group(1).strip();keys.setdefault(key,[]).append(m.group(2))
    doi=re.search(r"\bdoi\s*=\s*\{([^}]+)\}",m.group(2),re.I)
    if doi:doi_to_keys[doi.group(1).strip().lower()].append(key)
seen={};n=0;all_group=[];errors=[]
rx=re.compile(r"\\cite(?:p|t|author|alt|year)?\*?(?:\[[^]]*\]){0,2}\{([^}]+)\}")
for chapter,p in enumerate(source,1):
    text=p.read_text(encoding="utf-8-sig")
    for m in rx.finditer(text):
        ks=[k.strip() for k in m.group(1).split(",")]
        nn=[]
        for k in ks:
            if k not in seen:n+=1;seen[k]=n
            if k not in keys:errors.append("missing_bib_key:"+k)
            nn.append(seen[k])
        if nn!=sorted(nn):errors.append("descending_group:"+p.name+":"+str(nn))
        all_group.append({"chapter":chapter,"key_group":";".join(ks),"predicted_numbers":";".join(map(str,nn)),"source_offset":m.start()})
for key,v in keys.items():
    if len(v)>1:errors.append("duplicate_bib_key:"+key)
for doi,k in doi_to_keys.items():
    if len(k)>1:errors.append("duplicate_doi:"+doi+":"+",".join(k))
out=root/"manuscript/workflow_audits/ch1_3_literature_expansion_20261029/STATIC_SOURCE_CITATION_AUDIT.csv"
with out.open("w",encoding="utf-8-sig",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(all_group[0]));w.writeheader();w.writerows(all_group)
print("unique_used",len(seen),"citation_groups",len(all_group),"issues",len(errors))
for x in errors:print("ISSUE",x)
print("NOTICE: numerical predictions only; run BibTeX and inspect compiled PDF to certify actual numbering.")
sys.exit(1 if errors else 0)
