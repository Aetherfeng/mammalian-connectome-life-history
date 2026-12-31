from pathlib import Path
import sys,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd,numpy as np
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
O=Path('results/phase2/verified')
skill=Path.home()/'.codex/skills/nature-figure/scripts'
sys.path.insert(0,str(skill))
plt.rcParams.update({'font.family':'Arial','font.size':10,'axes.spines.right':False,'axes.spines.top':False,'text.color':'#20384b','axes.labelcolor':'#20384b','xtick.color':'#20384b','ytick.color':'#20384b'})
def export(fig,name):
    if skill.exists():
        from audit_panel_alignment import require_matplotlib_panel_alignment
        require_matplotlib_panel_alignment(fig,json_out=O/(name+'_layout.json'))
    fig.savefig(O/(name+'.png'),dpi=300,facecolor='white')
    fig.savefig(O/(name+'.pdf'))
    plt.close(fig)
a=pd.read_csv(O/'exploratory_associations.csv')
a=a[a.feature!='h1_observed']
names=['Targeted attack AUC','Random removal AUC','Random − targeted','H1 count','H1 total persistence','Binary modularity','Weighted modularity','Global efficiency','Network density','Second eigenvalue','Largest eigenvalue','Spectral entropy']
v=a.pivot(index='feature',columns='model',values='estimate').loc[a.feature.unique(),['spearman','OLS','PGLS']].values
fig,ax=plt.subplots(figsize=(7.8,6.5))
fig.subplots_adjust(left=.51,right=.96,bottom=.16,top=.8)
fig.text(.04,.934,'Network features and mammalian traits',weight='bold',fontsize=16)
fig.text(.04,.88,'Unadjusted rank correlations and standardized regression coefficients',fontsize=10)
cmap=LinearSegmentedColormap.from_list('div',['#135787','#f6f7f4','#b2432f'])
lim=max(.6,abs(v).max())
ax.imshow(v,cmap=cmap,vmin=-lim,vmax=lim,aspect='auto')
ax.set_xticks(range(3),['Spearman ρ','OLS β','PGLS β'])
ax.xaxis.tick_top()
ax.set_yticks(range(12),names)
ax.tick_params(length=0,pad=8)
for sp in ax.spines.values():sp.set_visible(False)
for (i,j),value in np.ndenumerate(v):
    ax.text(j,i,f'{value:+.2f}',ha='center',va='center',color='white' if abs(value)>.61*lim else '#162e40')
for y,label,n in [(0,'Lifespan',89),(7,'Metabolism',45),(9,'Adult mass',89)]:
    fig.text(.04,.8-(y+.5)*.64/12,label,weight='bold',va='center')
    fig.text(.04,.8-(y+1.35)*.64/12,f'n = {n}',fontsize=9,va='center')
    if y:ax.axhline(y-.5,color='white',lw=3)
fig.text(.04,.085,'Blue indicates negative estimates and red indicates positive estimates.',fontsize=9)
fig.text(.04,.05,'Models adjust for brain volume and, except for adult mass, body mass. PGLS accounts for ancestry.',fontsize=9)
export(fig,'correlation_heatmap')
s=pd.read_csv(O/'species_network_features.csv').dropna(subset=['life'])
fig,ax=plt.subplots(figsize=(7.3,5.3))
fig.subplots_adjust(left=.14,right=.95,bottom=.19,top=.8)
fig.text(.065,.922,'Lifespan and robustness to targeted removal',weight='bold',fontsize=15)
fig.text(.065,.858,'89 species     •     Spearman ρ = 0.164     •     Two-sided P = 0.124')
ax.grid(axis='y',color='#e0e8ec',lw=.8)
ax.set_axisbelow(True)
for mask,color,label in [(s.n_scans==1,'#bc6527','One scan'),(s.n_scans>1,'#147784','Multiple scans')]:
    ax.scatter(s.targeted_auc[mask],s.life[mask],s=38,c=color,alpha=.83,edgecolor='white',lw=.55,label=label)
ax.set_xlabel('Area under the largest-component curve',labelpad=8)
ax.set_ylabel('Maximum recorded lifespan (years)',labelpad=9)
ax.legend(loc='upper left',frameon=False)
fig.text(.065,.04,'One point per species. Nodes were removed in descending order of their initial degree.',fontsize=9)
export(fig,'lifespan_vs_robustness')
