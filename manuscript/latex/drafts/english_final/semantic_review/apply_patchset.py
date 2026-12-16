"""Apply a reviewed JSON patchset to the English integration copy only."""
from collections import Counter
import csv
import difflib
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

HERE=Path(__file__).resolve().parent
D=HERE.parent
ROOT=D.parents[3]
BASE="12fb90b7211e5437eea43d087500fcbd5b75678f"
TITLE=r"\\begin\{abstract\}.*?\\end\{abstract\}"


def git(*args):
    return subprocess.check_output(["git",*args],cwd=ROOT)


def match_count(s,sub):
    return s.count(sub)


def stats(s):
    words=("while","whereas","further","significantly","significant","remarkably","dramatically","markedly","substantially",
           "approximately","deformation compatibility","damage accommodation","dislocation storage","elemental partitioning",
           "solidification substructure","applicability domain")
    plain=re.sub(r"(?<!\\)%[^\n]*","",s).replace("applicability-domain","applicability domain")
    return {x:len(re.findall(r"\b"+re.escape(x)+r"s?\b",plain,re.I)) for x in words}


def protected(before,after):
    for cmd in ("cite","label","input","includegraphics"):
        pat=rf"\\{cmd}(?:\[[^\]]*\])?\{{[^}}]*\}}"
        assert re.findall(pat,before)==re.findall(pat,after),cmd
    ref=r"\\(?:eq)?ref\{[^}]+\}"
    assert Counter(re.findall(ref,before))==Counter(re.findall(ref,after)),"reference multiset"
    env=r"(\\begin\{(equation\*?|align\*?|table\*?|figure\*?)\}.*?\\end\{\2\})"
    assert re.findall(env,before,re.S)==re.findall(env,after,re.S),"scientific environments"
    num=r"(?<![A-Za-z\d])\d+(?:\.\d+)?"
    assert Counter(re.findall(num,before))==Counter(re.findall(num,after)),"numeric tokens"


def main():
    data=Path(sys.argv[1]).read_bytes()
    j=json.loads(data.decode("utf-8-sig"))
    assert j["translation_snapshot"]=="749f3e328d1a460556bd422c80b2d39027cdbeb7"
    assert j["locked_chinese_source"]=="39d7e0d5639596a597c328e692441282575266b4"
    with (D/"SOURCE_MAPPING.tsv").open(encoding="utf8") as f:
        mapping={r["source"]:r["destination"] for r in csv.DictReader(f,delimiter="\t")}
    targets={mapping[file["path"]] for file in j["files"]}|{"main_elsevier.tex"}
    was={p:(D/p).read_text(encoding="utf8") for p in sorted(targets)}
    now=dict(was)
    rec=[]
    staged=[]
    for f in j["files"]:
        src=f["path"]
        rev=j["translation_snapshot"]+":"+src
        blob=git("rev-parse",rev).decode().strip()
        assert blob==f["expected_blob_sha"],src
        original=git("show",rev).decode()
        for index,item in enumerate(f["replacements"],1):
            assert original.count(item["before"])==1,(src,index)
            staged.append((src,blob,index,mapping[src],item))
    for index,item in enumerate(j["latest_approved_abstract_proposals"],1):
        staged.append(("author-approved integration abstract",git("rev-parse",BASE+":"+
            (D/"abstract_approved.tex").relative_to(ROOT).as_posix()).decode().strip(),index,"main_elsevier.tex",item))
    for src,blob,i,p,item in staged:
        old,new=item["before"],item["after"]
        s=now[p]
        a,b=(match_count(s,x) for x in (old,new))
        status="unmatched"
        if a==1 and b==0:
            now[p]=s.replace(old,new,1);status="applied"
        elif a==0 and b==1:
            status="already_present"
        else:
            print("unmatched",src,i,a,b,repr(old))
        rec.append([src,blob,i,p,item.get("category","abstract"),status,old,new])
    print(Counter(r[5] for r in rec),hashlib.sha256(data).hexdigest())
    for p in was:
        try:
            protected(was[p],now[p])
        except AssertionError as e:
            print("PARITY",p,e)
            raise
    if "--apply" not in sys.argv:return
    assert not any(r[5]=="unmatched" for r in rec)
    for p in now:
        active=re.sub(r"(\\externaldocument\[[^]]+\]\{drafts/english_final/build/)(HEA_v7_english(?:_SI)?\})",
                      r"\1semantic_review/\2",now[p])
        (D/p).write_bytes(active.encode())
    with (HERE/"PATCH_COMPARISON.tsv").open("w",newline="",encoding="utf8") as f:
        w=csv.writer(f,delimiter="\t")
        w.writerow(["source","blob","index","destination","category","status","before","after"])
        w.writerows(rec)
    diff="".join("".join(difflib.unified_diff(was[p].splitlines(True),now[p].splitlines(True),
            "a/"+p,"b/"+p)) for p in was)
    (HERE/"SEMANTIC_TEXT.diff").write_bytes(diff.encode())
    (HERE/"SEMANTIC_STATS.json").write_text(json.dumps({"patch_sha256":hashlib.sha256(data).hexdigest(),
        "before":stats("\n".join(was.values())),"after":stats("\n".join(now.values()))},indent=2)+"\n",encoding="utf8")
    (HERE/"abstract_semantic_review.tex").write_bytes(re.search(TITLE,now["main_elsevier.tex"],re.S)[0].encode()+b"\n")


if __name__=="__main__":
    main()
