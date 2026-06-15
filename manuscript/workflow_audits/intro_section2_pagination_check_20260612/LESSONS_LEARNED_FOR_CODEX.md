# Lessons Learned for Codex

Lesson learned:
Do not report "Section transition acceptable" without specifying the actual pagination behavior. For section-level manuscript QA, always state whether the next section begins on the same page, the next column, or the next page, and whether the move is due to natural pagination, explicit page-break commands, or floats. A next-page section start is acceptable only when the previous page is filled or when the class prevents an orphan section heading. Do not use layout hacks to force a section heading onto a nearly full page.

Applied to this task:
- Section 2 begins on the next page, not the same page or next column.
- No explicit page-break command was found.
- No float forces this transition.
- The previous page is filled by front matter and Introduction content.
- No layout hack should be inserted to force Section 2 onto page 3.
