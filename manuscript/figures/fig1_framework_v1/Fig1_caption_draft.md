# Figure 1 Caption Draft

**Fig. 1. Multi-objective collaborative screening framework for FeCoNiCrAlTi validation compositions.**

**(a) Design constraint.** Single-property ranking cannot simultaneously cover strengthening benefit, ductility safety, phase compatibility, and applicability domain, motivating a multi-objective collaborative screening approach.

**(b) Data extraction and preprocessing.** Performance and phase-information records are curated, cleaned, and assigned to six task labels (HV regression, HV-high, YS-high, UTS-high, EL-good, and phase-risk), which map to five evidence lines: strengthening benefit, strength threshold, ductility safety, phase compatibility, and applicability boundary. A hierarchical descriptor representation encodes composition, physical, thermodynamic, mechanism-proxy, and processing-context features.

**(c) Feature-optimized surrogate modelling.** Task-specific feature subsets are selected (bar chart: feature counts per task), and frozen surrogate models (ExtraTreesRegressor, RandomForestClassifier, MultiOutputClassifier) are constructed under a controlled 3-fold cross-validation protocol. Model provenance is documented via recovered hyperparameters from saved Pipeline objects.

**(d) Multi-objective prioritization.** Pareto-guided prioritization identifies non-dominated candidates from the FeCoNiCrAlTi virtual composition space (scatter: strengthening benefit vs. phase compatibility; gold markers: validation compositions). The seven validation compositions (VC-1 through VC-S1) are selected through reference-profile consensus and chemistry-plausibility review (heatmap: nominal at.% composition matrix).

**(e) Laser-cladding validation.** The selected validation compositions enter laser-cladding experiments on 316L stainless steel substrate for experimental readout including composition transfer, phase constitution, mechanical response, and coherent nanoprecipitation characterization.
