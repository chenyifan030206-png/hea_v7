# Protection check

58 protected inputs were hashed before and after, including the replacement PNG, the main file, all other chapters, bibliography, graphics dependencies and the inherited protection sample. See `PROTECTED_HASHES.csv`. No experimental or frozen scientific artifacts were edited. Source writes were limited to the two approved TeX blocks.

Local `figures/sem/A/Acombo.png` and `figures/sem/D/Dcombo.png` differ from the review parent and were already present before integration. The local formal PDF includes these local assets. The isolated review commit excludes the PDF and the two pre-existing asset changes to avoid publishing a PDF that cannot be reproduced from its committed sources. All other active compiled dependencies outside the approved delta match the review parent.
