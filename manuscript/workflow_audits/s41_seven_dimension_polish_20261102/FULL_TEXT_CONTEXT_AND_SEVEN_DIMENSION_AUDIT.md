# HEA_v7 Section 4.1 — author seven-dimension polishing audit

Review date: 2026-11-02. Exact source baseline: Draft PR #18 `fix/s41-minimal-citations-20261102`, plus source reading of all active Chapters 1–5 on that branch. This is a **single-section writing change and a reusable Skill update**, not evidence/data editing. Final edited full 4.1 is in `manuscript/latex/sections/04_results_discussion.tex`.

## A. Whole-document context check before polishing

- **Question (Intro):** Fe–Co–Ni–Cr–Al–Ti alloy composition must coordinate strength, ductility, phase compatibility and laser-cladding manufacturing effects.
- **Approach (Sec. 2 / 3):** six distinct labels/task releases, frozen task-wise ML models, five decision evidence lines, constrained Pareto and selected four validation alloys A–D. 3.1 already explains data sourcing and task definition, and 3.2/3.3 describe descriptors and model training.
- **Where 4.1 fits:** Sec. 3 describes data *construction*; Sec. 4.1 reports data *coverage and imbalance* through Fig4a/b/c; 4.2 tests actual OOF surrogate metrics, 4.3 describes SHAP model attribution, 4.4 considers candidate selection.
- **Evidence:** Fig4 includes six source task lines (five display groups in the legend where two HV tasks share source). Empirical sample sizes, thresholds and positive counts belong to the project's frozen Fig4 source, NOT external citations.
- **Literature:** retained exactly three approved citation groups, six distinct authentic DOI keys. Xu 2023 review + Borg 2020 original dataset: heterogeneous literature and missing fields. Li 2023 hardness prediction and Zhang 2025 numerical descriptors: published hardness model precedent. He 2025 dual BCC/FCC experiment and Zhao 2024 interpretable HEA phase descriptors: phase-category and coexistence precedent, NOT proof of our specific chord-tag frequencies.
- **Conclusion / neighboring-section state:** Section4.5–4.7 and Section5 currently have placeholders; Section4.4 still has seven historic validation entries unlike approved four A–D. These are **separate science/authoring blockers**, not corrected via Section4.1 stylistic changes.

## B. Seven tests applied; modify only actual issues

| Dimension | Actual finding | Treatment |
|---|---|---|
| Paragraph functions | P1 echoes 3.1 general heterogeneity and old P5 repeats P2/P3/P4 without explicit link to task-wise data | Make P1 explain use of partially labeled records; P2 composition; P3 actual response distributions; P4 phase coexistence; P5 derive reason for task-wise modeling |
| Punctuation and stock phrasing | No excess scare quotes or anomalous consecutive colons found; semicolon in phase counts remains meaningful | **NO artificial punctuation cleaning**; only syntax needed for scientific claims |
| Transitions | P1's generic “因此” and P5's “综合图4…鉴于此” made evidence-to-choice link implicit | Replace with reference to usable partially labeled records and label non-coincidence; preserve needed figure transitions |
| Literature | Generic “相关材料信息学研究指出” plus two broad end-of-paragraph clusters underexplained literature function | Name Xu's review and Borg's MPEA dataset; name Li/Zhang's model applications; name He/Zhao's specific phase studies. **Retain exactly the original six DOI keys/three cite groups**, no invented experimental results |
| Sentences | P3 successive long enumeration followed by two abstract conclusions; P4 one lengthy explanation detached from references | Preserve all precise numbers; alternate descriptive statistics with a compact source-specific precedent and task-role statement. No mandated artificial sentence-length alternation |
| Analysis and quantification | Label frequency is non-mutually-exclusive, hardness/YS/UTS ranges are heterogeneous across processing/test states; old phrase could imply response spread solely from composition | State “文献记录中较大的力学性能变化范围”, not “随合金成分变化的幅度”; explicitly state labels can co-occur. No new numeric inference |
| Defensive writing | No repeated empty “不能证明/不是而是” patterns in 4.1; actual Fig4 caveat is external to this prose | **NO new self-defensive disclaimers** added; list unresolved Fig4a source issue only in audit |

## C. Representative contextual before/after comparisons (actual changes)

**1. P1: general citation tag → concrete cited study and relation to our task releases**

Before: “相关材料信息学研究指出，样本规模有限、数据来源异质及性能标签缺失是影响材料机器学习建模的重要因素~\cite{SmallDataMaterialsML2023,Borg2020_MPEAPropertiesPhases}。因此，本文将文献记录整理为面向不同预测目标的任务数据集……。”

After: “Xu 等在材料小数据机器学习综述中讨论了样本规模和数据质量对模型构建的影响；Borg 等汇编多主元合金的力学性能及相结构数据，呈现了不同来源记录在加工信息与性能标签上的差异~\cite{SmallDataMaterialsML2023,Borg2020_MPEAPropertiesPhases}。为利用这些具有不同标签的记录，本文在统一成分描述的基础上按预测目标组织任务数据集……。”

