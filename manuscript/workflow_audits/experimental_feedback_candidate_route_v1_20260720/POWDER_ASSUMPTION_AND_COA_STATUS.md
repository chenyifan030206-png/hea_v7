# Powder assumption and COA status

## COA search

No powder certificate/COA specifying the FeCoNiCr pre-alloy composition was found under `manuscript/`, `reports/`, `src/`, or `configs/`. Existing historical powder files assume pure elemental powders and are not a source for this pre-alloy route.

## Working assumption

All route recipes are labelled `PROVISIONAL_EQUIATOMIC_PREALLOY` and assume Fe25Co25Ni25Cr25 at.% pre-alloy. Atomic weights are Fe 55.845, Co 58.933194, Ni 58.6934, Cr 51.9961, Al 26.9815385, and Ti 47.867.

The calculator first converts the nominal candidate from at.% to target element masses, then maximizes pre-alloy mass subject to non-negative residual pure-element additions. This matches the supplied VC-5/VC-6 recipe convention.

## Fixed-batch verification

- VC-5 recalculates to 82.59 g pre-alloy, 4.09 g Fe, 0.00 g Co, 3.22 g Ni, 2.86 g Cr, 1.98 g Al, and 5.26 g Ti after 0.01 g rounding.
- VC-6 recalculates to 65.51 g pre-alloy, 4.06 g Fe, 0.00 g Co, 19.18 g Ni, 7.55 g Cr, 1.96 g Al, and 1.74 g Ti after 0.01 g rounding.
- Each unrounded recipe sums to 100.000000 g; both supplied rounded recipes sum to 100.00 g.

After theoretical unrounded VC-1/VC-4/VC-5/VC-6 recipes, the inventory is 208.0870 g pre-alloy, 79.6459 g Fe, 94.6653 g Co, 56.2867 g Ni, 85.7781 g Cr, 92.1318 g Al, and 83.4053 g Ti. The user-provided rounded snapshot (208.09, 79.64, 94.67, 56.30, 85.78, 92.13, 83.41 g) agrees within 0.02 g per powder; the difference is rounding, not returned mixed powder.

All recipes must be recalculated if the COA differs from the provisional equiatomic assumption.

