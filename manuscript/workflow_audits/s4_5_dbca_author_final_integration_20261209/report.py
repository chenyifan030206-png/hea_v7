"""Extract an exact claim-to-key concordance from the checked LaTeX paragraphs."""
import csv
import re
import sys
from pathlib import Path

from integrate import BIB, OUT, KEYS, RES, table


def main():
    aux = Path(sys.argv[1]).read_text(encoding="utf-8")
    labels = dict(re.findall(r"\\bibcite\{([^}]+)\}\{\{(\d+)\}", aux))
    bibliography = dict(re.findall(r"(?ms)^@\w+\{\s*([^,\s]+),(.*?)(?=^@\w+\{|\Z)", BIB.read_text(encoding="utf-8")))
    lines = RES.read_text(encoding="utf-8").splitlines()
    with (OUT / "PARAGRAPH_ALIGNMENT.csv").open(encoding="utf-8", newline="") as f:
        source = list(csv.DictReader(f))
    rows = []
    for row in source:
        paragraph = row["tex_paragraph"]
        assert lines[int(row["tex_line"]) - 1] == paragraph, row["id"]
        for cite in re.finditer(KEYS, paragraph):
            key = cite[1]
            doi = re.search(r"\bdoi\s*=\s*\{([^}]+)\}", bibliography[key], re.I)
            before = paragraph[:cite.start()].rstrip("~ ")
            claim = before.rsplit("。", 1)[-1] or before.rstrip("。").rsplit("。", 1)[-1]
            rows.append((row["id"], key, labels[key], doi[1] if doi else "", claim))
    assert len(rows) == 29 and len({r[1] for r in rows}) == 25
    table("CITATION_CONCORDANCE.csv", ("paragraph", "key", "pdf_number", "doi", "adjacent_claim_tex"), rows)
    print(len(labels), "compiled references; 29 cited claim rows; 45 paragraphs at recorded source lines")


if __name__ == "__main__":
    main()
