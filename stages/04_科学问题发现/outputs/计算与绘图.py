"""从已提取的文献源数据重算差值并绘图。依赖 matplotlib。"""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[3]
data = json.loads((root / 'stages' / '05_数据集' / 'outputs' / '核对数据.json').read_text(encoding='utf-8'))
comparisons = data['comparison']
for row in comparisons:
    assert abs(row['coated'] - row['uncoated'] - row['difference_percentage_points']) < 1e-12
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw={'width_ratios':[1.5,1]})
x = [row['mixed_cycle'] for row in comparisons]
axes[0].plot(x, [row['uncoated'] for row in comparisons], 'o-', color='#a14e38', label=r'Uncoated TiFe$_{0.8}$Cr$_{0.2}$')
axes[0].plot(x, [row['coated'] for row in comparisons], 's-', color='#167967', label=r'TiN$_x$_600')
for row in comparisons:
    axes[0].annotate(f"{row['uncoated']:.3f}", (row['mixed_cycle'],row['uncoated']),xytext=(0,-18),textcoords='offset points',ha='center',color='#a14e38')
    axes[0].annotate(f"{row['coated']:.3f}", (row['mixed_cycle'],row['coated']),xytext=(0,9),textcoords='offset points',ha='center',color='#167967')
axes[0].set(xticks=x,ylim=(-.16,1.65),xlabel='Cycle in CO2/H2 mixture',ylabel='Hydrogen uptake at 2 h (wt.%)',title='Matched exposure cycles')
axes[0].legend(loc='center',bbox_to_anchor=(0.65,0.55),fontsize=9,frameon=False)
axes[0].grid(axis='y',alpha=.15)
axes[1].bar([0,1],[1.78,1.4],color=['#a14e38','#167967'],width=.6)
for i,v in enumerate([1.78,1.4]): axes[1].text(i,v+.04,f'{v:.2f}',ha='center')
axes[1].set(xticks=[0,1],xticklabels=['Uncoated',r'TiN$_x$_600'],ylim=(0,2.1),ylabel='Pure-H2 maximum uptake (wt.%)',title='Capacity cost in pure H2')
axes[1].grid(axis='y',alpha=.15)
fig.subplots_adjust(bottom=.28,top=.86,wspace=.4)
fig.text(.08,.11,'Mixture tests: 20 C; initial H2 partial pressure 30 bar; initial CO2 10 mol%.',fontsize=10)
fig.text(.08,.065,'Source: Cho et al. (2026), DOI 10.1038/s41467-026-79913-8; Fig 2b / Fig 2e source data.',fontsize=9)
fig.text(.08,.025,'2 h values extracted directly; pure-H2 values reported in article text. No uncertainty bars supplied.',fontsize=9)
fig.savefig(root / 'assets' / '文献005_同轮吸氢对比.png',dpi=180,facecolor='white')
plt.close(fig)
print('Recalculation verified; figure saved.')
