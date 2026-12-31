from shared import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
plt.rcParams.update({'font.family':'Arial','axes.spines.top':False,'axes.spines.right':False,'font.size':11,'text.color':'#17394a'})
def read(n):return pd.read_csv(P/(n+'.csv'))
def finish(fig,n):
    fig.tight_layout()
    fig.savefig(P/(n+'.png'),dpi=210,bbox_inches='tight')
    plt.close(fig)
c=['#136b80','#c45530','#523d82','#879baa']
a=read('diagnostics')
fig,ax=plt.subplots(figsize=(8,4.3))
for i,(k,label) in enumerate([('metabolic_W','Metabolic rate (43 species)'),('BMR_O2','Basal oxygen use (31 species)')]):
    b=a[a.trait==k].head(4)
    y=np.arange(4)+i*.25
    ax.hlines(y,b.min_delete,b.max_delete,color=c[i],lw=2)
    ax.scatter(b['size'],y,c=c[i],s=48,label=label)
ax.set_yticks(np.arange(4)+.125,['100 nodes','200 nodes','300 nodes','200 nodes, thinned'])
ax.axvline(0,color='#aaa',ls='--');ax.invert_yaxis();ax.set_xlabel('Standardized PGLS slope   /   Lines show leave-one-species-out ranges')
ax.set_title('Metabolism and longest H1 interval',loc='left',weight='bold')
ax.legend(frameon=False,fontsize=9,loc='upper center',bbox_to_anchor=(.5,-.21),ncol=2)
finish(fig,'scale')
g=read('damage').merge(S[['Filename','key']])
g=g[g.key.isin(D.index)].groupby(['key','kind','strategy','fraction'])[['eff_loss','giant']].mean().reset_index()
save(g,'species_curves')
for col in ['eff_loss','giant']:
    fig,ax=plt.subplots(figsize=(7,4.5))
    for i,((kind,mode),t) in enumerate(g.groupby(['kind','strategy'])):
        v=t.groupby('fraction')[col].median()
        ax.plot(v.index,v,color=c[i],lw=2.3,ls='--' if mode=='random' else '-',label=kind+' / '+mode)
    ax.set(xlabel='Fraction removed',ylabel='Relative efficiency loss' if col=='eff_loss' else 'Largest component / 200')
    ax.set_title('Median response across 92 species',loc='left',weight='bold')
    ax.legend(frameon=False,fontsize=9)
    finish(fig,col)
r=read('scores');fig,ax=plt.subplots(figsize=(9,5))
w=r[r.model!='baseline'].pivot(index='trait',columns=['validation','model'],values='delta_R2')
ax.imshow(w,cmap='RdBu_r',vmin=-.45,vmax=.45,aspect='auto')
ax.set_yticks(range(len(w)),w.index)
ax.set_xticks(range(6),[a+'\n'+b for a,b in w.columns])
for (i,j),v in np.ndenumerate(w.values):ax.text(j,i,f'{v:+.3f}',ha='center',va='center',color='white' if abs(v)>.26 else '#172938')
ax.set_title('Change in out-of-fold R² versus size and order baseline',loc='left',weight='bold')
finish(fig,'prediction')
m=read('models');b=m[m.family=='bat'].pivot(index='feature',columns='model',values='beta').loc[pd.read_csv(Q/'network_dictionary.csv').feature,['raw','density','volume','resolution','full','phylo_raw','phylo_full']]
fig,ax=plt.subplots(figsize=(8,8))
im=ax.imshow(b,cmap='RdBu_r',vmin=-2,vmax=2,aspect='auto')
ax.set_xticks(range(7),b.columns,rotation=30,ha='right')
ax.set_yticks(range(len(b)),b.index);fig.colorbar(im,ax=ax,label='Bat contrast (SD)')
ax.set_title('Bats versus other mammals',loc='left',weight='bold')
finish(fig,'bat')
for k in ['PC1','PC2']:
    l=read('loadings').set_index('feature')[k]
    print(l.loc[l.abs().nlargest(5).index])
print(m[(m.model=='phylo_full')&m.feature.isin(['lambda2','random_auc','attack_gap'])][['feature','beta','lower','upper','q_phase4']])
print(m[m.feature.str.endswith('h1_entropy')&m.trait.eq('metabolic_W')][['feature','beta','q_phase4']])
print(m[(m.family=='topology')].groupby('trait').q_phase4.min())
print(read('species_damage').apply(lambda x:x.nunique()).head())
