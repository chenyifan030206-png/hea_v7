# Author-locked text check

Seven author paragraphs match the prepared and active TeX after ONLY these technical mappings: numeric figure references to existing labels; subpanel references to (a1)/(a2)/(b1,b2)/(c)/(d); percent escaping; author literal `L1$\_2$` to mathematical `L1$_2$`; whitespace. Title/label retained, Figure5/6 inputs each once. No citations, scientific wording, values or conclusions added or removed.

All seven paragraph normalized hashes match in AUTHOR_PARAGRAPH_CHECK.csv. Actual active subsection equals the PR27 prepared file after CRLF normalization. Raw bytes before4.2 and from4.3 onward equal the external backup. SOURCE_DIFF.patch is the task-only diff rather than the dirty-workspace Git diff.
