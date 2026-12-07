"""Identify existing and historical literature and generate the audited pools."""
import csv
import difflib
import re
import subprocess
from pathlib import Path
from research import OUT, ROOT, doi, rows, title

with (OUT/"EXISTING_CITATION_REGISTRY.csv").open(encoding="utf-8") as f:
    known=list(csv.DictReader(f))
with (OUT/"LITERATURE_LEADS.psv").open(encoding="utf-8") as f:
    leads=list(csv.DictReader(f,delimiter="|"))
audit=[]; history=[]; pool=[]; candidates=[]; shortlisted=[]
for v in leads:
    d=doi(v["doi"]); t=title(v["title"])
    near=[(difflib.SequenceMatcher(None,t,r["normalized_title"]).ratio(),r) for r in known]
    exact=[r for r in known if d==r["normalized_DOI"] or t==r["normalized_title"]]
    score,similar=max(near,key=lambda x:x[0])
    status=("EXCLUDED_ALREADY_CITED" if any(r["active_citation"]=="True" for r in exact)
            else "EXISTING_BIB_UNUSED" if exact else "REVIEW_SIMILAR" if score>=.90
            else "NEW_EXTERNAL_LITERATURE")
    prior=[]
    for token in [d,v["title"]]:
        rg=subprocess.run(["rg","-F","-i","-l","--glob","*.csv","--glob","*.md","--glob","*.bib","--glob","*.json",
                           "--glob","!b_hardness_early_failure_mechanism_20261207/**", "--",token,
                           "manuscript/workflow_audits","manuscript/material_pool_repository"],cwd=ROOT,capture_output=True)
        prior+= [p for p in rg.stdout.decode("utf-8",errors="replace").splitlines() if OUT.name not in p]
    prior=sorted(set(prior))
    for p in prior:history.append((d,v["title"],p))
    audit.append((d,v["title"],status,";".join(r["cite_key"] for r in exact),similar["cite_key"],round(score,4),len(prior)))
    if status=="NEW_EXTERNAL_LITERATURE":
        origin="historical DOI/title hit" if prior else "no history hit in scanned sources"
        record=tuple(v.values())+(origin,)
        pool.append(record)
        candidates.append((d,v["title"],origin,v["route"],v["role"],v["boundary"],v["status"],
                           "External analogue only; not direct B mechanism",v["location"]))
        if v["status"]=="FULLTEXT_CHECKED":
            shortlisted.append((d,v["title"],v["role"],v["boundary"],origin,"PARTIAL transfer; author review"))
rows("DOI_DUPLICATION_AUDIT.csv",("doi","title","classification","identity_matches","closest_title_key","similarity","historical_hits"),audit)
rows("HISTORICAL_LITERATURE_MATCHES.csv",("doi","title","prior_record"),history)
rows("NEW_LITERATURE_POOL.csv",(*leads[0].keys(),"historical_status"),pool)
rows("FULLTEXT_ACQUISITION_LEDGER.csv",("doi","source","access","archived_copy"),
     [(v["doi"],v["location"],v["status"],"none; linked only") for v in leads])
rows("NEW_REFERENCE_CONTRIBUTION_MATRIX.csv",("doi","title","newness","mechanism","evidence","limits","access","B_grade","locator"),candidates)
rows("FINAL_NEW_REFERENCE_SHORTLIST.csv",("doi","title","independent_role","boundary","history","status"),shortlisted)
print(f"{len(leads)} DOI/title leads; {len(pool)} external; {len(shortlisted)} full-text screened analogues; {len(history)} historical path matches")
