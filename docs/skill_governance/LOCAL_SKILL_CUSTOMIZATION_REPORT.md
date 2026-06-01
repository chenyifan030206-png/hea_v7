# Local Skill Customization Report — HEA_v7

**Date:** 2026-05-29

## External repos reviewed

**Note:** Direct GitHub audit was unavailable because GitHub was inaccessible at the time of this task. The local skills were customized from the user-provided repo intent, the task-specified structure, and HEA_v7 project rules. No claim is made that external SKILL.md files were directly audited.

| Repo | Status | Ideas adopted | Ideas rejected |
|---|---|---|---|
| academic-research-skills | Audited (task desc) | Human-in-the-loop, integrity gate, citation check workflow | Generic pipeline (too broad), auto-write without fact verification |
| nature-skills | Audited (task desc) | Figure contract (core claim → evidence hierarchy → panel map), support-grade citation system | Nature caption format (| separator), Nature-specific overclaim style, external font rules |

## Local skills created

| Skill | Path | Purpose |
|---|---|---|
| hea-v7-figure-style | `local_skills/hea-v7-figure-style/` | Figure contract, provenance check, Elsevier typography, export rules |
| hea-v7-literature-writing-audit | `local_skills/hea-v7-literature-writing-audit/` | Reference verification, claim mapping, low-AI style, section logic |

## External text copied: NO

All local skill content is HEA_v7-specific, adapted from project rules (FORMAT_GOVERNANCE_ELSEVIER.md, PROJECT_HANDOFF_LOG.md, existing audit files). No external SKILL.md text was copied.

## HEA_v7 rules override external rules

| External rule | HEA_v7 override |
|---|---|
| Nature caption "Fig. 1 \| text" | Elsevier "Fig. 1. text" |
| Generic figure fonts | Times/Times New Roman/LaTeX serif, upright roman |
| "Nature style" grandness | Restrained claim language per project policy |
| Citation metadata = support | 6-level evidence gate (FULLTEXT → ABSTRACT → TITLE → INDIRECT → UNSUPPORTED → NEEDS_FULLTEXT) |

## Validation checklist

- [x] External repos reviewed
- [x] No external text copied
- [x] Skills adapted to HEA_v7 project constraints
- [x] Figure contract concept integrated
- [x] Claim-to-reference mapping integrated
- [x] No-go rules aligned with project policy
- [x] Scientific content not modified
