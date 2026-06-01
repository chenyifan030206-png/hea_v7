# L1_2-strike Experimental Evidence Plan

## 第一优先对象
- `CAND_00002`：L1_2-strike + cross-route confirmation。
- `REP_05`：chemistry-balanced L1_2-friendly strike。
- `REP_04`：phase-safe moderate L1_2-readiness。
- `REP_01` / `REP_02`：algorithmic primary / near-neighbor，可作为可选 L1_2-strike 扩展对象，但必须保留 Ti-rich / Cr-boundary caution。

## 必要证据链
1. EDS/EPMA actual composition  
   用于确认 coating actual composition，不能用 nominal powder composition 代替。

2. XRD phase constitution  
   用于确认 coating phase constitution。除非有额外定量证据，否则不能写 phase fraction prediction 或 phase fraction validation。

3. Aging / as-clad comparison if available  
   用于观察 aging 对 phase constitution、hardness / mechanical response 和 precipitate evidence 的影响。

4. TEM/SAED/HRTEM/STEM-EDS  
   这是 L1_2 verification 的关键证据。没有这些证据时，只能写 L1_2 readiness 或 L1_2 verification target。

## 成功判据
L1_2-strike success 需要至少同时满足：
- actual coating composition 已被 EDS/EPMA 支持；
- XRD 未与预期 phase constitution 发生明显冲突；
- TEM/SAED/HRTEM/STEM-EDS 给出 L1_2-related precipitate evidence；
- mechanical response 与 precipitate-strengthening discussion 不冲突。

## 不足判据
以下情况不能单独构成 L1_2 proof：
- nominal composition 落在 L1_2-friendly window；
- SHAP / descriptor 指向 Al/Ti、VEC、size mismatch 或 B2/FCC/BCC descriptors；
- XRD broad peak / phase compatibility signal；
- hardness 提升；
- model ranking 或 REP-CAND role。
