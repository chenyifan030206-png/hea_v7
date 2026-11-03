# Model attribution → experimental mechanism map

## Source-ranked facts
The60 existing display rows (10/task) are registered, not recalculated. HV-regression top3: FCC_stabilizer_sum21.3632546, BCC_B2_stabilizer_sum17.2220988, shear-modulus std14.4932254HV contribution. HV-high top3: atomic-radius mean0.0285489, metallic-radius mean0.0282032, metallic-radius std0.0269437. YS-high top3: atomic-radius std0.0294296, atomic-radius mean0.0194176, melting-point std0.0185535. UTS-high top3: atomic-radius std0.0273632,VECmean0.0250852,shear-modulus std0.0199010. EL-good top3: atomic-radius std0.0251882,melting-point std0.0246310,melting-point range0.0233848. Phase aggregate top3:VECmean0.00776468,shear-modulus mean0.00734862,atomic-radius mean0.00711401. See exact source hashes and all rows in the CSV.

The active combined image actually labels(c)UTS-high,(d)YS-high, opposite to its wrapper caption. Do not silently carry the old mapping into interpretation. This audit does not repair the formal figure.

## E1→E2: model proxies to lattice resistance
Size/mismatch/modulus feature families are compatible with random-solute resistance theory (Yin2019; Varvenne2016 metadata/abstract), but weighted elemental-radius dispersion is not measured alloy misfit volume. FCC/BCC stabilizer sums share composition closure and correlate with VEC/radii. Their attribution magnitudes cannot be added as independent physical strengthening terms.

The stored HV-regression530x50 signed array reproduces the displayed10 mean-absolute values to floating precision. Read-only Spearman checks show FCC-sum and its own signed attribution negative(-0.79524), BCC/B2-sum positive(0.78192), shear-modulus std positive(0.92314), size mismatch positive(0.92651), while atomic-radius mean is nearly zero globally(0.04204) despite a visibly nonmonotonic dependence. Correlation is a descriptive association, not a causal marginal derivative. Five other tasks lack located saved signed arrays; their directions are only visual/nonmonotonic, not numerically re-established. No model/explainer run occurred.

## E2→E4: chemistry to rapidly solidified structure
Nominal A–D composition is frozen. A/B original middle-layerSEM and October C2/D2 sections show cellular/dendritic contrast. NativeEDS supplies counts/Wt% with position caveats; it does not establish atom-scale segregation or phase identity. Ren2023 gives a transport mechanism analogy; Guo2025 and Wang2018 supply independent cell-wall/dislocation evidence in different LPBF materials. A–D do not have the corresponding directTEM dislocation-storage measurements.

## E4→E7: local barriers and plastic accommodation
Guo's barriers-plus-dislocation-sources and Gao's measured LUR/HDI illustrate how local strengthening can coexist with sustained plasticity. Neither gives a measured A–D HDI magnitude, source density or strain partition. Our engineeringUTS−Rp increments are not hardening-rate curves. Existing raw engineering curves can support reported stress/strain comparison, not local stress partition without corresponding measurements.

## E7→E8: damage localization
A/B/CT/DT fracture candidates all contain local depression/ridge textures; macroscopic elongation differs strongly. Consequently local plastic fracture morphology and short macroscopic tensile life need not contradict. Do not assign B early failure to a continuousB2 network, original gas porosity, or pure cleavage on current evidence. Chemistry transfer, geometry, surface defects, orientation and phase morphology remain alternatives.

## E9: scores vs actual measured order
Exact frozen T3 ranksD>A>C>B agree with latest reportedAt42.83>26.61>8.69>0.60%. Frozen T2 ranksC>B>A>D whereas measuredUTS ranksA>C>B>D: agreement is partial. B/C are near-domain; A/D out-of-domain. Four single traceable tensile specimens do not prove domain-wide transfer or predictive calibration. No A–D local SHAP was located or generated. Candidate-evaluation temperature context is not recovered from the historical plotting script alone; leave it pending actual frozen prediction-feature record rather than assume room temperature.
