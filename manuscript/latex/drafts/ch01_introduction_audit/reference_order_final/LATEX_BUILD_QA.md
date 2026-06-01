# LaTeX Build QA

## Commands

Run from `manuscript/latex/`:

```text
xelatex -interaction=nonstopmode -jobname=main_elsevier_reference_order_final main_elsevier.tex
bibtex main_elsevier_reference_order_final
xelatex -interaction=nonstopmode -jobname=main_elsevier_reference_order_final main_elsevier.tex
xelatex -interaction=nonstopmode -jobname=main_elsevier_reference_order_final main_elsevier.tex
```

After a title-formatting repair, the build sequence was rerun with the same jobname and completed successfully.

## Output

- `main_elsevier_reference_order_final.pdf`
- `main_elsevier_reference_order_final.log`
- `main_elsevier_reference_order_final.blg`
- `main_elsevier_reference_order_final.bbl`

## Result

- PDF generated successfully.
- No fatal LaTeX errors.
- No undefined citation warnings in the final pass.
- No BibTeX missing database-entry warnings.
- No duplicate-key warnings.
- Bibliography generated in valid format.

## Remaining non-task warnings

Remaining warnings are unrelated to Introduction citation QA:

- SimSun bold font substitution.
- Overfull boxes from placeholder Methods/table content.
- Underfull bibliography boxes due line breaks in long references.

These were not repaired because they are outside this task.

