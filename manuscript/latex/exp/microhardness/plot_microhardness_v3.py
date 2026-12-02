#!/usr/bin/env python3
"""Reproduce the approved A-D microhardness bar chart (mean and sample SD).
Single printed alloy outcome per group; n=10 positional technical indentations.
Source C: select the central consecutive points 5-14 among 18, top-to-bottom.
Source D: all 10 original points. No fitting or simulated data.
"""
from pathlib import Path
import argparse, csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

A_mean, A_sd = 376.77, 8.981
B_mean, B_sd = 472.60, 3.186778240724561
C_all = [285.8,392.6,394.6,376.6,376.6,430.0,425.3,427.6,418.4,416.2,394.6,392.6,382.5,361.6,291.9,306.9,293.2,305.5]
C_mid10 = C_all[4:14]
D_all = [304.1,293.2,321.7,308.4,295.9,285.4,320.1,321.7,327.8,337.5]
def mean_sd(a):
    a=np.asarray(a,dtype=float)
    return float(a.mean()),float(a.std(ddof=1))
cmean,csd=mean_sd(C_mid10)
dmean,dsd=mean_sd(D_all)
assert len(C_mid10)==len(D_all)==10
assert abs(cmean-402.54)<1e-8 and abs(csd-24.15372987069836)<1e-8
assert abs(dmean-311.58)<1e-8 and abs(dsd-16.82424176927779)<1e-8
labels=['A','B','C','D']
means=np.array([A_mean,B_mean,cmean,dmean])
sds=np.array([A_sd,B_sd,csd,dsd])
colors=['#5B8DB8','#C77B79','#6FAF8F','#9A8DBD']
plt.rcParams.update({'font.family':'DejaVu Serif',
  'mathtext.fontset':'dejavuserif','axes.linewidth':1.0,
  'xtick.major.width':1.0,'ytick.major.width':1.0})
fig,ax=plt.subplots(figsize=(6.2,4.6),dpi=600)
fig.patch.set_facecolor('white');ax.set_facecolor('white')
x=np.arange(len(labels))
ax.bar(x,means,width=.62,color=colors,edgecolor='#404852',linewidth=.9,zorder=2)
# One-sided visual display: +1 sample SD; the lower bar is omitted by design.
upper_only=np.vstack([np.zeros_like(sds),sds])
ax.errorbar(x,means,yerr=upper_only,fmt='none',ecolor='#1F252B',
            elinewidth=1.8,capsize=5.2,capthick=1.8,zorder=4)
ax.scatter(x,means,s=18,color='#1F252B',zorder=5)
for i,(m,s) in enumerate(zip(means,sds)):
    ax.text(i,m+s+10,f'{m:.2f} ± {s:.2f}',ha='center',
            va='bottom',fontsize=10,color='#1F252B')
ax.text(.985,.96,'n = 10 for all groups',transform=ax.transAxes,
        ha='right',va='top',fontsize=9.2,color='#47525E')
ax.set_xticks(x);ax.set_xticklabels(labels,fontsize=12)
ax.set_ylabel('Microhardness (HV0.2)',fontsize=12)
ax.set_ylim(0,560);ax.set_xlim(-.55,3.55)
ax.set_yticks(np.arange(0,561,100));ax.tick_params(axis='y',labelsize=10.5)
ax.grid(axis='y',linestyle='--',linewidth=.6,alpha=.35,zorder=1)
ax.spines['top'].set_visible(False);ax.spines['right'].set_visible(False)
fig.tight_layout(pad=.8)
p=argparse.ArgumentParser()
p.add_argument('--outdir',type=Path,default=Path(__file__).resolve().parent/'figure_exports')
a=p.parse_args();a.outdir.mkdir(parents=True,exist_ok=True)
fig.savefig(a.outdir/'Microhardness_ABCD_V3_middle10_upperSD.png',
            dpi=600,bbox_inches='tight',facecolor='white')
fig.savefig(a.outdir/'Microhardness_ABCD_V3_middle10_upperSD.svg',
            bbox_inches='tight',facecolor='white')
plt.close(fig)
print({k:(round(m,6),round(s,6)) for k,m,s in zip(labels,means,sds)})
