from pathlib import Path
import json,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib import font_manager
root = Path(__file__).resolve().parents[3]
d=json.loads((root / 'stages' / '05_数据集' / 'outputs' / '核对数据.json').read_text(encoding='utf8'))
names={f.name for f in font_manager.fontManager.ttflist}
ch=next((a for a in ['Noto Sans CJK SC','Noto Sans CJK JP','Microsoft YaHei','SimHei','SimSun'] if a in names),'DejaVu Sans')
plt.rcParams.update({'font.family':ch,'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.unicode_minus':False,'axes.edgecolor':'#647680'})
fig,ax=plt.subplots(figsize=(3.65,2.25),layout='constrained')
for k,col,label,ls,offset in [('TiNx_600','#00695F','氮化组','-',8),('TiFe0.8Cr0.2','#AD491F','未处理组','--',10)]:
 rows=[r for r in d['curves'][k]['5'] if 0<=r['t']<=2+1e-9]
 x,y=zip(*[(r['t'],r['q']) for r in rows]);q=y[-1]
 assert abs(x[-1]-2)<1e-9 and abs(q-next(r['uptake_wt_percent'] for r in d['extracted'] if r['sample']==k and r['mixed_cycle']==3))<1e-10
 ax.plot(x,y,ls,color=col,lw=1.7)
 ax.plot(2,q,'o',color=col,ms=4)
 ax.annotate(label+'  %.3f'%q,(2,q),xytext=(1,offset),textcoords='offset points',ha='right',color=col)
ax.set(xlim=(0,2.08),ylim=(-0.04,1.52),xticks=[0,0.5,1,1.5,2],yticks=[0,0.3,0.6,0.9,1.2,1.5],xlabel='吸氢时间（h）',ylabel='吸氢量（wt.%）')
ax.grid(axis='y',alpha=.2);fig.savefig(root / 'assets' / '图1_第三次混合气循环.png',dpi=360)
