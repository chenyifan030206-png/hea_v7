# Missing Reference Repair Log

## Scope

Repair four missing Introduction citation keys without rewriting the Introduction.

## Missing keys repaired

- `Jiang2017_UltrastrongSteel`
- `Li2023_Ductile2GPaSteels`
- `Yang2021_BifunctionalNanoprecipitates`
- `MaWu2019_HeterogeneityStrengthDuctility`

## Local audit check

Checked local reference audit material under:

- `reference_verification_v1/`
- `reference_addition_v1/`
- `intro_v2/`
- root `ch01_introduction_audit/`

The four exact missing keys were not present as usable BibTeX entries in the inspected local audit files.

## Action taken

Created backup:

- `manuscript/latex/bib/references.bib.bak_before_missing_intro_refs_repair`

Appended the four verified entries to:

- `manuscript/latex/bib/references.bib`

Marker used:

```text
% ---- Added to resolve final Introduction missing references ----
```

No existing BibTeX entries were reordered or edited.

