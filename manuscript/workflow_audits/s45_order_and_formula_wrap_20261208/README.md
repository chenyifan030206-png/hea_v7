# Section 4.5 order and column overflow

- Scope: put the mechanism blocks after the Fig. 9 overview in D, B, C, A order on Draft PR #66. C remains a source-only TODO between B and A; the synthesis TODO remains last. Do not revise transitions or complete C.
- Inputs: author direction and supplied overlap screenshot; PR #66 head `f27ebc0271f79afaef50da33b490a9bf4a6e33e3` (GitHub ref verified); local Section 4.5, project handoff, manuscript planning maps, and PR #65 integration instructions. The author's new order supersedes the D, A, B, C ordering in the previous integration instructions.
- Change: move the complete B and A blocks with their existing figure environments, relocate the C TODO, and add a local `\newline` immediately before the D nominal composition. A discretionary `\allowbreak` was tested and did not remove the overfull line. No change to the chemical formula or its typesetting, other than its line position.
- Mechanical check: undoing the move, whitespace at the block boundaries and the D line break reproduces the exact Git-normalized Section 4 source blob `07745429ee6e75cbc1d4568b5812b6572185e9ab` at the baseline. Text, figures, captions, citations and labels are otherwise unchanged. Figure and citation numbering are automatic.
- Protected: no BibTeX, image, model, experimental-data, frozen scoring or candidate artifact edits. The B image is used only in the local review build; its image QA remains pending. No PDF or figure is submitted to GitHub in this layout-only update.
- Results: see [BUILD_CHECK.md](BUILD_CHECK.md).
