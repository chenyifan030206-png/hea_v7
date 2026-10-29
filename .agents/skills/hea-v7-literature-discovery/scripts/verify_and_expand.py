#!/usr/bin/env python3
"""HEA-v7 DOI verification and legal OA metadata enrichment. Python stdlib only.
No PDFs are downloaded or redistributed; no DOI/claim is considered verified merely because it appears in an input list.
Usage:
  python verify_and_expand.py --input manuscript/workflow_audits/ch1_3_literature_expansion_20261029/EXCEL_51_PROPOSALS_SEED.csv --output /tmp/hea_verified_metadata.csv
Optional environment:
  OPENALEX_API_KEY=...  CROSSREF_MAILTO=...
"""
import argparse, csv, json, os, re, time, urllib.error, urllib.parse, urllib.request, pathlib, hashlib

DOI_RE = re.compile(r"^10\.\d{4,9}/\S+$", re.I)
def normalise_doi(v):
    s = (v or "").strip().removeprefix("https://doi.org/").removeprefix("http://doi.org/")
    return s.strip(" ,.;)}]>").lower()
def get_json(url, cache, suffix):
    p = cache / (hashlib.sha256((url + suffix).encode()).hexdigest() + ".json")
    if p.is_file():
        try: return json.loads(p.read_text(encoding="utf8")), "cached"
        except (ValueError, OSError): pass
    headers={"User-Agent":"HEAv7-literature-audit/1.0 (DOI provenance; public scholarly metadata)"}
    for attempt in range(4):
        try:
            req=urllib.request.Request(url,headers=headers)
            with urllib.request.urlopen(req,timeout=22) as f:
                payload=json.loads(f.read().decode("utf-8"))
            p.write_text(json.dumps(payload,ensure_ascii=False),encoding="utf8")
            time.sleep(0.16);return payload,"online"
        except urllib.error.HTTPError as exc:
            if exc.code in (404,400,410):return None,"http_"+str(exc.code)
            if exc.code==429 or exc.code>=500:
                time.sleep(2**attempt);continue
            return None,"http_"+str(exc.code)
        except Exception as exc:
            if attempt==3:return None,type(exc).__name__
            time.sleep(2**attempt)
    return None,"retry_exhausted"
def crossref(doi, cache):
    url="https://api.crossref.org/works/"+urllib.parse.quote(doi,safe="/")
    d,status=get_json(url,cache,"cr")
    return (d or {}).get("message",{}),status
def openalex(doi, cache):
    base="https://api.openalex.org/works/https://doi.org/"+urllib.parse.quote(doi,safe="/:")
    token=os.getenv("OPENALEX_API_KEY","").strip()
    if token:base += "?api_key="+urllib.parse.quote(token)
    d,status=get_json(base,cache,"oa")
    return d or {},status
def safe_title(obj):
    if isinstance(obj, list): return str(obj[0] if obj else "")
    return str(obj or "")
def authors_cr(c):
    return "; ".join(" ".join([x.get("given",""),x.get("family","")]).strip() for x in c.get("author",[])[:12])
def verify(row,cache):
    doi=normalise_doi(row.get("doi") or row.get("doi_if_transcribed"))
    result=dict(row);result["normalized_doi"]=doi
    if not doi or not DOI_RE.match(doi) or doi.endswith(("/",".","-")):
        result.update(identity_gate="INVALID_OR_MISSING_DOI",crossref_status="",openalex_status="")
        return result
    c,cs=crossref(doi,cache);o,os_=openalex(doi,cache)
    result.update(crossref_status=cs,openalex_status=os_,crossref_title=safe_title(c.get("title")),crossref_authors=authors_cr(c),
                  publisher=c.get("publisher",""),journal=safe_title(c.get("container-title")),article_type=c.get("type",""),
                  openalex_title=o.get("title",""),openalex_id=o.get("id",""),
                  oa_url=((o.get("best_oa_location") or {}).get("landing_page_url") or (o.get("best_oa_location") or {}).get("pdf_url") or ""),
                  oa_license=(o.get("best_oa_location") or {}).get("license","") or "",
                  source_doi=c.get("DOI",""))
    foundCR=normalise_doi(c.get("DOI",""))==doi
    foundOA=normalise_doi(o.get("doi",""))==doi
    result["identity_gate"]="DOI_MATCHED_BOTH_REGISTRIES" if foundCR and foundOA else ("DOI_CROSSREF_ONLY" if foundCR else ("DOI_OPENALEX_ONLY" if foundOA else "DOI_NOT_CONFIRMED"))
    result["claim_gate"]="NOT_REVIEWED"  # metadata alone cannot certify any manuscript scientific claim
    return result
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--input",required=True);ap.add_argument("--output",required=True);ap.add_argument("--cache",default=".citation_cache");ap.add_argument("--max",type=int,default=0)
    a=ap.parse_args();cache=pathlib.Path(a.cache);cache.mkdir(parents=True,exist_ok=True)
    with open(a.input,encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f))
    if a.max:rows=rows[:a.max]
    reports=[verify(r,cache) for r in rows]
    headers=list(dict.fromkeys(k for r in reports for k in r.keys()))
    pathlib.Path(a.output).parent.mkdir(parents=True,exist_ok=True)
    with open(a.output,"w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(reports)
    from collections import Counter
    print("rows",len(reports),"gates",dict(Counter(r.get("identity_gate","") for r in reports)))
if __name__=="__main__":main()
