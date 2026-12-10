# S4 experimental supplement — G/D source

Status: AUTHOR_ACCEPTED_CHAT_TEXT / NOT_CODEX_INTEGRATED. Source: author-supplied chat Markdown, 2026-12-10. Preserve prose; normalize Markdown escaping only when typesetting.

# **五、本轮对应的补充材料**

4.5所对应的支撑材料建议在现有S1–S3之后建立独立的 **S4. Supplementary experimental results and analysis**。

这一部分主要保存实验定量结果、辅助统计及计算方法。正文中的Fig. 9–13及其对应机制分析继续保留。

## **S4.1 Summary of mechanical properties**

建议将四组完整的力学数据汇总为一张补充表格。

**Table S. Mechanical properties and tensile-response parameters of alloys A–D.**

| Property                          | D       | B      | C      | A       |
| --------------------------------- | ------- | ------ | ------ | ------- |
| HV₀.₂                             | 311.58  | 472.60 | 402.54 | 376.77  |
| Hardness SD                       | 16.82   | 3.19   | 24.15  | 8.98    |
| Hardness CV (%)                   | 5.40    | 0.67   | 6.00   | 2.38    |
| Rp₀.₂ (MPa)                       | 384.23  | 646.16 | 578.10 | 665.19  |
| UTS (MPa)                         | 717.86  | 740.93 | 896.69 | 1040.35 |
| EL (%)                            | 42.83   | 0.60   | 8.69   | 26.61   |
| Strain at peak stress (%)         | 35.3408 | 0.5981 | 8.4979 | 24.3221 |
| Post-yield stress increment (MPa) | 333.63  | 94.77  | 318.59 | 375.16  |
| Tensile energy absorption (MJ/m³) | 265.63  | 2.73   | 68.90  | 246.34  |

以上数据与现有正式力学性能记录及四组机制集成审计中的数值一致。

正文不必再将所有数据逐项重复列出。各组机制分析只调用与本组科学问题直接相关的指标。

## **S4.2 Calculation of tensile-response parameters**

为进一步比较不同合金在初始塑性变形及后续承载阶段的力学响应，根据室温工程应力–应变曲线计算屈服后工程应力增量、相对承载增幅及拉伸吸收功密度。

屈服后工程应力增量定义为

\begin{equation}\
\Delta\sigma\_{\mathrm{post}}=UTS-R\_{\mathrm{p0.2}},\
\end{equation}

相对于初始屈服强度的工程应力增幅为

\begin{equation}\
\eta\_{\sigma}=\
\frac{UTS-R\_{\mathrm{p0.2}}}{R\_{\mathrm{p0.2}}}\
\times100%.\
\end{equation}

拉伸吸收功密度通过对工程应力–应变曲线积分计算：

\begin{equation}\
W_v=\int_0^{\varepsilon_f}\
\sigma\_{\mathrm{eng}}(\varepsilon),\mathrm{d}\varepsilon,\
\end{equation}

其中，$\sigma\_{\mathrm{eng}}$ 为工程应力，$\varepsilon_f$ 为总延伸率对应的工程应变。计算时将百分数形式的应变转换为无量纲应变，采用梯形积分法对原始应力–应变数据进行数值积分，并根据正式报告中的总延伸率确定积分终点。当积分终点位于相邻采样点之间时，采用线性插值确定相应应力。

各组合金的峰值工程应变由原始拉伸曲线获得，屈服强度、抗拉强度及总延伸率采用正式实验报告中的结果。上述指标用于比较不同材料的初始承载水平、屈服后工程应力增长及拉伸过程中的能量吸收能力。

这样，后续C和A中有关不同应变区间的应力增量、峰值应变和吸收功密度，可以使用统一的计算方法，不再重复介绍指标定义。

需要注意，屈服后工程应力增量不是加工硬化率，拉伸吸收功密度也不等同于断裂韧性。这些术语在全文中应保持一致。

## **S4.3 Elemental composition and derived material descriptors**

D的三个EDS测区、B的代表性测区、A的不同实测区域及C现有的元素分布记录，后续统一整理于该部分。

建议保留实际测得的元素原子分数、六元素归一化方法、原子半径离散度、剪切模量离散度、原子尺寸错配参数以及必要的VEC计算结果。具体描述符公式直接调用S2，不再重新展开。

完整EDS原始记录应从真实文件中提取。本轮核查时，D的独立成分审计CSV及拉伸曲线分析CSV在当前远端分支中未能直接打开，因此这里没有补造三个测区的逐元素数值，暂时沿用已经审定的实际成分范围。
