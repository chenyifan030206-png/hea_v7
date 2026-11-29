"""Compare the rebuilt PDF with the protected V2 baseline."""
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

from integrate_v3 import AUDIT, BASE_AUDIT, BASE_PDF_SHA, PDF, ROOT, V3, sha

qa = Path(sys.argv[1])
pdf = qa / "main_abstract_v3_qa.pdf"
baseline = ROOT / PDF
assert sha(baseline) == BASE_PDF_SHA


def command(*args):
    return subprocess.check_output(args).decode("utf-8").replace("\r\n", "\n")


def page_count(path):
    return int(re.search(rb"(?m)^Pages:\s*(\d+)", subprocess.check_output(["pdfinfo", path]))[1])


pages = page_count(pdf)
print(f"Pages: {page_count(baseline)} -> {pages}; PDF SHA-256: {sha(pdf)}")
for name, path in [("baseline", baseline), ("v3", pdf)]:
    raw = command("pdftotext", "-raw", "-enc", "UTF-8", path, "-")
    bib = raw.rsplit("\nReferences\n", 1)[1]
    assert [int(n) for n in re.findall(r"(?m)^\s*\[(\d+)\]\s+\S", bib)] == list(range(1, 77))
    subprocess.run(["pdftoppm", "-r", "55", "-png", path, qa / name], check=True)
subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-r", "200", "-png", "-singlefile", pdf,
                AUDIT / "ABSTRACT_V3_FIRST_PAGE"], check=True)
first = command("pdftotext", "-raw", "-f", "1", "-l", "1", "-enc", "UTF-8", pdf, "-")
for token in ["ARTICLE INFO", "ABSTRACT", "高熵合金", "机器学习", "激光熔覆", "多目标筛选",
              "不锈钢", "0.932", "相协调。", "Introduction"]:
    assert token.replace(" ", "") in re.sub(r"\s+", "", first), token
rendered = first.split("\nABSTRACT\n", 1)[1].split("\n1. Introduction", 1)[0]
approved = (ROOT / V3).read_text(encoding="utf-8").split("\n## Abstract\n", 1)[1]
def plain(text):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", text))
assert plain(rendered) == plain(approved)
print("Complete first-page extracted abstract matches V3 after whitespace and Unicode normalization.")
old = sorted(qa.glob("baseline-*.png"))
new = sorted(qa.glob("v3-*.png"))
assert len(new) == pages
sheet = Image.new("RGB", (1250, ((pages+4)//5)*365), "white")
draw = ImageDraw.Draw(sheet)
identical = []
for i, path in enumerate(new):
    im = Image.open(path).convert("RGB")
    if i < len(old) and not ImageChops.difference(im, Image.open(old[i]).convert("RGB")).getbbox():
        identical.append(i+1)
    im.thumbnail((235, 334))
    x, y = (i % 5)*250, (i // 5)*365
    draw.text((x+5, y+5), f"Page {i+1:02d}", fill="black")
    sheet.paste(im, (x, y+22))
sheet.save(AUDIT / "ABSTRACT_V3_FULL_PDF_CONTACT_SHEET.png")
print("Pixel-identical pages at QA resolution:", identical)
checks = [r"Overfull \\hbox", r"Underfull \\hbox", r"Overfull \\vbox", r"Underfull \\vbox",
          "contains only floats", "Unknown CJK family", "Missing character",
          r"undefined (?:references|citations)|multiply.defined|Fatal error|File .* not found"]
for pattern in checks:
    counts = [len(re.findall(pattern, path.read_text(encoding="utf-8", errors="replace"), re.I))
              for path in [BASE_AUDIT / "main_frontmatter_qa.log", pdf.with_suffix(".log")]]
    print(pattern, *counts, sep=" | ")
