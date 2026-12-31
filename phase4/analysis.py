from predict import *
from scipy.optimize import linear_sum_assignment
from scipy.cluster.hierarchy import linkage,fcluster
from scipy.linalg import solve_triangular
threadpool_limits(1)
cov=pd.read_csv('results/phase2/verified/covariance.csv',index_col=0)
def std(x):return (x-x.mean())/x.std()
res=[]
def fit(fam,Y,x,k,controls,phy=True,name='main'):
    if 'density' in controls and 'density' in Y:
        res.append([fam,name,x.name,'density',0,'self control',*[np.nan]*4,''])
        Y=Y.drop(columns='density')
    if Y.notna().sum().nunique()>1:
        for n in Y.notna().sum().unique():
            fit(fam,Y.loc[:,Y.notna().sum()==n],x,k,controls,phy,name)
        return
    a=pd.concat([Y,x.rename('_x'),controls],axis=1).dropna()
    n=len(a);reason=''
    if n<15:reason='small N'
    elif k=='binary' and min(a._x.sum(),n-a._x.sum())<5:reason='sparse group'
    elif a._x.nunique()<2:reason='constant'
    if not reason:
        z=np.log(a._x) if k=='log' else a._x
        X=np.column_stack([np.ones(n),std(a[controls.columns]),z if k=='binary' else std(z)])
        y=std(a[Y.columns]).fillna(0).values
        if phy:
            L=np.linalg.cholesky(cov.loc[a.index,a.index])
            X=solve_triangular(L,X,lower=True);y=solve_triangular(L,y,lower=True)
        if np.linalg.matrix_rank(X)<X.shape[1]:reason='singular'
    if not reason:
        B=np.linalg.lstsq(X,y,rcond=None)[0];df=n-X.shape[1]
        se=np.sqrt(np.linalg.inv(X.T@X)[-1,-1]*((y-X@B)**2).sum(0)/df)
        p=2*st.t.sf(abs(B[-1]/np.where(se>1e-10,se,np.nan)),df)
        ci=st.t.ppf(.975,df)*se
    for i,f in enumerate(Y):
        bad=reason or ('constant outcome' if not np.isfinite(p[i]) else '')
        res.append([fam,name,x.name,f,n,bad,*([np.nan]*4 if bad else [B[-1,i],B[-1,i]-ci[i],B[-1,i]+ci[i],p[i]]),'|'.join(D.index.difference(a.index))])
size=np.log(D[['mass','BR']])
def screen(fam,Y,traits=T):
    for t in traits.itertuples():
        ctrl=size.drop(columns=['mass'] if t.trait=='mass' else ['BR'] if t.trait in ['brain_volume','volume_ratio'] else [])
        fit(fam,Y,D[t.trait],t.kind,ctrl)
Z=null()
print('null missing',Z.isna().sum().sum(),flush=True)
screen('nulls',Z)
tda=pd.read_csv(P/'tda.csv.gz')
parts=[]
for (n,m),g in tda.groupby(['nodes','method']):
    y=aggregate(g.set_index('Filename').drop(columns=['nodes','method'])).add_prefix(f'{n}_{m}_')
    parts.append(y)
    screen('topology',y,T[T.trait.isin(['metabolic_W','BMR_O2','temperature_K','Chiroptera'])])
multi=pd.concat(parts,axis=1)
save(multi.reset_index(),'multiscale')
old=D[pd.read_csv(Q/'network_dictionary.csv').feature]
qual=aggregate(S.set_index('Filename')[['SNR','DTI resolution']])
bat=D.Chiroptera
cluster=pd.read_csv(Q/'clusters.csv').set_index('key').cluster.reindex(D.index)
def bats(y):
    controls={'raw':size[[]],'density':D[['density']],'volume':size[['BR']],'resolution':qual[['DTI resolution']],'full':pd.concat([size,D[['density']],qual],axis=1)}
    for n,v in controls.items():
        fit('bat',y,bat,'binary',v,False,n)
        if n in ['raw','full']:fit('bat',y,bat,'binary',v,True,'phylo_'+n)
    a=std(y)[bat==1]
    return pd.DataFrame(dict(bat_mean=y[bat==1].mean(),others=y[bat==0].mean(),cluster8_minus_other7_SD=a[cluster[bat==1]==1].mean()-a[cluster[bat==1]!=1].mean()))
damage=pd.read_csv(P/'damage_stats.csv')
e=damage.groupby(['Filename','kind','strategy'])[['eff_auc','eff_half','giant_auc','giant_half','second_peak']].mean().unstack(['kind','strategy'])
e.columns=['_'.join(x) for x in e.columns]
e=aggregate(e)
save(e.reset_index(),'species_damage')
screen('damage',e)
allx=pd.concat([old,Z,multi,e],axis=1).copy()
save(allx.reset_index(),'features')
save(bats(allx).rename_axis('feature').reset_index(),'bat_profile')
allx.corr('spearman').to_csv(P/'correlation.csv')
# full 92-species PCA with missing values set to feature mean after standardization
x=std(allx.loc[:,allx.std()>1e-10]).fillna(0)
def pca(x):
    u,s,v=np.linalg.svd(x,full_matrices=False)
    return u*s,s*s/s.dot(s),v
u,v,w=pca(x.values)
axes=pd.DataFrame(u[:,:5],index=D.index,columns=['PC'+str(i) for i in range(1,6)])
save(axes.reset_index(),'axes')
save(pd.DataFrame(w[:5].T,index=x.columns,columns=axes.columns).rename_axis('feature').reset_index(),'loadings')
rng=np.random.default_rng(seed)
stability=[]
for i in range(200):
    a=x.values[rng.integers(len(x),size=len(x))]
    h=pca(a-a.mean(0))[2][:10]
    sim=abs(w[:5]@h.T)
    j,k=linear_sum_assignment(-sim)
    stability.append(sim[j,k])
save(pd.DataFrame(stability,columns=axes.columns),'bootstrap')
save(pd.DataFrame(dict(axis=axes.columns,variance=v[:5],median=np.median(stability,0),p05=np.quantile(stability,.05,axis=0))),'stability')
screen('axes',axes)
# cluster sensitivity
a=old.drop(columns='degree_mean')
out=[]
for label,y in [('old',a),('residual',a),('alt',pd.read_csv(Q/'alternative.csv').set_index('key').loc[D.index,a.columns]),('expanded',x)]:
    if label=='residual':
        H=np.column_stack([np.ones(len(D)),std(pd.concat([size,D[['density']],qual],axis=1))])
        y=y-H@np.linalg.lstsq(H,y,rcond=None)[0]
    z=std(y.loc[:,y.std()>1e-9]).fillna(0)
    ids=fcluster(linkage(z,method='ward'),3,criterion='maxclust')
    for k in range(1,4):
        members=set(D.index[ids==k]);base=set(D.index[cluster==1])
        out.append([label,k,len(members),bat[ids==k].sum(),len(members&base),len(members&base)/len(members|base),'|'.join(sorted(members))])
save(pd.DataFrame(out,columns='mode cluster n bats original8 jaccard keys'.split()),'clusters')
r=pd.DataFrame(res,columns='family model trait feature n reason beta lower upper p excluded'.split())
ok=r.p.notna()
r.loc[ok,'q_phase4']=st.false_discovery_control(r.loc[ok,'p'])
r.loc[ok,'q_family']=r[ok].groupby('family').p.transform(lambda a:st.false_discovery_control(a))
save(r,'models')
print(x.shape,r.groupby('family').p.count(),r[r.q_phase4<.05].groupby('family').size())
