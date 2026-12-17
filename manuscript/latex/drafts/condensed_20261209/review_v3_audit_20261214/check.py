from pathlib import Path
import csv, hashlib, subprocess, sys, re

A = Path(__file__).resolve().parent
D = A.parent
W = D.parents[3]
O = W.with_name("hea_v7")
B = D / "build/review_v3_20261214"
F = A / "PROTECTED_HASHES.csv"

def sha(p):
    with p.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def paths():
    with (D / "review_v2_audit_20261210/PROTECTED_HASH_CHECK.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            k = r["path"]
            if k.startswith("review:sections/0") and not k.startswith("review:sections/01"):
                continue
            yield k, D / k[7:] if k.startswith("review:") else O / k
    for p in sorted((D / "build/review_v2_20261210").glob("*.pdf")):
        yield "review:" + p.relative_to(D).as_posix(), p

def check():
    after = sys.argv[1] == "after"
    status = subprocess.check_output(["git","status","--porcelain","-z"],cwd=O)
    B.mkdir(exist_ok=True,parents=True)
    if after:
        assert status == (B/"status.before").read_bytes()
        before = {r["path"]:r["before"] for r in csv.DictReader(F.open(encoding="utf-8"))}
    else:
        assert not F.exists()
        (B/"status.before").write_bytes(status)
    now = {k:sha(p) for k,p in paths()}
    if after:
        assert before == now
    with F.open("w",encoding="utf-8",newline="") as f:
        w = csv.writer(f,lineterminator="\n")
        w.writerow(["path","before","after"])
        w.writerows((k,h,h if after else "") for k,h in now.items())
    print(len(now),sys.argv[1])

if __name__=="__main__":
    check()
