# Introduction V1 Failure Analysis and Lessons

## A. What V1 did correctly

- It started from alloy-design trade-off, not 316L, laser cladding or ML tools.
- It avoided old CAND terms in the Introduction body.
- It used only citation keys already present in `manuscript/latex/bib/references.bib`.
- It compiled successfully in `main_elsevier.tex`.
- It did not claim L1$_2$/γ′ proof before TEM evidence.
- It treated VC as validation compositions rather than completed experimental successes.

## B. Major failures

### 1. Citation discipline failure

- The PDF showed a citation-numbering disorder: `[4,5,3]`.
- Citation clusters were sometimes too broad.
- Some references were used as background decoration rather than precise evidence.
- Indirect references were used for FeCoNiCrAlTi Al/Ti precipitation and phase-risk claims.
- Direct NiCoCrAlTi / FeCoNiCrAlTi L1$_2$ or Al/Ti precipitation references were not recovered.

Lesson: citation order and evidence precision must be checked in the rendered PDF, not only in the `.tex` source.

### 2. Narrative failure

- The unresolved gap was not sharp enough.
- Paragraphs followed planning bullets more than a natural scientific argument.
- The pressure from paragraph to paragraph was present but weak.
- The framework was introduced partly as a workflow rather than a scientific answer to a gap.

Lesson: the Introduction must build pressure toward why validation-composition prioritization is necessary.

### 3. Language failure

- Repeated “不是...而是...” structures made the prose sound defensive.
- Some Chinese was stiff and planning-like.
- English term stacking was too heavy.
- Long English phrases hyphenated poorly in the compiled PDF.
- Audit-style boundary sentences appeared in the Introduction.

Lesson: claim safety should be embedded in natural scientific wording, not written as visible audit language.

### 4. Claim-boundary placement failure

- Boundaries were scientifically correct but too explicit for Introduction.
- Some boundaries should move to Methods, Results or Discussion.
- The last paragraph included planning language such as “后续验证将...”.

Lesson: the Introduction should open the validation logic; detailed boundary rules belong elsewhere.

### 5. Whole-manuscript consistency failure

- Section 2 and Fig. 1 still contained old CAND route wording and old candidate numbering.
- Later section titles did not match the final VC mainline.
- Tables still contained internal CAND placeholders.

Lesson: each section draft must be checked against the full compiled PDF, because old-route language can reappear outside the edited file.

## C. Lessons learned

| Failure | Future rule |
|---|---|
| `[4,5,3]` citation order | Check rendered citation order after every edit. |
| broad citation clusters | Tie every citation to one specific claim. |
| indirect system support | Use direct system evidence or weaken the claim. |
| planning-bullet paragraph flow | Create paragraph cards before drafting. |
| English term stacking | Keep only core method names in English. |
| audit-style boundary language | Move detailed boundaries to Methods/Results/Discussion. |
| old-route leakage in later sections | Scan the compiled PDF, not just the edited `.tex`. |

## D. V2 rewrite priorities

1. Sharpen the unresolved gap.
2. Reorder citation keys so PDF citation numbers are visually ordered.
3. Reduce English term density.
4. Remove planning tone and future-plan wording.
5. Avoid listing VC IDs unless necessary.
6. Replace defensive “not X but Y” constructions with positive scientific framing.
7. Add or verify direct FeCoNiCrAlTi / NiCoCrAlTi / Al-Ti precipitation references before strengthening paragraph 3.
8. Use present manuscript framing instead of future-plan framing.

