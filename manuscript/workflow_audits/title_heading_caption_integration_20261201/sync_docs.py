"""Import the pinned skill and update only approved status registrations."""
import csv
from pathlib import Path
from integrate import BASE, CN, OUT, ROOT, SKILL, TITLE, git

STATUS = "AUTHOR_APPROVED_FINAL_TITLE"
STATUS_LINE = ("总标题已获作者批准并回填（`AUTHOR_APPROVED_FINAL_TITLE`）；章节标题已整合"
               "（`AUTHOR_APPROVED_HEADINGS_INTEGRATED`），Fig. 1–11 图注已整合"
               "（`FIGURE_CAPTIONS_INTEGRATED`）；表注未修改。")
README_HEADERS = {"README.md": "## Title and caption writing skill", "manuscript/README.md": "## Title and caption writing skill"}

def read(p):
    return (ROOT / p).read_text(encoding="utf-8")

def write(p, text):
    path = ROOT / p
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")

def read_base(p):
    return git("show", f"{BASE}:{p}").decode().replace("\r\n", "\n")

for name in ("SKILL.md", "references/casebook.md", "references/checklist.md", "references/manuscript_proposals.md"):
    p = f"{SKILL}/{name}"
    source = read_base(p)
    assert not (ROOT / p).exists() or read(p) == source, f"Existing skill differs: {p}"
    if name == "SKILL.md":
        old = "作者2026-12-01认可上一轮建议的章节标题清单；总标题仍为待选择状态，图注与表注仍需逐图审核。详见 proposals。登记本 skill 不授权修改正式主稿。"
        assert source.count(old) == 1
        source = source.replace(old, STATUS_LINE + " 详见 proposals。")
    if name.endswith("manuscript_proposals.md"):
        source = source.replace("Status distinctions are binding; no formal source edits in this skill-registration PR.",
                                "Historical proposal baseline; statuses below reflect the author-approved integration.")
        source = source.replace("## Paper title — FINAL_SELECTION_PENDING\n", f"""## Paper title — {STATUS}

Approved 2026-12-01: **{TITLE}**

{CN}

Machine learning-assisted denotes ML-assisted materials design; multi-objective composition design refers to combining task responses, Pareto sorting and applicability-domain-assisted screening. Laser-clad Fe–Co–Ni–Cr–Al–Ti identifies the material and process; strength–ductility synergy is the design goal.

Historical alternatives only (not active candidates):
""").replace(" Do not replace Title placeholder until the author explicitly confirms one exact title and authorizes integration.", "")
        source = source.replace("AUTHOR_ACCEPTED_IN_PRINCIPLE, 2026-12-01", "AUTHOR_APPROVED_HEADINGS_INTEGRATED, 2026-12-01")
        source = source.replace("Author said “章节标题我觉得可以” about the preceding proposal. Preserve this list, no mechanical changes in this PR; use it for the next authorized integration.",
                                "The author-approved headings below are now the formal manuscript headings.")
        source = source.replace("## Figure captions — REVIEW_ONLY", "## Figure captions — FIGURE_CAPTIONS_INTEGRATED")
        source = source.replace("Proposals from the previous quantified report, subject to the actual final figure, mandatory legend/abbreviation definitions and source/permission checks.",
                                "The numbered entries below preserve the historic proposals. Exact integrated captions and evidence: manuscript/workflow_audits/title_heading_caption_integration_20261201/FIGURE_CAPTION_CHANGE_MAP.csv.")
    write(p, source)

def readme(base_content, p):
    header = README_HEADERS[p]
    if "\n" + header not in base_content:
        base_content = base_content.rstrip() + "\n\n" + header + "\n\n"
    import re
    pattern = r"(?ms)(^" + re.escape(header) + r"[^\n]*\n).*?(?=^## |\Z)"
    prefix = "../" if p.startswith("manuscript/") else ""
    block = f"\n{STATUS_LINE} 见 [写作规范]({prefix}{SKILL}/SKILL.md)和[标题登记]({prefix}{SKILL}/references/manuscript_proposals.md)。\n\n"
    return re.sub(pattern, lambda m: m[1] + block, base_content).rstrip() + "\n"

for p in README_HEADERS:
    write(p, readme(read(p), p))
    (OUT / ("." + p.replace("/", "-") + ".pr")).write_text(readme(read_base(p), p), encoding="utf-8")

plan = "manuscript/latex/planning/"
map_path = plan + "final_section_title_map_vc_mainline.md"
with (OUT / "SECTION_HEADING_CHANGE_MAP.csv").open(encoding="utf-8") as f:
    headings = list(csv.DictReader(f))
for p in (map_path, plan + "final_manuscript_framework_vc_mainline.md", plan + "final_figure_table_plan_vc_mainline.md"):
    old = read(p)
    line, rest = old.split("\n", 1)
    note = ("\n> Historical planning below; current authoritative titles and Fig. 1–11 captions are recorded in "
            "`workflow_audits/title_heading_caption_integration_20261201/` and the active LaTeX sources.\n")
    if p == map_path:
        note += "\n| Section | Approved heading |\n| --- | --- |\n" + "".join(
            f"| {r['section']} | {r['approved']} |\n" for r in headings)
        note += "\n## Historical planning map\n"
    write(p, line + "\n" + note + rest)