Effect: clear literature-object-method-result and exact reason for six task-specific datasets. No new dataset property.

**2. P2: avoid a generic union statement without naming comparison basis**

Before: “各任务记录在 Fe--Co--Ni--Cr 主元素空间内形成较宽覆盖，同时在 Al、Ti 和 Al+Ti 方向上保留明显的变化范围，说明数据集能够支撑从基体成分到 Al/Ti 调控路径的联合分析。”

After: “各任务记录在 Fe--Co--Ni--Cr 主元素空间内形成较宽覆盖，在 Al、Ti 和 Al+Ti 方向上也保留明显的变化范围，使基体配比与 Al/Ti 合金化程度的差异能够在同一描述符空间中比较。”

Effect: name the actual axes and comparison, not an untested general analytical promise. Fig4a plotted task membership bug still open in audit.

**3. P3: distinguish literature record variability from composition-only causation**

Before: “这些结果表明，现有数据保留了较大的力学性能变化范围，同时为高硬度与高强度区间提供了一定数量的观测样本。不同性能的分布特点使各任务具有相应的筛选作用……”

After: “这些分布保留了文献记录中较大的力学性能变化范围，也为高硬度与高强度区间提供了可用于阈值辨识的观测样本。Li 等利用成分、加工和结构信息开展高熵合金硬度回归与分类预测；Zhang 等通过元素数值描述改进了高熵合金的相分类与硬度回归模型~\cite{CompositionHardnessHEA2023,Zhang2025_ElementalNumericHEA}。在本文的任务分工中……”

Effect: preserve all 530/1067/538/617 counts and thresholds and make cited models' scope precise. Do not imply Zhang validates measured high-strength or EL labels.

**4. P4: expose non-exclusive label structure and exact paper contribution**

Before: “相标签数据进一步反映出多主元合金相组成信息的多样性与不均衡性。图~\ref{fig:data_task_role}c 显示……该结构说明相风险数据具有明显的多标签特征，对于含 Al/Ti 的 Fe--Co--Ni--Cr 体系……”

After: “相风险数据中的不同相标签可以共现，但各标签的出现频次并不均衡。图~\ref{fig:data_task_role}c 显示……He 等结合 CALPHAD、机器学习和实验方法研究 BCC/FCC 双固溶体合金，Zhao 等通过可解释描述符开展高熵合金相预测~\cite{He2025_BCCFCC_RHEA,Zhao2024DescriptorPhaseMap}。这些研究为固溶体与竞争相的区分提供了参考……”

Effect: separate our Fig4c multi-label observation from independent phase prediction/experimental evidence; no claim those papers use the same nine-tag coding.

**5. P5: compressed list → concrete task-wise rationale**

Before: “综合图~\ref{fig:data_task_role} 可以看出，本研究的数据集满足后续多目标筛选的输入需求……鉴于此，本文采用分任务建模的方法……”

After: “图~\ref{fig:data_task_role} 所示的成分、性能和相信息为后续分任务筛选提供了不同层面的输入……由于不同任务的实测标签并不完全对应相同的合金记录，本文采用分任务建模……”

Effect: state the reason for the approach explicitly and connect Fig4 to next 4.2 model evaluation.

## D. Scientific facts protected, open items and build status

- The original 5 prose paragraphs, headings/labels and single Figure4 input remain. All 21 extracted sample count/threshold/phase-frequency numeric tokens match the approved PR18 text in exact order: 530, 94.7, 1183.0, 159, 586, 30.0, 1067, 538, 1170, 1344, 30, 617, 27.5, 4090, 2465, 2106, 1616, 448, 207, 176, 64.
- All 3 citation groups and 6 unique keys are byte-for-byte preserved; no citation numbers manually assigned.
- Section4.2–4.7, source 1–3, conclusions, figure and table sources, frozen data and models unchanged.
- **Unresolved Figure4a upstream issue:** per-task median/IQR curves from v4 plotting can be affected by global composition deduplication and undefined Al/Ti values. This needs figure-source QA before strong task-wise curve claims; a prose polish does not repair it.
- **Elongation threshold evidence:** earlier review counted 13/617 within ±1 percentage point of 27.5%; the previous PR18 neutral phrase “仍有样本分布” is retained, no claim of sample density sufficiency.
- Journal 2025 official JIF evidence for Li 2023 (JAC) was pending in PR18; no unsupported claim of a verified 2025 JIF is added here.
- No local XeLaTeX/BibTeX compilation or PDF rendering performed by this GitHub-only update; needs formal local build before merging. User did not request manuscript-wide science rewriting in this task.

## E. Skill changes and future application

Modified:
- `local_skills/hea-v7-literature-writing-audit/SKILL.md`
- `local_skills/hea-v7-literature-writing-audit/references/low_ai_academic_style.md`
- `.agents/skills/hea_manuscript_writer/SKILL.md`
Created:
- `local_skills/hea-v7-literature-writing-audit/references/seven_dimension_scientific_polishing_protocol.md`

Future editing follows author seven dimensions, full manuscript context, minimal scientific diff, complete output and contextual before/after comparison; no ungrounded stylistic “AI-detection” claims.
