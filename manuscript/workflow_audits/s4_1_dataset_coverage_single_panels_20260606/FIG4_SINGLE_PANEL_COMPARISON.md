# Fig.4 Single Panel Comparison

## Generated panels

1. **Mechanism-coverage** (4A): Al+Ti vs Ni/(Al+Ti) and Al/Ti vs Al+Ti ！ unique + task-balanced versions, 2x3 facet
   - Pros: directly interpretable chemistry; maps to precipitation-window narrative
   - Cons: 2D projection only; may miss multi-element interactions
   - **Recommended for main Fig.4 panel**

2. **PCA coverage** (4B): PC1/PC2 from 9 chemistry features ！ unique + task-balanced versions
   - Pros: captures linear variance structure; stable; explained variance annotated
   - Cons: linear projection; may not separate clusters well
   - **Recommended as SI or backup**

3. **PaCMAP coverage** (4C): nonlinear embedding ！ unique only
   - Pros: better cluster separation than PCA; stable with random_state
   - Cons: less interpretable axes; may be unstable across runs
   - **Recommended as SI alternative to UMAP**

4. **Ridge target distributions** (4E): violin + jitter for HV/YS/UTS/EL
   - Pros: shows full distribution shape; threshold lines visible
   - **Recommended for main Fig.4**

5. **Diverging binary balance** (4F): stacked horizontal bars
   - Pros: compact; shows imbalance clearly
   - **Recommended for main Fig.4 or SI**

6. **Phase prevalence lollipop** (4G): dot chart with counts
   - Pros: shows prevalence ranking; highlights low-prevalence labels
   - **Recommended for main Fig.4**

## Data bias note
Phase-risk has 4957 samples vs 530-1067 for other tasks. All coverage maps use unique compositions or task-balanced sampling to avoid phase-risk dominating the visualization.

## Recommended Fig.4 composition
(a) Mechanism-coverage Al+Ti vs Ni/(Al+Ti) unique ！ 2x3 facet
(b) Ridge target distributions
(c) Diverging binary label balance
(d) Phase label prevalence lollipop
PCA/PaCMAP ★ SI
