"""Integrate the pinned author attachment and audit the rebuilt citation order."""
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
LATEX = ROOT / "manuscript/latex"
INTRO = LATEX / "sections/01_introduction.tex"
RESULTS = LATEX / "sections/04_results_discussion.tex"
BIB = LATEX / "bib/references.bib"
KEYS = ["Jie2026_TiNStrengthDuctility", "He2022_FeCrNiMnAlCET",
        "Cui2025_FeCoNiCrMoNanoEutectic", "Cui2025_FeCoNiCrMoCET",
        "Jie2025_FeMnCoCrPorosity", "Wang2026_FeCoCrNiAlTiCrackMitigation"]
DOIS = ["10.1080/21663831.2026.2713459", "10.1016/j.surfcoat.2022.128851",
        "10.1016/j.surfcoat.2025.132601", "10.1016/j.jmrt.2025.08.234",
        "10.1016/j.surfcoat.2025.132396", "10.1016/j.surfcoat.2026.133851"]
CITE = re.compile(r"\\cite\w*(?:\[[^\]]*\])*\{([^}]+)\}")


def sha(p):
    with p.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def read(p):
    return p.read_text(encoding="utf-8")


def csvout(name, header, rows):
    with (OUT / name).open("w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([header, *rows])


def entries(text):
    blocks = re.split(r"(?m)(?=^@\w+\s*\{)", text)
    result = {}
    for b in blocks:
        key = re.match(r"@\w+\s*\{([^,]+),", b)
        if key:
            key = key[1].strip()
            assert key not in result, key
            doi = re.search(r'(?im)^\s*doi\s*=\s*[\{"]([^"\}]+)', b)
            result[key] = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", doi[1].strip().lower()) if doi else ""
    assert not [d for d,n in Counter(filter(None,result.values())).items() if n > 1]
    return result


def apply(attachment, temp):
    blocks = re.findall(r"```latex\n(.*?)\n```", read(attachment), re.S)
    assert len(blocks) == 8, len(blocks)
    new_intro, sigma_anchor, sigma, dendrites, interdiffusion, a_growth, hard_old, hard_new = blocks
    current = {p: p.read_bytes() for p in (INTRO, RESULTS, BIB)}
    intro, results, bib = [current[p].decode() for p in (INTRO, RESULTS, BIB)]
    bibliography = entries(bib)
    assert not set(KEYS) & bibliography.keys() and not set(DOIS) & set(bibliography.values())

    def replace(text, old, new):
        assert text.count(old) == 1, old[:100]
        return text.replace(old, new, 1)

    def paragraph(text, start):
        items = [line for line in text.splitlines() if line.startswith(start)]
        assert len(items) == 1, start
        return items[0]
    ianchor = "激光熔覆利用高能激光使送入的合金材料与基板表层局部熔化"
    sanchor = "除力学响应外，四组材料的相结构也表现出共同特征"
    danchor = r"Fig.~\ref{fig:alloy_d_microstructure_fracture_eds}(a) 显示 D"
    aanchor = r"Fig.~\ref{fig:alloy_a_microstructure_fracture_eds}(a) 显示 A"
    hanchor = r"这一变形特征在 Fig.~\ref{fig:validation_evidence_heatmap}(c) 的拉伸曲线中得到进一步体现。A 在达到 665.19 MPa"
    old_s = paragraph(results, sanchor)
    new_s = replace(old_s, sigma_anchor, sigma_anchor + sigma)
    old_d = paragraph(results, danchor)
    split = "相邻主体之间形成狭长而曲折的枝晶间蚀刻轮廓。"
    linebreak = "\r\n" if "\r\n" in results else "\n"
    new_d = replace(old_d, split, split + dendrites + linebreak*2)
    old_sn = re.search(r"MnFeCoNiCu 多主元合金的原位同步辐射衍射结果显示.*?\\cite\{Schneiderman2021_InSituMnFeCoNiCu\}。", old_d)[0]
    new_d = replace(new_d, old_sn, interdiffusion)
    old_a = paragraph(results, aanchor)
    a_sentence = "但其高倍图中还呈现出丰富的枝晶内部细尺度组织特征。"
    new_a = replace(old_a, a_sentence, a_sentence + a_growth)
    old_h = paragraph(results, hanchor)
    new_h = replace(old_h, hard_old, hard_new)
    new_results = results
    for old, new in [(old_s,new_s),(old_d,new_d),(old_a,new_a),(old_h,new_h)]:
        new_results = replace(new_results, old, new)
    old_intro = paragraph(intro, ianchor)
    new_intro_file = replace(intro, old_intro, new_intro)
    meta = []
    new_entries = []
    for i, (key, doi) in enumerate(zip(KEYS,DOIS), 1):
        m = json.loads(read(temp / f"{i}.json"))["message"]
        assert m["DOI"].lower() == doi
        authors = [(a["family"],a["given"]) for a in m["author"]]
        if i == 2:
            # Deposit interchanges the name fields for every author of this article.
            authors = [(given, family) for family, given in authors]
        assert ("Miao", "Xiaojin") in authors
        title = re.sub(r"(Fe50Mn30Co10Cr10|Ti6Al4V|FeCoCrNiAl0\.5Ti0\.5|FeCrNiMnAl|FeCoNiCrMo|FeMnCoCr|HEAs|TiN)",
                       r"{\1}", m["title"][0])
        page = (m.get("page") or m["article-number"]).replace("-", "--")
        journal = m["container-title"][0].replace("&", r"\&")
        fields = {"author":" and ".join(f"{last}, {first}" for last,first in authors),
                  "title":title,"journal":journal,"year":str(m["published"]["date-parts"][0][0]),
                  "volume":m["volume"],"number":m.get("issue"),"pages":page,"doi":doi}
        new_entries.append("@article{" + key + ",\n" + "\n".join(
            f"  {f} = {{{v}}}," for f,v in fields.items() if v) + "\n}")
        meta.append((key,doi,m["title"][0],fields["author"],journal,fields["year"],m["volume"],fields["number"],page))
    assert entries(bib + "\n\n" + "\n\n".join(new_entries)) == bibliography | dict(zip(KEYS,DOIS))
    fls = temp.parent / "hea_title_20261201/main_title_qa.fls"
    protected = {LATEX / s[8:] for s in read(fls).splitlines() if s.startswith("INPUT ./") and
                 Path(s).suffix in {".tex",".png",".pdf",".jpg",".sty"}}
    protected -= current.keys()
    hashes = {p:sha(p) for p in protected}
    for p, new in [(INTRO,new_intro_file),(RESULTS,new_results)]:
        (temp / (p.name + ".before")).write_bytes(current[p])
        p.write_bytes(new.encode())
    (temp / "references.bib.before").write_bytes(current[BIB])
    BIB.write_bytes(current[BIB] + ("\n\n" + "\n\n".join(new_entries) + "\n").encode())
    assert all(sha(p)==h for p,h in hashes.items())
    for p, new in [(INTRO,new_intro_file),(RESULTS,new_results)]:
        assert p.read_bytes()==new.encode()
    assert BIB.read_bytes().startswith(current[BIB])
    intro_ct, result_ct = (Counter(k.strip() for group in CITE.findall(s) for k in group.split(","))
                           for s in (new_intro_file,new_results))
    assert [(intro_ct[k],result_ct[k]) for k in KEYS] == [(0,2),(0,1),(0,1),(0,1),(1,0),(1,0)]
    for p, before, after in [(INTRO,intro,new_intro_file),(RESULTS,results,new_results)]:
        c1,c2 = [Counter(k.strip() for group in CITE.findall(s) for k in group.split(",") if k.strip() not in KEYS)
                 for s in (before,after)]
        assert c1 == c2, p
    (OUT/"REVISED_PARAGRAPHS_ZH.md").write_text("# 五处修改后完整正文\n\n" + "\n\n".join(
        f"## {i}. {label}\n\n{txt}" for i,(label,txt) in enumerate(
            zip(("引言第四段","相结构及 T4","D 的凝固组织与 EDS（分为两段）","A 的凝固组织","A 的屈服后承载"),
                (new_intro,new_s,new_d,new_a,new_h)),1))+"\n",encoding="utf-8")
    csvout("REFERENCE_METADATA.csv",("key","doi","title","authors","journal","year","volume","issue","pages_or_article"),meta)
    csvout("CITATION_COUNT_AUDIT.csv",("key","doi","introduction","section_4_5","total"),
           [(k,d,intro_ct[k],result_ct[k],intro_ct[k]+result_ct[k]) for k,d in zip(KEYS,DOIS)])
    csvout("PROTECTED_HASHES.csv",("path","before","after"),[(p.relative_to(ROOT).as_posix(),h,sha(p)) for p,h in sorted(hashes.items())])
    print(f"Five local edits; six unique DOIs; seven citation uses; {len(hashes)} protected inputs unchanged.")


def number_audit(temp):
    def nums(p):
        return {k:int(n) for k,n in re.findall(r"\\bibcite\{([^}]+)\}\{\{(\d+)\}",read(p))}
    prior = temp.parent/"hea_title_20261201/main_title_qa.aux"
    aux = temp/"main_miao_qa.aux"
    old,new = nums(prior),nums(aux)
    citations = [k.strip() for c in re.findall(r"(?m)^\\citation\{([^}]+)\}",read(aux)) for k in c.split(",")]
    assert len(old)==76 and len(new)==82 and set(new)-set(old)==set(KEYS)
    assert list(dict.fromkeys(citations)) == sorted(new,key=new.get)
    assert [k for k in sorted(new,key=new.get) if k in KEYS] == [KEYS[i] for i in (4,5,2,1,0,3)]
    counts = Counter(citations)
    places = {}
    for p in sorted((LATEX/"sections").glob("*.tex")):
        s = ""
        n = 0
        for para in re.split(r"\n\s*\n",read(p)):
            h = re.search(r"\\(?:sub)?section\{([^}]+)\}",para)
            if h:
                s = h[1]
                n = 0
            elif CITE.search(para) or para.strip():
                n += 1
            for group in CITE.findall(re.sub(r"(?m)(?<!\\)%.*","",para)):
                for k in group.split(","):
                    places.setdefault(k.strip(), f"{s} / source block {n}")
    assert set(KEYS) <= places.keys()
    bib = entries(read(BIB))
    csvout("CITATION_ORDER_AUDIT.csv",("old","new","key","doi","first_section_block","uses","added"),
           [(old.get(k), n, k, bib[k],places.get(k,"See active TeX / aux"),counts[k],k in KEYS)
            for k,n in sorted(new.items(),key=lambda row:row[1])])
    print([(k,new[k],counts[k]) for k in KEYS])


if __name__ == "__main__":
    tmp = Path(sys.argv[2])
    if sys.argv[1] == "apply":
        apply(Path(sys.argv[3]),tmp)
    else:
        number_audit(tmp)
