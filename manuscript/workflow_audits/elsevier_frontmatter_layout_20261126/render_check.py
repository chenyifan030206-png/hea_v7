"""Render baseline and candidate pages, compare pixels and inventory changed pages."""
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

out = Path(__file__).resolve().parent
tmp = Path(sys.argv[1])
stem = "main_frontmatter_qa"
new = tmp / (stem + ".pdf")


def render(source, prefix, resolution, first, last, single=False):
    subprocess.run(["pdftoppm", "-f", str(first), "-l", str(last), "-r", str(resolution),
                    "-png", *(["-singlefile"] if single else []), str(source), str(prefix)], check=True)


render(new, out / "FRONTMATTER_AFTER", 200, 1, 1, True)
before = Image.open(out / "FRONTMATTER_BEFORE.png").convert("RGB")
after = Image.open(out / "FRONTMATTER_AFTER.png").convert("RGB")
comparison = Image.new("RGB", (before.width + after.width + 20, max(before.height, after.height)+30), "white")
draw = ImageDraw.Draw(comparison)
draw.text((12, 8), "Before: physical page 3", fill="black")
draw.text((before.width+30, 8), "After: physical page 1", fill="black")
comparison.paste(before, (0, 30))
comparison.paste(after, (before.width+20, 30))
comparison.save(out / "FRONTMATTER_COMPARISON.png")
for name, source, a, b in [("old", tmp / "baseline.pdf", 3, 27), ("new", new, 1, 25)]:
    render(source, tmp / name, 60, a, b)
    subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", str(source), str(tmp / (name+".txt"))], check=True)

old_pages = sorted(tmp.glob("old-*.png"))
new_pages = sorted(tmp.glob("new-*.png"))
assert len(old_pages) == len(new_pages) == 25
sheet = Image.new("RGB", (1250, 1825), "white")
draw = ImageDraw.Draw(sheet)
identical = []
for i, (a, b) in enumerate(zip(old_pages, new_pages), start=1):
    one, two = [Image.open(path).convert("RGB") for path in (a, b)]
    if not ImageChops.difference(one, two).getbbox():
        identical.append(i)
    two.thumbnail((235, 334))
    x, y = ((i-1) % 5)*250, ((i-1)//5)*365
    sheet.paste(two, (x, y+22))
    draw.text((x+5, y+5), f"Page {i:02d}", fill="black")
sheet.save(out / "FULL_PDF_CONTACT_SHEET.png")
for name, source in [("old", tmp / "baseline.pdf"), ("new", new)]:
    pages = (tmp / (name+".txt")).read_text(encoding="utf-8").split("\f")
    stream = subprocess.check_output(["pdftotext", "-raw", "-enc", "UTF-8", str(source), "-"]).decode().replace("\r\n", "\n")
    labels = [int(i) for i in re.findall(r"^\s*\[(\d+)\]\s+\S", stream.rsplit("\nReferences\n", 1)[1], re.M)]
    assert labels == list(range(1, 77)), (name, labels)
    print(name, "reference list 1-76; page text counts:",
          [len(re.sub(r"\s+", "", page)) for page in pages if page.strip()])
print("Pixel-identical pages (new physical numbering):", identical)
print("Changed pages:", [i for i in range(1, 26) if i not in identical])
