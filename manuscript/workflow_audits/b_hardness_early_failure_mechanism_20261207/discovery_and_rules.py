"""Record broader metadata discovery and restore only the exact pinned skill."""
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from research import BASE, OUT, RECENT, ROOT, SKILL, doi, git, rows, title

temp=Path(sys.argv[1])
prefix="local_skills/hea-v7-s45-composition-mechanism"
rules=["README.md","manuscript/README.md","AGENTS.md","manuscript/PROJECT_HANDOFF_LOG.md",
       "manuscript/REPOSITORY_MANAGEMENT.md","manuscript/manuscript_guidelines.md","manuscript/section_writing_protocol.md",
       "manuscript/figure_style_guide.md","manuscript/forbidden_wording.md",
       "manuscript/latex/sections/01_introduction.tex",
       "manuscript/latex/planning/final_manuscript_framework_vc_mainline.md",
       "manuscript/latex/planning/final_section_title_map_vc_mainline.md",
       "manuscript/latex/planning/final_figure_table_plan_vc_mainline.md",
       "manuscript/latex/drafts/_writing_training/HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md"]
entries=[]
for p in rules+sorted(q.relative_to(ROOT).as_posix() for pattern in ("hea-v7-literature-writing-audit","hea-v7-figure-style","hea-v7-work-logging-gate")
                      for q in (ROOT/"local_skills"/pattern).rglob("*.md")):
    path=ROOT/p
    if path.exists():
        data=path.read_bytes();data.decode("utf-8-sig")
        entries.append((p,"local","",hashlib.sha256(data).hexdigest(),"available"))
    else:
        entries.append((p,"local","","","missing"))
for p in rules[:9]:
    for ref in (BASE,RECENT):
        oid=subprocess.run(["git","rev-parse",f"{ref}:{p}"],cwd=ROOT,capture_output=True)
        if oid.returncode==0:
            data=git("show",f"{ref}:{p}");data.decode("utf-8-sig")
            entries.append((p,ref,oid.stdout.decode().strip(),hashlib.sha256(data).hexdigest(),"snapshot read"))
for line in git("ls-tree","-r",SKILL,"--",prefix).decode().splitlines():
    meta,p=line.split("\t")
    blob=meta.split()[2]
    data=git("show",f"{SKILL}:{p}")
    path=ROOT/p
    assert not path.exists() or path.read_bytes().replace(b"\r\n",b"\n")==data.replace(b"\r\n",b"\n"),p
    path.parent.mkdir(parents=True,exist_ok=True)
    if not path.exists():path.write_bytes(data)
    entries.append((p,SKILL,blob,hashlib.sha256(data).hexdigest(),"verified pinned import"))
rows("RULES_READ.csv",("path","source","git_blob","source_sha256","status"),entries)

with (OUT/"EXISTING_CITATION_REGISTRY.csv").open(encoding="utf-8") as f:
    known=list(csv.DictReader(f))
with (OUT/"LITERATURE_LEADS.psv").open(encoding="utf-8") as f:
    curated={v["doi"] for v in csv.DictReader(f,delimiter="|")}
found={}
for p in sorted(temp.glob("discovery-*.json")):
    for m in json.loads(p.read_text(encoding="utf-8"))["message"]["items"]:
        d=doi(m.get("DOI",""))
        if not d or not m.get("title"):
            continue
        t=m["title"][0]
        hits=[v for v in known if v["normalized_DOI"]==d or v["normalized_title"]==title(t)]
        status=("EXCLUDED_ALREADY_CITED" if any(v["active_citation"]=="True" for v in hits)
                else "EXISTING_BIB_UNUSED" if hits else "IN_CURATED_POOL" if d in curated else "METADATA_ONLY")
        found[d]=(d,t,p.stem,"; ".join(m.get("container-title",[])),str(m.get("published",{}).get("date-parts",[])),
                  "; ".join(x.get("given","")+" "+x.get("family","") for x in m.get("author",[])),status,m.get("URL",""))
rows("EXPANDED_METADATA_DISCOVERY.csv",("doi","title","query","journal","publication","authors","status","source"),list(found.values()))
print(f"{len(found)} unique broader metadata leads; {sum(v[6]=='METADATA_ONLY' for v in found.values())} unvetted external leads.")
