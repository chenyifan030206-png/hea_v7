# PDF QA Report

## Pages Rendered

Rendered from `manuscript/latex/main_elsevier.pdf`:

- `qa_intro_page-01.png`
- `qa_intro_page-02.png`
- `qa_intro_page-03.png`
- `qa_intro_section2_page-04.png`
- `qa_intro_section2_page-05.png`
- `qa_final_intro_page-03.png`
- `qa_final_intro_page-04.png`
- `qa_final_intro_page-05.png`

## QA Result

- Introduction title displays normally.
- Chinese Introduction paragraphs render correctly in the two-column article body.
- Citations render as numeric references, not undefined placeholders.
- `(\gamma^\prime)`, `L1$_2$`, `T1--T4`, `T5`, and `Fe--Co--Ni--Cr--Al--Ti` render normally.
- Introduction ends before Section 2 without overlap or missing text.
- Section 2 heading appears normally after the Introduction.
- Fig.1 remains placed on the following page and is not disrupted by the Introduction replacement.
- No obvious text overflow or figure overlap was observed in the rendered Introduction/Section 2 pages.

## Remaining Layout Warnings

The final log has 27 underfull hbox warnings and 2 overfull vbox warnings. No overfull hbox was reported. The only Introduction-specific warning is one underfull hbox in the long evidence-line sentence.
