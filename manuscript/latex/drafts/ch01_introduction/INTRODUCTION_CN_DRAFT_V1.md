# Introduction 中文初稿 V1

合金设计的难点通常不在于把强度或硬度单独推高，而在于让强化收益、延性保持和相稳定处在同一可验证窗口内。高强化策略常伴随裂纹敏感性增加或塑性损失，因此强韧协同设计需要面对性能折中和相选择风险，而不能只追逐单一性能峰值\cite{Gludovatz2014_CantorToughness,Li2016_TRIPHEA,George2019_NatRev}。

High-entropy alloys 和 multi-principal-element alloys 提供了高维成分自由度，可调节晶体结构、局域化学环境和变形机制，形成传统合金难以覆盖的成分--相--性能组合。但自由度本身并不保证性能优势；它同样会放大元素耦合和相选择复杂性，使经验试错难以判断哪些成分值得进入实验验证\cite{Yeh2004_HEA,Cantor2004_Equiatomic,George2019_NatRev}。

FeCoNiCrAlTi 正处在这种机会与风险的交界处。Fe/Co/Ni/Cr 可支撑多主元基体，Al/Ti 则带来有序相、析出强化和结构调控可能；但同一元素组合也可能推动 B2、Laves、Ti-rich 等相风险。因此，该体系不能按“Al/Ti 越多越强”的线性逻辑处理，而需要同时评估强化潜力、相兼容性和变形安全边界\cite{He2016_PrecipitationHEA,Guo2011_VEC,Troparevsky2015_SinglePhaseCriteria}。

Machine learning 可以压缩高维合金空间，在有限数据基础上构建 property-oriented surrogate models。已有研究将材料描述符和任务化模型用于性能预测、相设计和候选筛选。然而，若模型输出只被转化为单目标预测或简单加权总分，强化、延性、相兼容性和适用域之间的冲突会被遮蔽。模型输出应被组织为筛选证据，而不是实验事实\cite{Ward2016_GeneralPurposeDescriptors,Wen2019_HEAML,Zhou2019_PhaseML,Giles2022_RHEA}。

基于此，本文提出 multi-objective collaborative screening framework，在 FeCoNiCrAlTi 成分空间中识别面向实验闭环的 validation compositions。该框架将 strengthening benefit、strength threshold、ductility-informed safety、phase compatibility 和 applicability-domain evidence 组织为互补证据线路，并通过 Pareto-guided prioritization 与 reference-profile consensus 处理多目标冲突。由此得到的 VC 系列不是计算阶段的最优性声明，而是带有明确实验角色的验证对象\cite{Ling2017_MLMaterialsDesign,Lookman2019_ActiveLearning}。

实验上，本文以 laser-cladding validation 连接计算筛选与涂层制备。VC-2、VC-3 和 VC-4 用于优先检验 L1₂/γ′ 相关析出强化窗口，VC-1、VC-5 和 VC-6 用于检验框架在真实制备条件下的迁移能力。后续验证将围绕 composition transfer、phase constitution、mechanical response 以及 mechanism / transferability criteria 展开；其中 nominal powder recipe 只是设计输入，actual coating composition 需要由 EDS/EPMA 确认，L1₂/γ′ 相关结论也必须依赖 TEM-based evidence\cite{Gong2023_LaserCladdingOverview,Liu2025_MLCladdingStrengthDuctility}。
