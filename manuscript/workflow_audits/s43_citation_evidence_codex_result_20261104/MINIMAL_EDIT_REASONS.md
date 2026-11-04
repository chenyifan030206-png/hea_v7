# Evidence-required changes only

Status: WRITING_IN_REVIEW. None applied to formal source. All ten prose paragraphs, their order, all SHAP numbers and all fifteen original citation identities are retained. The source has eleven nonempty blocks INCLUDING its heading, not eleven prose paragraphs.

## E01
Before: ~\cite{Lundberg2017_SHAP,Lee2022_MPEAPhaseInterpretability}。

After: ~\cite{Lundberg2017_SHAP}。多主元合金相分类研究也通过 breakdown 和 Ceteris Paribus 分析局部模型响应~\cite{Lee2022_MPEAPhaseInterpretability}。

Reason: Lee没有直接使用SHAP；拆分方法定义与相分类解释先例，不删作者引用。

## E02
Before: 尺寸失配与弹性刚度失配既可能产生协同强化，也可能因二者的组合方式不同而出现相互抵消

After: 单相 BCC 模型的原子模拟显示，尺寸失配与弹性刚度失配既可能产生协同强化，也可能因二者的组合方式不同而出现相互抵消

Reason: Liang研究对象为单相BCC alchemical模型；避免无限推广为真实多相涂层。

## E03
Before: 其物理意义在于，硬度达到较高水平往往需要足够的局部滑移阻力，而原子尺寸差异与弹性不均匀性能够共同改变位错穿越固溶体时的能量障碍

After: 其物理意义在于，硬度达到较高水平往往需要足够的局部滑移阻力，而单相 BCC 模型的原子模拟表明，原子尺寸差异与弹性不均匀性能够共同改变位错穿越固溶体时的能量障碍

Reason: 同一Liang来源用于不同任务的物理类比，保留其BCC模型适用范围。

## E04
Before: 当局部障碍过于集中，或不同区域的变形能力差异较大时，塑性应变容易在局部积累，并促进损伤萌生和扩展。~\cite{Feng2021_DuctileB2}。

After: 循环加载研究表明，当不同区域的变形能力差异较大时，局部应力集中可促进大尺寸带状 B2 相附近的裂纹萌生和扩展~\cite{Feng2021_DuctileB2}。

Reason: Feng Fig.4/6为疲劳裂纹，不是A–D单调拉伸；细B2反而可钝化裂纹，不能概括所有B2必脆。

## E05
Before: 剪切模量均值反映组成元素的整体弹性特征，不同晶体结构和化学键合环境对应的晶格刚度及局部变形阻力也存在差异

After: 剪切模量均值反映组成元素的整体弹性特征；单相 BCC 模型研究显示，尺寸与弹性刚度失配的组合能够改变局部滑移阻力

Reason: Liang未比较不同晶体相的形成稳定性；保留弹性背景，撤去该引文承担的跨结构鉴相推论。

## E06
Before: SS 标签则更关注原子尺寸错配及成分集中度，反映多元固溶体形成所涉及的几何匹配与化学相互作用条件

After: SS 标签则更关注原子尺寸错配及成分集中度；形成焓研究为多元固溶体与竞争化合物之间的化学稳定性提供了参考

Reason: SS特征排序为本项目源事实；Troparevsky仅直接支持形成焓/竞争相，不验证半径与成分集中度判相。

## E07
Before: 这与 Ni–Al 之间较强的化学结合及有序 B2 结构的形成倾向具有明确联系。~\cite{Feng2021_DuctileB2}。

After: 这与相关研究中观察到的富 Ni、Al 有序 B2 相相对应~\cite{Feng2021_DuctileB2}。

Reason: Feng EDS/SAED证实富NiAl的有序B2，不直接测定Ni-Al键能或本项目B2相。

## Gap and typography
G01 Yin2020 and G02 Zhang2026 inserted; G03 visibly pending. Normalize escaped tilde to LaTeX nonbreaking-space tilde, and join citation-before-full-stop punctuation. No actual figure label is invented: author `\ref{fig}` remains and must be resolved at a separately authorized integration. No scientific figure or number edited.
