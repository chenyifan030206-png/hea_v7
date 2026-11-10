# Sealed-text integration differences

Exact normalized prose comparison passed after the following authorized transformations only:
1. Decode doubled pasted LaTeX backslashes; normalize math/ranges/percent signs and grouped thousands.
2. Replace literal Figure8/9 and Table3 numbers with preserved label references.
3. Insert the one permitted citation-bearing sentence: 多目标合金设计需要同时考虑性能目标与设计约束 (Khatamsaz2023_ConstrainedMOBO), after the first priority-definition sentence. No other Chinese sentence added, removed, reordered or polished.
4. Preserve the author's unnumbered mean-response display; insert existing figure wrappers at relevant paragraph boundaries.
5. Convert the four-row Markdown table to a full-width booktabs/tabularx table, same10columns and20scores, without adding old seven-VC entries.
6. Use the supplied Chinese subsection title; keep the existing section label. English captions follow the supplied text with only TeX dashes/math and corrected T5 parentheses. Fig9 uses the confirmed localPNG, not the absent historicalPDF. Image bytes are unchanged.

B/C15.6% is intentionally retained; complete-precision source drop15.7085042363%, displayed0.844/0.712 drop15.6398104265%. No frozen score changed. Outside4.4 prefix/suffix of the Results file are byte-identical, and all Methods bytes are unchanged.

Automatic table number is not hard-coded: Methods already contains Tables1–4, so this preserved label renders Table5, not the author's informal Table3. Global renumbering is not authorized.
