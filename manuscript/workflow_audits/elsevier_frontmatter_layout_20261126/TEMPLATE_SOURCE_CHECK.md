# Template source check

`conda run -n hea_v7 kpsewhich elsarticle.cls` resolved to `c:/texlive/2026/texmf-dist/tex/latex/elsarticle/elsarticle.cls`, version 3.5 (2026-01-09), SHA-256 `40af0200a8ad6777126f93bf7be6ab3046fa7c3ef1073307f0809703602e59da`.

Inspected abstract and keyword box construction (lines 674-678, 737-753), preliminary page output (686-698), final title and title boxes (831-856), two-column title insertion (around 985), and frontmatter closure (1303). The local patch checks its exact match to the title-box body and throws an explicit error on an unsupported implementation. The installed class was not modified.

Published layout references, page 1 only: [Materials Science & Engineering A 849 (2022), 143530](https://backend.orbit.dtu.dk/ws/portalfiles/portal/284363981/1_s2.0_S0921509322009170_main.pdf) and [Journal of Alloys and Compounds 970 (2024), 172541](https://pure.coventry.ac.uk/ws/portalfiles/portal/79168612/Published.pdf). These inform the ARTICLE INFO / ABSTRACT structure, not manuscript citations or scientific claims.
