# 08_USER_DECISION_POINTS.md — Decisions Requiring User Approval

## Decision 1: Subsection 4.4 rename (CRITICAL)
**Current:** `\subsection{Applicability-aware CAND discovery}`
**Proposed:** `\subsection{Selection of validation compositions}`
**Why user decision needed:** This is the single most visible old-route residue in the active manuscript. The current title contains the forbidden term CAND and frames the section as "discovery" rather than "selection." The VC title map specifies "Selection of validation compositions." However, this is a major rename of a section that has planned content (Section 4.4 in the framework plan). User should confirm this is the right moment to rename.
**Risk if not done:** Section 4.4 will have a forbidden-term title inconsistent with the VC mainline, causing confusion when writing and reviewing this section.
**Recommendation:** APPROVE — rename now before any prose is written for this section.

---

## Decision 2: Table 2 filename change
**Current:** `table2_cand_shortlist.tex`
**Proposed:** `table2_vc_shortlist.tex`
**Why user decision needed:** Renaming a file requires updating `\input` in `main_elsevier.tex`. While low-risk (one-line change), it changes the file structure. User may prefer to keep old filename and only change content.
**Risk if not done:** The filename "cand" will persist as a visible old-route artifact even if content is cleaned.
**Recommendation:** APPROVE — cleaner to rename. If not, at minimum clean the content.

---

## Decision 3: `\cand` macro replacement
**Current:** `\newcommand{\cand}{CAND}` in `journal_macros.tex`
**Proposed:** `\newcommand{\vc}{VC}` or remove entirely
**Why user decision needed:** We must verify no active `.tex` file uses `\cand{}` before changing. The macro appears unused in active files (checked: `01_introduction.tex`, active `02_*.tex`, `03_*.tex`, `04_*.tex`, `05_*.tex`, `table1_*.tex`, `table2_*.tex`). But the `.before_draft.tex` archived file may have used it. User should confirm whether any other files (figures, planning docs, etc.) reference `\cand{}`.
**Risk if not done:** The `\cand` macro remains available for accidental use in future edits.
**Recommendation:** APPROVE — replace with `\vc{VC}` after verifying zero active usage via grep.

---

## Decision 4: Section 2 language choice (Chinese vs. English)
**Current:** `\section{多目标协同筛选框架}` (Chinese)
**Target VC map:** `Multi-objective collaborative screening framework` (English)
**Why user decision needed:** The writing rulebook says "Write manuscript prose in Chinese first unless user asks otherwise" (`CLAUDE.md` line 157). However, the VC title map specifies English titles. The Introduction is written in Chinese. User should decide whether section titles should be Chinese or English at this stage. Chinese titles make sense if full manuscript will remain Chinese-first until final translation.
**Recommendation:** KEEP CHINESE for now, but ensure the Chinese title matches the VC mainline concept. Current Chinese title `多目标协同筛选框架` IS a correct translation of "Multi-objective collaborative screening framework." So this may actually be acceptable as-is — flagging for user awareness rather than requiring change.

---

## Decision 5: Archived draft disposition
**File:** `02_collaborative_screening_framework.before_draft.tex`
**Status:** Contains extensive old-route CAND text. Not \input'd by main_elsevier.tex.
**Why user decision needed:** Should this file be deleted, kept as historical reference, or cleaned? It contains a full English draft of Section 2 with old-route terminology. If kept, it could accidentally be reactivated.
**Recommendation:** KEEP as historical reference but add a header comment marking it as "ARCHIVED — old-route draft, do not reactivate." Alternatively, DELETE if no historical value.

---

## Summary

| Decision | Urgency | Recommended action |
|---|---|---|
| D1: Section 4.4 rename | CRITICAL | APPROVE — rename to "Selection of validation compositions" |
| D2: Table 2 filename | HIGH | APPROVE — rename to `table2_vc_shortlist.tex` |
| D3: `\cand` macro | HIGH | APPROVE after grep verification |
| D4: Section 2 language | MEDIUM | KEEP Chinese title (it is correct) |
| D5: Archived draft | LOW | KEEP with warning comment |
