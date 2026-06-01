import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os

root = r'C:\Users\user\Desktop\科研小论文\hea_v7'
asset_dir = os.path.join(root, 'manuscript', 'figures', 'fig1_framework_v1', 'assets')
os.makedirs(asset_dir, exist_ok=True)

path = os.path.join(root, 'manuscript', 'workflow_audits', '_rep_cand_v1_collaborative_screening', '08_PARETO_FRONT_ASSIGNMENT.csv')
df = pd.read_csv(path, nrows=10000)
print('Loaded', len(df), 'rows')
print('O1 mean:', df['O1'].mean())
print('O4 mean:', df['O4'].mean())

fig, ax = plt.subplots(figsize=(4,3))
ax.scatter(df['O1'], df['O4'], s=2, alpha=0.1, rasterized=True)
ax.set_xlabel('O1 Strengthening benefit')
ax.set_ylabel('O4 Phase compatibility')
path_out = os.path.join(asset_dir, 'test.png')
fig.savefig(path_out, dpi=150, bbox_inches='tight')
print('Saved:', path_out)
plt.close()
