from shared import *
from threadpoolctl import threadpool_limits
threadpool_limits(1)
cov=pd.read_csv('results/phase2/verified/covariance.csv',index_col=0)
a=pd.read_csv(P/'features.csv').set_index('key')
s=pd.read_csv(P/'resolution_audit.csv')
g=s[s.Filename.isin(s.groupby('Filename').size().loc[lambda x:x==3].index)]
thin=pd.read_csv(P/'thin.csv').merge(g[g.nodes==200][['Filename','key']])
for n,q in list(g.groupby('nodes'))+[('thin',thin)]:
    a[str(n)+'_common']=q.groupby('key').h1_max.mean()
a=a.join(S.groupby('key')[['SNR','DTI resolution']].mean())
def beta(x,f,y,extra=[]):
    z=x[[f,'mass','BR']+extra].copy()
    if f=='mass':z=z.loc[:,~z.columns.duplicated()]
    for j in set([f,'mass','BR'])-{'Chiroptera','temperature_K'}:z[j]=np.log(z[j])
    z=(z-z.mean())/z.std()
    if f=='Chiroptera':z[f]=x[f]
    H=np.column_stack([np.ones(len(z)),z])
    L=np.linalg.cholesky(cov.loc[x.index,x.index])
    return np.linalg.lstsq(np.linalg.solve(L,H),np.linalg.solve(L,(x[y]-x[y].mean())/x[y].std()),rcond=None)[0][1]
r=[]
for f,features in [('metabolic_W',['100_common','200_common','300_common','thin_common','Z_degree_transitivity','300_rank_h1_entropy']),('BMR_O2',['100_common','200_common','300_common','thin_common']),('Chiroptera',['lambda2','random_auc','Z_degree_clustering','attack_gap']),('weaning_mass',['eff_half_node_random']),('home_range',['second_peak_edge_target'])]:
    for y in features:
        x=a.join(D[[f,'mass','BR','Order','strict']]).dropna(subset=[f,y])
        vals=[beta(x.drop(i),f,y) for i in x.index]
        r.append([f,y,len(x),beta(x,f,y),min(vals),max(vals),beta(x,f,y,['SNR','DTI resolution','density']),beta(x[x.strict],f,y)])
b=pd.DataFrame(r,columns='trait feature n size min_delete max_delete plus_quality_density strict_species'.split())
save(b,'diagnostics')
print(b.round(3).to_string(index=False))
