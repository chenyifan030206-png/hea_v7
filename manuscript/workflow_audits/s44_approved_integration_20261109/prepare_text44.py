"""Mechanical normalization of the supplied author text; emit apply_patch only."""
from integrate44 import *
s=SOURCE.read_text(encoding='utf-8-sig')
part=s[s.index('前述 SHAP'):s.index('## 四、')].replace('\\\\','\\')
lead=part.split('**Table 3.')[0].strip()
tail=part[part.index('图 9 并列展示'):].strip()
tabletex=r'''\begin{table*}[!t]
\centering
\caption{Nominal compositions, Pareto ranks, screening roles, applicability-domain status and evidence scores of the four core validation candidates.}
\label{tab:validation_compositions}
\small
\setlength{\tabcolsep}{2pt}
\renewcommand{\arraystretch}{1.12}
\begin{tabularx}{\textwidth}{@{}l >{\raggedright\arraybackslash}X c >{\raggedright\arraybackslash}p{0.17\textwidth} c *{5}{r}@{}}
\toprule
Alloy & \shortstack[l]{Nominal composition\\(at.\%)} & \shortstack{Pareto\\rank} & Screening role & Domain & \(T_1\) & \(T_2\) & \(T_3\) & \(T_4\) & \(T_5\) \\
\midrule
A & Fe22Co21Ni32Cr16Al4Ti5 & 0 & Phase-compatible & OOD & 0.541 & 0.457 & 0.751 & 0.979 & 0.350 \\
B & Fe25Co19Ni23Cr23Al4Ti6 & 0 & Primary & ND & 0.844 & 0.945 & 0.349 & 0.979 & 0.750 \\
C & Fe24Co20Ni23Cr23Al4Ti6 & 0 & Near-neighbor perturbation & ND & 0.712 & 0.956 & 0.396 & 0.979 & 0.750 \\
D & Fe20Co16Ni34Cr24Al4Ti2 & 0 & Ductility-safe & OOD & 0.434 & 0.292 & 0.971 & 0.933 & 0.350 \\
\bottomrule
\end{tabularx}
\end{table*}'''
body=lead+'\n\n'+tabletex+'\n\n'+r'\input{figures/fig9/fig9}'+'\n\n'+tail
body=body.replace('建立候选成分的优先级关系。','建立候选成分的优先级关系。多目标合金设计需要同时考虑性能目标与设计约束~\\cite{Khatamsaz2023_ConstrainedMOBO}。',1)
for a,b in [('图 8(a)',r'Fig.~\ref{fig:candidate_prioritization}(a)'),('图 8(b)',r'Fig.~\ref{fig:candidate_prioritization}(b)'),('图 8(c)',r'Fig.~\ref{fig:candidate_prioritization}(c)'),('图 8',r'Fig.~\ref{fig:candidate_prioritization}'),('图 9',r'Fig.~\ref{fig:validation_evidence_heatmap}'),('表 3',r'Table~\ref{tab:validation_compositions}')]:body=body.replace(a,b)
body=body.replace('–','--').replace('—','--')
body=re.sub(r'(?<!\\)%',r'\%',body)
for num in ['75,885','1,217','1,401','72,289','12,927','50,388','12,570']:body=body.replace(num,num.replace(',',r'{,}'))
body=body.replace('可以进一步比较不同筛选依据在成分空间中的分布差异。','可以进一步比较不同筛选依据在成分空间中的分布差异。\n\n'+r'\input{figures/fig8/fig8}',1)
new=r'\subsection{适用域约束下的候选优先级与验证成分选择}'+'\n'+r'\label{subsec:candidate_prioritization}'+'\n\n'+body+'\n\n'
write('SECTION_4_4_INTEGRATED.tex',new)
before=(ROOT/S4).read_bytes();pre,old,post=split_s44(before)
write('AUTHOR_PROSE_BASELINE.md',part)
fig8=r'''\begin{figure*}[!t]
\centering
\includegraphics[width=\textwidth]{figures/fig8/fig8.png}
\caption{Candidate-space distribution and multi-objective prioritization of Fe--Co--Ni--Cr--Al--Ti nominal compositions. (a) Mean screening response \(S_{1-4}\) calculated from \(T_1\)--\(T_4\). (b) Distribution of candidates in the first three Pareto fronts. (c) Applicability-domain support \(T_5\). A--D denote the four core validation candidates. Black and red marker outlines indicate near-domain (ND) and out-of-domain (OOD) status, respectively. \(C_1^*\) and \(C_2^*\) are two-dimensional display coordinates derived from the nominal compositions using centered log-ratio transformation, standardization and robust display scaling.}
\label{fig:candidate_prioritization}
\end{figure*}
'''
fig9=r'''\begin{figure}[!t]
\centering
\includegraphics[width=\columnwidth]{figures/fig9/fig9.png}
\caption{Screening-evidence matrix of the four core validation candidates A--D. Columns correspond to hardness benefit (\(T_1\)), strength threshold (\(T_2\)), ductility safety (\(T_3\)), phase compatibility (\(T_4\)) and applicability-domain support (\(T_5\)). Colors and numerical annotations indicate the normalized evidence scores.}
\label{fig:validation_evidence_heatmap}
\end{figure}
'''
patch='*** Begin Patch\n'
for path,oldtext,newtext in [(S4,norm(old),new),(F8,norm((ROOT/F8).read_bytes()),fig8),(F9,norm((ROOT/F9).read_bytes()),fig9)]:
    patch+='*** Update File: '+path+'\n@@\n'+''.join('-'+l+'\n' for l in oldtext.splitlines())+''.join('+'+l+'\n' for l in newtext.splitlines())
patch+='*** End Patch\n'
print(patch)
