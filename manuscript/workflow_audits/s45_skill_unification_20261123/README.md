# 2026-11-23 S4.5 single designated writing/mechanism skill

Status: **governance-only**, draft PR; no manuscript, datasets, rankings, source figures, models or experiments modified.

Objective: consolidate 13 unique English-paper and 6 Chinese-thesis quantitative writing audits into exactly one normative Skill for the Section 4.5 A–D composition-driven mechanism discussion. Two thin `.agents` and `.claude` entrypoints point to one canonical `local_skills/hea-v7-s45-composition-mechanism/SKILL.md`.

Authority: latest `manuscript/PROJECT_HANDOFF_LOG.md`, Sections 1A/1E, supersedes old uploaded snapshot and historical L1₂ assumptions. Section 4.5 mechanism starts from composition (only intentionally changed A–D variable). Four anchors do not supersede downstream AL/transfer workflow.

Evidence read: `hea45_review/HEA_4_5_literature_language_metrics.csv` (13 unique English articles); `hea45_cn_audit/HEA_v7_4_5_中文写作机制分析_审核稿V1.md`, `quantitative_summary.csv`, `citation_contexts.csv`, `citation_syntax_annotated.csv` (6 original Chinese theses, 88,626 Han chars, 1,343 sentence segments; 363 citation markers from page-scoped search). PDF sentences contain layout artifacts. Citation syntax classes are auto-assigned and not human ground truth; 125 citation matches in page-level extraction vs 117 in normalized results text are intentionally kept separate; 76 `被` character tokens are not 76 passive sentences.

Files changed: `README.md`; canonical skill and references + two mirrored-discovery entrypoints; agent governance entrypoints; this task README/trace; a concise update in handoff log. All writes are on a separate PR branch. No manuscript compile is needed (Markdown/CSV only); checks: frontmatter, relative links, CSV parse, all referenced paths, no legacy mechanism claims as current truth.

Gate: user review before merge. Does not delete general-purpose existing skills; they remain supplementary, not separate authoritative S4.5 writing standards.
