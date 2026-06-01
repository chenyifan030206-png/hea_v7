# Citation Discipline Rules

## A. Citation is evidence, not decoration

A citation must do work. It should support a specific claim, define a field, justify a method, or locate a mechanism. If a citation only makes the paragraph look scholarly, remove it or replace the claim.

## B. Citation classes

| Class | Use |
|---|---|
| field-level review | Broad background, historical framing, vocabulary. |
| mechanism evidence | Strengthening, deformation, precipitation, phase transformation. |
| alloy-system-specific evidence | FeCoNiCrAlTi, NiCoCrAlTi, CoCrFeNi-Al-Ti or closely related chemistry. |
| ML/materials design method evidence | Descriptors, surrogate modelling, active learning, multi-objective screening. |
| coating/laser-cladding validation evidence | Laser cladding, dilution, coating integrity, composition transfer. |
| SHAP/interpretability evidence | Model interpretation methods and limits. |
| experimental method evidence | EDS/EPMA, XRD, TEM, microhardness, mechanical testing protocol. |

## C. Rules

1. Each citation cluster supports one specific claim.
2. Use at most 2 citation clusters per paragraph.
3. Use at most 3 references per cluster unless a review sentence truly requires more.
4. Check citation order in the rendered PDF.
5. Avoid visual disorder such as `[4,5,3]`.
6. Use direct system evidence when making FeCoNiCrAlTi / NiCoCrAlTi / Al/Ti precipitation claims.
7. Do not use broad HEA reviews to support specific L1$_2$, B2, Laves or coating claims.
8. Do not invent citation keys.
9. Do not leave unresolved or pending references in manuscript text.
10. Do not add a citation cluster after every sentence.
11. If no precise citation exists, weaken the claim or move it to a gap note.

## D. Citation-map template

| Paragraph | sentence claim | citation keys | each key's purpose | evidence level | claim boundary | needs stronger reference? |
|---|---|---|---|---|---|---|
| P1 |  |  |  | field / mechanism / system / method / experiment |  | yes/no |

## E. Example from Introduction V1

V1 used:

`\cite{Yeh2004_HEA,Cantor2004_Equiatomic,George2019_NatRev}`

Because `George2019_NatRev` was already cited earlier, the compiled PDF displayed `[4,5,3]`. The fix is not merely cosmetic. Citation order affects reader trust in numbered references.

Possible fixes:

1. Reorder keys as `George2019_NatRev,Yeh2004_HEA,Cantor2004_Equiatomic`.
2. Move `George2019_NatRev` out of the second cluster if it is not needed.
3. Restructure paragraph 1 and 2 citation placement so broad review references appear in first-citation order.

