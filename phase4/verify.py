from shared import *
from threadpoolctl import threadpool_limits
threadpool_limits(1)
def read(n):return pd.read_csv(P/(n+'.csv'))
r=read('nulls');assert len(r)==2025 and r.repeats.eq(100).all() and r.z.notna().all()
assert np.allclose(r.delta/r.sd,r.z)
a=read('damage')
assert len(a)==37800 and a[a.fraction==1].efficiency.eq(0).all()
b=a[a.fraction==0].merge(S[['Filename','efficiency']],on='Filename')
assert np.allclose(b.efficiency_x,b.efficiency_y)
assert len(read('thin'))==2250
assert len(pd.read_csv(P/'tda.csv.gz'))==1314
z=read('features').set_index('key')
x=z.loc[:,z.std()>1e-10]
x=((x-x.mean())/x.std()).fillna(0)
keep=[]
for f in x:
    if not keep or x[keep].corrwith(x[f]).abs().max()<.995:keep.append(f)
axes=read('axes').set_index('key')
u=np.linalg.svd(x[keep].values,full_matrices=False)[0][:,:5]
print('PCA pruning',len(keep),abs(np.corrcoef(axes.values.T,u.T)[:5,5:]).max(1))
m=read('models')
assert m.p.count()==2578
print('tested',m.p.count(),'logged',len(m),'q<.05',(m.q_phase4<.05).sum())
p=read('predictions')
assert not p.duplicated(['trait','validation','model','key']).any()
for k,g in p.groupby(['trait','validation','model']):
    s=read('scores');v=s[(s.trait==k[0])&(s.validation==k[1])&(s.model==k[2])]
    assert np.isclose(1-((g.y-g.prediction)**2).sum()/((g.y-g.y.mean())**2).sum(),v.R2.iloc[0])
print('88 OOF scores verified')
for v in ['eff_auc','giant_auc']:
    for t in ['node','edge']:
        d=read('species_damage')
        diff=d[f'{v}_{t}_random']-d[f'{v}_{t}_target']
        print(v,t,diff.median(),(diff>0).sum())
print('PASS')
