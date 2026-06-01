# AGENTS.md for hea_v7 manuscript workspace

## Scope
These instructions apply to files under `manuscript/`. They are stricter than generic writing guidance because this project has sealed scientific artifacts and explicit claim boundaries.

## Required behavior
1. Preserve scientific claim boundaries at all times.
2. Write section-by-section only; do not draft the full manuscript unless explicitly requested.
3. Perform a literature audit before drafting each section.
4. Use confident manuscript-safe wording.
5. Avoid self-weakening wording.
6. Avoid unsupported claims.
7. Keep LaTeX compilable.
8. Never modify scientific artifacts outside `manuscript/` and `reports/manuscript_setup/`.

## Protected artifacts
Do not modify:
- `dataset/`
- `data/releases/`
- `data/features/`
- sealed benchmark artifacts
- sealed deployment artifacts
- sealed candidate artifacts
- candidate-ranking outputs

## Manuscript-safe terms
Prefer:
- multi-objective collaborative screening
- validation-priority compositions
- applicability-domain indicators
- prediction-confidence evidence
- phase-compatibility filter
- held-out applicability assessment

## Avoid
Avoid self-weakening or unsupported terms such as:
- warning-labeled
- risky candidate
- failed gate
- poor generalization
- optimum alloy
- phase fraction prediction
- SHAP mechanism proof

## Drafting protocol
Before writing a section:
1. Read the relevant section plan and current project evidence.
2. Check the literature map for that section.
3. Identify allowed claims, forbidden claims, and missing evidence.
4. Draft only the requested section or subsection.
5. Keep placeholders explicit where evidence is pending.

## LaTeX protocol
- Preserve labels, macros, and section file boundaries.
- Do not delete placeholders unless replacing them with approved manuscript text.
- Keep figures and tables referenced by labels.
- Do not introduce journal-specific commands into shared section files unless wrapped by macros.

## AI-Scientist-v2 read-only inspiration rule

AI-Scientist-v2 may be used only as read-only workflow inspiration for manuscript planning. Do not clone, install, run, or adapt executable AI-Scientist-v2 code inside this project. Do not provide API keys, do not run external autonomous research agents, and do not execute LLM-written code.

Use only the adapted local skills under `manuscript/skills/` for:
- section ideation trees;
- claim-evidence alignment;
- literature-round planning;
- reviewer-style self-checking;
- introduction logic design.

These local skills are writing and planning protocols only. They cannot create new scientific results, change model outputs, insert unverified citations, or modify protected project artifacts.

## hea_v7 manuscript framework and writing rules

### Final manuscript structure
1. Introduction
2. Multi-objective collaborative screening framework
3. Materials and Methods
   - 3.1 Data foundation and task-role design
   - 3.2 Feature-optimized multi-task ML implementation
   - 3.3 Candidate-space construction and prioritization protocol
   - 3.4 Laser cladding and characterization
4. Results and Discussion
   - 4.1 Data adequacy and task-role support
   - 4.2 Feature-optimized model performance
   - 4.3 Descriptor interpretation and applicability evidence
   - 4.4 Applicability-aware CAND discovery
   - 4.5 Actual composition and phase constitution validation
   - 4.6 Mechanical response and strength-toughness validation
   - 4.7 Mechanism-informed design rule
5. Conclusions

### Core novelty hierarchy
1. Multi-objective collaborative screening framework.
2. Feature-optimized implementation.
3. Validation-priority CAND output.
4. Laser-cladding validation route.

### Figure 1 logic
Use Figure 1 as the narrative anchor for Section 2:
- knowledge-guided data foundation;
- multi-task collaborative screening engine;
- validation-priority CAND route;
- quality-assurance layer.

### Required wording
Use:
- validation-priority compositions;
- collaborative prioritization;
- phase-compatibility support;
- applicability-domain indicators;
- data-informed candidate space;
- descriptor interpretation;
- laser-cladding validation route.

### Forbidden wording
Avoid:
- optimum alloy;
- warning-labeled;
- risky candidate;
- failed gate;
- poor generalization;
- phase fraction prediction;
- L12 proof;
- SHAP proves mechanism;
- nominal equals actual coating composition.

### Writing style
Write in a concise, confident, top-journal style. Avoid method-list narration. Do not overemphasize routine split, model-pool, and tuning details in Section 2. Treat Section 2 as the framework section, not as Methods or Results.

## hea_v7 中文论文底稿写作规则

1. 先写中文底稿，后续由用户统一组织英文翻译。
2. 中文底稿必须服务 SCI 英文论文，不写成口语表达、项目汇报或科普说明。
3. 每一段必须有明确功能：提出问题、解释设计、承接图示、限定边界或引出实验。
4. 不以规避 AI 检测为目标；目标是减少 AI 腔，提高项目细节、证据密度和研究者判断。
5. 禁止伪造文献、指标、实验结果或候选排序。
6. 所有引用必须可核查；未核查文献只能进入 citation TODO，不得写成确定引用。
7. 常规方法简写，创新逻辑详写。数据划分、模型池、调参细节和常规 QA 优先放入 Methods 或 Supplementary。
8. Figure 1 是 Section 2 的叙事锚点；Section 2 应围绕图中的数据基础、多任务筛选引擎、CAND 验证路线和质量保证层展开。
