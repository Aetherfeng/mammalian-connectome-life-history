from atlas_data import *
from scipy import stats,cluster
from scipy.linalg import solve_triangular
def read(n):return pd.read_csv(P/(n+'.csv')).set_index('key')
d=read('atlas')
cov=pd.read_csv(O/'covariance.csv',index_col=0)
m=pd.read_csv(P/'trait_dictionary.csv')
cols=list(ff)
variants={'base':d}
for mode in ['strict','median','alternative']:
    q=read(mode)
    b=d.copy()
    b[q.columns]=q.reindex(d.index)
    b.brain_volume=b.BR
    b.volume_ratio=b.BR/b.mass
    variants[mode]=b
assert len(d)==92 and d.index.is_unique
def standard(z):return (z-z.mean(0))/z.std(0,ddof=1)
def fit(b,row,method,mode='base',drop=None):
    x=row.trait
    binary=row.kind=='binary'
    ctrl=[c for c in ['mass','BR'] if not (c=='mass' and x=='mass' or c=='BR' and x in ['brain_volume','volume_ratio'])]
    valid=b[x].notna()&b[cols].notna().all(axis=1)&b[ctrl].notna().all(axis=1)
    if drop:valid &= b.Order!=drop
    a=b[valid]; n=len(a)
    base=dict(trait=x,bio_family=row.family,method=method,variant=mode,n=n,excluded=92-n,controls='none' if method=='Spearman' else '+'.join(ctrl),n1=a[x].sum() if binary else np.nan)
    reason=''
    if n<(30 if method in ['interaction','quadratic'] else 15):reason='N below floor'
    elif binary and min(a[x].sum(),n-a[x].sum())<5:reason='minority below 5'
    elif method=='interaction' and min(a.Primates.sum(),n-a.Primates.sum())<8:reason='primate contrast below 8'
    elif a[x].nunique()<2:reason='constant predictor'
    if not reason:
        Y=standard(a[cols].to_numpy())
        z=a[x].values
        if row.kind=='log':z=np.log(z)
        if not binary:z=standard(z)
        X=np.column_stack([np.ones(n),standard(np.log(a[ctrl].values)),z])
        if method=='Spearman':
            X=np.column_stack([np.ones(n),standard(stats.rankdata(z))])
            Y=standard(stats.rankdata(Y,axis=0))
        elif method=='quadratic':X=np.column_stack([X,z*z])
        elif method=='interaction':X=np.column_stack([X,a.Primates,z*a.Primates])
        if method not in ['Spearman','OLS']:
            L=np.linalg.cholesky(cov.loc[a.index,a.index].values)
            X=solve_triangular(L,X,lower=True)
            Y=solve_triangular(L,Y,lower=True)
        if np.linalg.matrix_rank(X)<X.shape[1]:reason='rank deficient'
    if reason:return [dict(**base,feature=f,network_family=ff[f],reason=reason) for f in cols]
    df=n-X.shape[1]
    inv=np.linalg.inv(X.T@X)
    B=np.linalg.lstsq(X,Y,rcond=None)[0]
    se=np.sqrt(inv[-1,-1]*np.sum((Y-X@B)**2,axis=0)/df)
    t=B[-1]/se
    p=2*stats.t.sf(np.abs(t),df)
    ci=stats.t.ppf(.975,df)*se
    if method=='Spearman':
        lo,hi=np.tanh(np.arctanh(B[-1])[None,:]+np.array([[-1],[1]])*1.96/np.sqrt(n-3))
    else:lo,hi=B[-1]-ci,B[-1]+ci
    return [dict(**base,feature=f,network_family=ff[f],reason='ok' if np.isfinite(p[j]) else 'undefined',estimate=B[-1,j],lower=lo[j],upper=hi[j],statistic=t[j],df=df,p=p[j]) for j,f in enumerate(cols)]
out=[];mask=[]
for row in m.itertuples():
    for mode,b in variants.items():
        for k in d.index:
            reason=[]
            if not np.isfinite(b.at[k,cols[0]]):reason.append('MaMI strict mismatch')
            if pd.isna(d.at[k,row.trait]):reason.append('outside contrast' if row.trait=='rodent_vs_carnivore' else 'no unique status' if row.trait=='domestic' else 'missing trait')
            mask.append([mode,row.trait,k,'|'.join(reason) or 'eligible'])
        methods=['PGLS']
        if mode=='base':methods+=['OLS','Spearman']+(['quadratic','interaction'] if row.kind!='binary' else [])
        for method in methods:out+=fit(b,row,method,mode)
r=pd.DataFrame(out)
save(pd.DataFrame(mask,columns=['variant','trait','key','availability']),'eligibility')
ok=r.p.notna()
primary=ok&r.method.eq('PGLS')&r.variant.eq('base')
bh=stats.false_discovery_control
r.loc[ok,'q_global']=bh(r.loc[ok,'p'])
r.loc[primary,'q_primary']=bh(r.loc[primary,'p'])
r.loc[ok,'q_family']=r[ok].groupby(['method','bio_family','network_family']).p.transform(lambda p:bh(p))
save(r,'all_tests')
top=r[primary].nsmallest(5,'p')
res=[]
for rec in top.itertuples():
    row=next(v for v in m.itertuples() if v.trait==rec.trait)
    for order in sorted(d.Order.unique()):
        w=fit(d,row,'PGLS',drop=order)[cols.index(rec.feature)]
        res.append([rec.trait,rec.feature,order,w['n'],rec.estimate,w.get('estimate'),w['reason']])
save(pd.DataFrame(res,columns=['trait','feature','held_out','n','full','slope','status']),'leave_order_out')
z=standard(d[sorted(set(cols)-{'degree_mean'})].values)
u,s,v=np.linalg.svd(z,full_matrices=False)
tree=cluster.hierarchy.linkage(z,method='ward')
profile=d[['Order','groups']].copy()
profile['cluster']=cluster.hierarchy.fcluster(tree,3,criterion='maxclust')
for j in range(3):profile['PC'+str(j+1)]=u[:,j]*s[j]
save(profile.reset_index(),'clusters')
save(pd.DataFrame(v[:3].T,columns=['PC1','PC2','PC3'],index=sorted(set(cols)-{'degree_mean'})).reset_index(),'loadings')
save(pd.DataFrame({'variance':s*s/(s*s).sum()}),'variance')
for k in ['Order','cluster']:save(d[cols].groupby(profile[k]).mean().reset_index(),'profiles_'+k)
save(pd.crosstab(profile.Order,profile.cluster).reset_index(),'order_clusters')
print(len(r),ok.sum(),primary.sum(),(r.q_primary<.05).sum(),(r.q_global<.05).sum())
print(r[primary].nsmallest(10,'p')[['trait','feature','n','estimate','p','q_primary','q_global']].to_string(index=False))
print(r[ok].groupby(['method','variant']).agg({'p':['size','min'],'q_global':'min'}))
print(profile.cluster.value_counts(),(s*s/(s*s).sum())[:3])
