#!/usr/bin/env python3
"""Batch comparison of Chinese scientific-writing samples.

Example:
  python analyze_chinese_style.py --file thesis.pdf --label Master --pages 90-99 \
      --file chapter.docx --label Undergraduate --out corpus_metrics.json

This tool reports descriptive heuristics, NOT AI authorship scores.
"""
import argparse
import json
import re
import statistics
from pathlib import Path


def pages_from_range(value):
    if not value:
        return None
    pages = set()
    for item in value.split(","):
        if "-" in item:
            start, stop = [int(x) for x in item.split("-", 1)]
            if start < 1 or stop < start:
                raise ValueError("Invalid page range " + item)
            pages.update(range(start, stop + 1))
        else:
            i = int(item)
            if i < 1:
                raise ValueError("Page numbers start at 1")
            pages.add(i)
    return sorted(pages)


def load_text(path, pages=None):
    file = Path(path)
    suffix = file.suffix.lower()
    if suffix in (".txt", ".md", ".tex"):
        return file.read_text(encoding="utf-8-sig")
    if suffix == ".docx":
        from docx import Document
        return "\n".join(p.text for p in Document(str(file)).paragraphs)
    if suffix == ".pdf":
        import fitz
        with fitz.open(str(file)) as doc:
            selected = pages if pages is not None else list(range(1, len(doc) + 1))
            return "\n".join(doc[i - 1].get_text() for i in selected if 1 <= i <= len(doc))
    raise ValueError("Unsupported file extension: " + suffix)


def profile(text):
    text = re.sub(r"\s+", "", text)
    chinese = re.findall(r"[\u4e00-\u9fff]", text)
    lengths = [len(re.findall(r"[\u4e00-\u9fff]", s)) for s in re.split(r"[。！？]", text)]
    lengths = [n for n in lengths if n >= 5]
    patterns = {
        "figure_mentions": r"图\s*\d+(?:[-.]\d+)?",
        "formulaic_figure_intro": r"由图[^。]{0,18}(?:可知|可见|所示)|如图\d+[^。]{0,12}所示",
        "causal_由于": r"由于", "causal_因此": r"因此", "causal_导致": r"导致",
        "causal_使得": r"使得", "causal_这是由于": r"这是由于",
        "claim_表明": r"表明", "claim_说明": r"说明", "contrast_但是然而": r"但是|然而",
        "blanket_conclusion": r"综上所述|由此可见", "strong_terms": r"充分验证|完全证明|直接证明|必然",
        "colons": r"[：:]", "semicolons": r"[；;]",
    }
    counts = {name: len(re.findall(pattern, text)) for name, pattern in patterns.items()}
    total = len(chinese)
    return {
        "chinese_chars": total, "sentences": len(lengths),
        "avg_chinese_chars_per_sentence": round(statistics.mean(lengths), 2) if lengths else None,
        "median": statistics.median(lengths) if lengths else None,
        "p25": sorted(lengths)[int(0.25 * (len(lengths) - 1))] if lengths else None,
        "p75": sorted(lengths)[int(0.75 * (len(lengths) - 1))] if lengths else None,
        "sentence_gt_100zh": sum(n > 100 for n in lengths), "counts": counts,
        "per_1000_zh_chars": {k: round(v / (total or 1) * 1000, 2) for k, v in counts.items()},
        "interpretation": "Descriptive writing diagnostics only; PDF extraction and figure captions may affect counts."
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--file", action="append", required=True, help="Repeat for each document")
    ap.add_argument("--label", action="append", default=[], help="Repeat in the same order as --file")
    ap.add_argument("--pages", action="append", default=[], help="Optional 1-indexed PDF page range per file")
    ap.add_argument("--out", help="Output JSON path; prints to stdout if omitted")
    args = ap.parse_args()
    if len(args.label) > len(args.file) or len(args.pages) > len(args.file):
        ap.error("More labels or page ranges than files")
    report = {}
    for i, file in enumerate(args.file):
        label = args.label[i] if i < len(args.label) else Path(file).stem
        pages = pages_from_range(args.pages[i]) if i < len(args.pages) else None
        report[label] = {"file": str(file), "pages": pages, **profile(load_text(file, pages))}
    result = json.dumps(report, ensure_ascii=False, indent=2)
    if args.out:
        Path(args.out).write_text(result + "\n", encoding="utf-8")
    else:
        print(result)


if __name__ == "__main__":
    main()
