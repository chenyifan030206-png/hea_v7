"""Read-only manuscript identity inventory and B evidence extraction."""
import csv
import hashlib
import io
import re
import subprocess
import unicodedata
from collections import defaultdict
from pathlib import Path

import bibtexparser
from xml.etree import ElementTree as ET
from zipfile import ZipFile

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
BASE = "15b6bae04ac95c8ba6a272c75f63bd3080f2b9b0"
RECENT = "792253b51dd93918b744a69717b2f6f085f1ef39"
SKILL = "a970362cd80de5a70f08e9a8a4c5cd331f541863"
LATEX = "manuscript/latex/"
TOKEN = re.compile(r"\\(?:(input|include)\{([^}]+)\}|(cite\w*)\*?(?:\s*\[[^\]]*\])*\s*\{([^}]+)\})")

def git(*args):
    return subprocess.check_output(["git","-c","http.proxy=","-c","http.sslBackend=openssl",*args],cwd=ROOT)

def get(ref,p):
    return git("show",f"{ref}:{p}") if ref else (ROOT/p).read_bytes()

def rows(name, header, data):
    with (OUT/name).open("w",encoding="utf-8",newline="") as f:
        csv.writer(f).writerows([header,*data])

def doi(s):
    return re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)","",s.strip().lower()).rstrip(".,;")

def title(s):
    return "".join(c for c in unicodedata.normalize("NFKC",s).lower() if c.isalnum())

def extract(ref):
    seen=set()
    uses=defaultdict(list)
    def walk(p,heading="Frontmatter"):
        assert p not in seen,p
        seen.add(p)
        text=get(ref,p).decode("utf-8-sig")
        text=re.sub(r"(?m)(?<!\\)%.*$","",text)
        for j,para in enumerate(re.split(r"\n\s*\n",text),1):
            heading=(re.findall(r"\\(?:sub)?section\{([^}]+)\}",para) or [heading])[-1]
            for m in TOKEN.finditer(para):
                if m[1]:
                    q=LATEX+m[2]
                    walk(q if q.endswith(".tex") else q+".tex",heading)
                else:
                    start=max(para.rfind("。",0,m.start()),para.rfind("\n",0,m.start()))+1
                    claim=para[start:m.start()].strip().rstrip("~")
                    for k in m[4].split(","):
                        uses[k.strip()].append((heading,f"{p}:block {j}",claim))
    walk(LATEX+"main_elsevier.tex")
    bib=bibtexparser.loads(get(ref,LATEX+"bib/references.bib").decode("utf-8-sig")).entries
    assert len({e["ID"] for e in bib})==len(bib)
    assert set(uses)<={e["ID"] for e in bib}
    return bib,uses,seen

def intake():
    base, uses, _=extract(BASE)
    new, uses_new,_=extract(RECENT)
    local, uses_local, dependencies=extract(None)
    merged={e["ID"]:e for b in (base,new,local) for e in b}
    regular=("cite_key","DOI","normalized_DOI","title","normalized_title","authors","journal","year",
             "active_citation","cited_sections","cited_paragraphs","cited_claims","existing_fulltext_path","source_commit","source_location")
    inventory=[]
    for k,e in merged.items():
        u=list(dict.fromkeys(uses[k]+uses_new[k]+uses_local[k]))
        refs=";".join(r for r,v in ((BASE,uses),(RECENT,uses_new),("local",uses_local)) if v[k])
        inventory.append((k,e.get("doi",""),doi(e.get("doi","")),e.get("title",""),title(e.get("title","")),
                          e.get("author",""),e.get("journal",""),e.get("year",""),bool(u),
                          "; ".join(dict.fromkeys(v[0] for v in u)), "; ".join(dict.fromkeys(v[1] for v in u)),
                          " | ".join(dict.fromkeys(v[2] for v in u)),"",refs,LATEX+"bib/references.bib"))
    rows("EXISTING_CITATION_REGISTRY.csv",regular,inventory)
    rows("EXCLUDED_ALREADY_CITED.csv",regular,[r for r in inventory if r[8]])
    rows("EXISTING_BIB_UNUSED.csv",regular,[r for r in inventory if not r[8]])
    rows("BASELINE_COUNTS.csv",("version","bib_entries","active_keys","tex_files"),
         [(r,len(b),sum(bool(x) for x in u.values()),len(s)) for r,(b,u,s) in
          [(BASE,extract(BASE)),(RECENT,extract(RECENT)),("local",extract(None))]])
    t=get(BASE,LATEX+"sections/04_results_discussion.tex").decode()
    for alloy in ("D","A"):
        first=t.index("\n"+alloy+" 作为")
        last=t.find("\nA 作为",first+1) if alloy=="D" else len(t)
        keys={k.strip() for m in TOKEN.finditer(t[first:last]) if m[3] for k in m[4].split(",")}
        print(alloy,sorted(keys))
    bfiles=[p for p in (ROOT/(LATEX+"figures/sem/B")).iterdir() if p.is_file()]
    rawfiles=list((ROOT/(LATEX+"exp")).glob("**/B2-*.tif"))
    docs=list((ROOT/(LATEX+"exp")).glob("**/Element*.docx"))
    for p in docs:
        with ZipFile(p) as z:
            doc=ET.fromstring(z.read("word/document.xml"))
        for row in doc.findall(".//{*}tr"):
            cells=[" ".join(t.text or "" for t in c.findall(".//{*}t")) for c in row.findall("{*}tc")]
            if any(re.search(r"29[.,]32|16[.,]65|23[.,]76|7[.,]97",c) for c in cells):
                print("EDS",p.relative_to(ROOT),cells)
    paths={ROOT/p for p in dependencies}|set(bfiles+rawfiles+docs)|{ROOT/(LATEX+"bib/references.bib"),ROOT/(LATEX+"main_elsevier.pdf")}
    rows("PROTECTED_HASH_CHECK.csv",("path","before_sha256","after_sha256"),
         [(p.relative_to(ROOT).as_posix(),digest(p),"") for p in sorted(paths)])
    print((OUT/"BASELINE_COUNTS.csv").read_text(encoding="utf-8"))

def digest(path):
    with path.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()

def verify():
    p=OUT/"PROTECTED_HASH_CHECK.csv"
    with p.open(encoding="utf-8") as f: old=list(csv.DictReader(f))
    out=[]
    for r in old:
        h=digest(ROOT/r["path"])
        assert h==r["before_sha256"],r["path"]
        out.append((r["path"],h,h))
    rows(p.name,("path","before_sha256","after_sha256"),out)

if __name__=="__main__":
    import sys
    (verify if "verify" in sys.argv else intake)()
