# Frontmatter layout

Keep the native title/author/affiliation output and full-width top and bottom rules. Typeset the abstract and keywords in separate top-aligned boxes at their actual widths (23% left, 4% gutter, 73% right, relative to full text width). The right width is the calculated remainder. Use Times New Roman bold headings with independent thin rules and retain the normal body font and size. The right-hand prose uses the usual justified paragraph settings.

The standard `abstract` and `keyword` source environments remain separate. The split mode maps the existing keyword separator to a paragraph break; the native fallback keeps the original separator semantics. Define `\HEAStandardFrontmatter` before the style input for the original layout. Define `\HEAEnableFrontmatterPrelims` before the guarded environments to restore their separate pages without altering their contents. No global page, font, paragraph or float parameters were changed.
