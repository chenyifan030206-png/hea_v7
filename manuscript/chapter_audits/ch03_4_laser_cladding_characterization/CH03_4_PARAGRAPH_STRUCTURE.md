# Methods 3.4 Paragraph Structure

## P1 Validation-Route Motivation After CAND Prioritization

- paragraph function: 说明 3.3 的 CAND priority 需要实验路线承接。
- logic start: Methods 3.3 输出 nominal validation-priority CAND compositions。
- logic end: Methods 3.4 定义 coating-level validation route。
- evidence needed: CAND shortlist, experiment plan。
- citation needs: laser cladding route references。
- figure/table link: experiment role table。
- forbidden claims: 不写 completed validation。

## P2 316L Substrate And Laser Cladding Route Boundary

- paragraph function: 定位 316L 和 laser cladding。
- logic start: 316L 提供工程验证场景。
- logic end: 316L 是 substrate / validation scene，不是主创新。
- evidence needed: 316L substrate specification, laser cladding plan。
- citation needs: `Gong2023_LaserCladdingOverview`, `Liu2025_MLCladdingStrengthDuctility`, `Feng2025_CoatingML`。
- figure/table link: protocol table。
- forbidden claims: 不写 316L as main innovation。

## P3 Powder Route And Nominal Composition Implementation

- paragraph function: 说明 nominal CAND compositions 如何进入 powder mixture。
- logic start: CAND 是 nominal at.% composition。
- logic end: powder route 只定义 nominal powder target，actual coating composition 待 EDS/EPMA。
- evidence needed: powder particle size, powder inventory, CAND_00006 100 g recipe, procurement route。
- citation needs: none for internal recipe; cite laser cladding powder route only if verified。
- figure/table link: powder route table or SI recipe table。
- forbidden claims: 不写 nominal equals actual coating composition。

## P4 Single-Track Process Matrix

- paragraph function: 定义 single-track route 用于 process window screening。
- logic start: powder mixture 需要先通过 single-track 检查成形可行性。
- logic end: single-track matrix 产生初步 coating geometry/dilution/process evidence。
- evidence needed: single-track matrix, laser parameters, dilution boundary。
- citation needs: laser cladding process references if needed。
- figure/table link: Methods matrix table; full parameters to SI。
- forbidden claims: 不写 process optimized 或 validation completed。

## P5 Multi-Track / Double-Layer Specimen Route

- paragraph function: 定义可用于后续表征的 coating specimens。
- logic start: single-track 不能代表最终表征样品。
- logic end: multi-track/double-layer route 提供 phase/mechanical/TEM specimens。
- evidence needed: multi-track and double-layer sample plan。
- citation needs: laser cladding coating validation references。
- figure/table link: experimental matrix table。
- forbidden claims: 不写 coating performance 已验证。

## P6 Aging Treatment Route

- paragraph function: 定义 aging treatment 与 L1_2 verification target 的关系。
- logic start: L1_2-related evidence 需要热处理和 TEM 证据。
- logic end: aging route 准备 precipitation verification，而不等于 proof。
- evidence needed: aging schedule, temperature/time, sample mapping。
- citation needs: `He2016_PrecipitationHEA`; TODO direct FeCoNiCrAlTi/L1_2 reference。
- figure/table link: aging treatment table。
- forbidden claims: 不写 L1_2 proof before TEM。

## P7 EDS/EPMA + Dilution / Actual Composition Verification

- paragraph function: 定义 nominal-to-actual composition boundary。
- logic start: laser cladding 会引入 dilution 和 composition deviation。
- logic end: EDS/EPMA 与 dilution-rate assessment 才能支撑 actual coating composition。
- evidence needed: EDS/EPMA plan, dilution formula/boundary, target 5-10%, acceptable 10-15%, >15% caution if confirmed。
- citation needs: TODO if specific EDS/EPMA protocol citation required。
- figure/table link: Results 4.5 maps and SI raw points later。
- forbidden claims: 不写 actual composition 已知。

## P8 XRD + HV / Strength-Ductility Characterization

- paragraph function: 定义 phase constitution 和 mechanical response 的测试路线。
- logic start: phase-support 和 ML mechanical signals 需要实验表征。
- logic end: XRD/HV/strength-ductility 提供 Results 4.5/4.6 数据入口。
- evidence needed: XRD plan, HV mapping plan, strength-ductility test plan。
- citation needs: XRD/HV common methods citation if needed; mechanical HEA background `Gludovatz2014_CantorToughness`, `Li2016_TRIPHEA` if discussing trade-off。
- figure/table link: Results figures later; full indents to SI。
- forbidden claims: 不写 XRD phase fraction unless supported；不写 mechanical mechanism proof。

## P9 TEM-Based L1_2 Verification And Transition To Results

- paragraph function: 定义 L1_2 verification 和 Results 4.7 入口。
- logic start: descriptor/ML/L1_2 readiness 不能证明 nanoscale precipitates。
- logic end: TEM/SAED/HRTEM/STEM-EDS 是 L1_2-related verification 的必要证据。
- evidence needed: TEM plan, SAED/HRTEM/STEM-EDS acquisition details。
- citation needs: `He2016_PrecipitationHEA`; TODO direct L1_2/gamma-prime references。
- figure/table link: TEM images belong Results 4.7。
- forbidden claims: 不写 L1_2 proof before TEM evidence。
