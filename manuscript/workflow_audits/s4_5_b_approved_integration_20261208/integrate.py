"""Integrate the pinned author handoff without altering surrounding bytes."""
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
LATEX = ROOT / "manuscript/latex"
BASE = "792253b51dd93918b744a69717b2f6f085f1ef39"
HANDOFF = "c390bfe263c233acd682a5642373dab5fefc08ee"
SKILL = "local_skills/hea-v7-s45-composition-mechanism/"
RES = LATEX / "sections/04_results_discussion.tex"
BIB = LATEX / "bib/references.bib"
FIG = LATEX / "figures/sem/B/bcombo.png"

def git(*args):
    return subprocess.check_output(["git","-c","http.sslBackend=openssl","-c","http.version=HTTP/1.1",*args],cwd=ROOT)

def blob(c,p):
    return git("show",f"{c}:{p}")

def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def rows(name,header,data):
    with (OUT/name).open("w",encoding="utf-8",newline="") as f:
        csv.writer(f).writerows([header,*data])

def apply(temp):
    parent = "6e50a05947a56fc09d0dac8db103cad360723509"
    pfx = OUT.relative_to(ROOT).as_posix()
    resources = ["README.md","B_APPROVED_ZH.md","B_NEW_REFERENCE.bib","SOURCE_TRACE_MAP.csv"]
    skill = [SKILL+p for p in ("SKILL.md","references/chinese_style_and_citations.md","references/mechanism_claim_citation_examples.md")]
    imports = {p:blob(HANDOFF,p) for p in [*(pfx+"/"+n for n in resources),*skill]}
    for p in skill:
        if (ROOT/p).exists():
            existing=(ROOT/p).read_bytes().replace(b"\r\n",b"\n")
            unchanged=git("ls-tree",parent,"--",p)
            assert existing==imports[p] or (unchanged and existing==blob(parent,p)),p
    paras = imports[pfx+"/B_APPROVED_ZH.md"].decode().strip().split("\n\n")
    assert len(paras)==9
    before=RES.read_bytes(); bib=BIB.read_bytes()
    current=bib.decode("utf-8-sig")
    entries={}
    for entry in re.split(r"(?m)(?=^@\w+\s*\{)",current):
        k=re.match(r"@\w+\s*\{([^,]+)",entry)
        d=re.search(r"(?im)^\s*doi\s*=\s*\{([^}]+)",entry)
        if k:
            assert k[1] not in entries
            entries[k[1]]=re.sub(r"^https?://(?:dx\.)?doi\.org/","",d[1].lower().strip()) if d else ""
    doi="10.1016/j.addma.2021.101914"
    keys=[k for k,v in entries.items() if v==doi]
    assert len(keys)<=1
    newkey="Choo2021_LPBF316LFracture"
    bib_after=bib if keys else bib+b"\n\n"+imports[pfx+"/B_NEW_REFERENCE.bib"]
    if not keys:
        assert newkey not in entries
        entries[newkey]=doi
    cite_list=[c for p in paras for c in re.findall(r"\\cite\{([^}]+)\}",p)]
    uses=[k for c in cite_list for k in c.split(",")]
    assert len(cite_list)==10 and len(set(uses))==10 and len(uses)==11
    fmt=[
        ("Fe₂₅Co₁₉Ni₂₃Cr₂₃Al₄Ti₆",r"Fe\(_{25}\)Co\(_{19}\)Ni\(_{23}\)Cr\(_{23}\)Al\(_4\)Ti\(_6\)"),
        ("Fig. 12",r"Fig.~\ref{fig:alloy_b_microstructure_fracture_eds}"),
        ("Fig. 9",r"Fig.~\ref{fig:validation_evidence_heatmap}"),
        ("T₁",r"\(T_1\)"),("T₃",r"\(T_3\)"),("MJ/m³",r"MJ/m\(^3\)"),
        ("±",r"\(\pm\)"),("%",r"\%"),("–","--"),
    ]
    if keys and keys[0]!=newkey: fmt.append((newkey,keys[0]))
    converted=[]
    for p in paras:
        q=p
        for a,b in fmt:q=q.replace(a,b)
        reverse=q
        for a,b in reversed(fmt):reverse=reverse.replace(b,a)
        assert p==reverse
        converted.append(q)
    fig=re.search(rb"```latex\n(.*?)\n```",imports[pfx+"/README.md"],re.S)[1].decode()
    line=next(s for s in fig.splitlines() if s.startswith(r"\includegraphics"))
    fig=fig.replace(line,r"\IfFileExists{figures/sem/B/bcombo.png}{"+line+"}{%\n"
                    r"  \PackageWarningNoLine{hea-v7}{Alloy B review image missing; author asset confirmation pending}}")
    assert FIG.is_file()
    eol=b"\r\n" if b"\r\n" in before else b"\n"
    mark=re.search(rb"(?m)^% TODO\(S4\.5-B\):[^\r\n]*",before)[0]
    inserted="\n\n".join(converted[:2]+[fig]+converted[2:])
    insert_bytes=inserted.encode().replace(b"\n",eol)
    after=before.replace(mark,insert_bytes,1)
    assert after.replace(insert_bytes,mark,1)==before
    temp.mkdir(exist_ok=True)
    fls=temp.parent/"hea_miao_20261202/main_miao_qa.fls"
    protected={LATEX/s[8:] for s in fls.read_text(encoding="utf-8").splitlines() if s.startswith("INPUT ./") and
               Path(s).suffix in {".tex",".png",".pdf",".sty",".bib"}}
    protected|={FIG}
    protected-={RES,BIB}
    snapshot={p:sha(p) for p in protected}
    for p,b in imports.items():
        path=ROOT/p
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(b)
    (temp/"results.before").write_bytes(before)
    (temp/"references.before").write_bytes(bib)
    RES.write_bytes(after)
    BIB.write_bytes(bib_after)
    assert RES.read_bytes().replace(insert_bytes,mark,1)==before
    assert BIB.read_bytes().startswith(bib)
    assert all(sha(p)==h for p,h in snapshot.items())
    rows("PROTECTED_HASH_CHECK.csv",("path","before","after"),[(str(p.relative_to(ROOT)),h,sha(p)) for p,h in sorted(snapshot.items())])
    examples=imports[skill[-1]].decode()
    locators=[("Kaspar","Prior handoff: Ti series/solidification; exact locator pending","External composition/process comparison"),
              ("Varvenne","FCC random solid-solution theory","Mismatch and elastic effects are proxies"),
              ("He2022","Figs. 7–9 (Dec. 2 author evidence map)","External solidification model"),
              ("Schneiderman","Figs. 4/6, phase evolution and diffusion discussion","Mn/Cu analogue only"),
              ("Liu2023","p.11 Fig.11 discussion","External cell-scale analogue"),
              ("Fan","Hardness–strength relationship; exact locator pending","Not direct B measurement"),
              ("Guo","Figs.3–4","Dislocation behavior in source alloy only"),
              ("Zhao","Hardening discussion; exact locator pending","External post-yield analogue"),
              ("Choo","§4.4.1.2, OSTI accepted manuscript","LPBF 316L; not B crack origin"),
              ("Pardoen","Void-coalescence model","Theoretical mechanism; no B void history")]
    rows("CITATION_AUDIT.csv",("key","doi","uses","source_locator","scope","verification"),
         [(k,entries[keys[0] if keys and k==newkey else k],uses.count(k),
           next(x[1] for x in locators if k.startswith(x[0])),next(x[2] for x in locators if k.startswith(x[0])),
           "Publisher/accepted manuscript identity and previously reviewed results" if k==newkey
           else "Existing BibTeX and author/previous review: no new independent full-text verification")
          for k in dict.fromkeys(uses)])
    print(f"9/9 exact normalized paragraphs; 10 groups, 11 uses, 10 keys; {len(snapshot)} protected inputs; image {sha(FIG)}")

if __name__=="__main__":
    apply(Path(sys.argv[1]))
