from networks import A,O,seed,np,pd
from scipy import stats
from scipy.linalg import solve_triangular
import networkx as nx,zipfile,io
def save(df,name):
    df.to_csv(O/(name+'.csv'),index=False)
c=pd.read_csv(A/'crosswalk_official.csv').rename(columns={'Adult weight (g)':'mass','Maximum longevity (yrs)':'life','Metabolic rate (W)':'metabolism'})
s=pd.read_csv(A/'scans.csv')[['Filename','Name','BR','SNR','DTI resolution']]
m=pd.read_csv(O/'metrics.csv').merge(pd.read_csv(O/'observed.csv')[['Filename','h1_observed']],validate='1:1')
s=s.merge(m,validate='1:1').merge(c[['Name','key','status','reason']],on='Name',validate='m:1')
assert len(s)==225 and s.Filename.is_unique and m.notna().all().all()
with zipfile.ZipFile('data/raw/mami_data.zip') as z:
    for row in s.itertuples():
        w=np.load(io.BytesIO(z.read('data/connectivity/mami/conn_100/'+row.Filename+'.npy')))
        g=nx.from_numpy_array(w)
        assert np.isclose(nx.global_efficiency(g),row.efficiency)
save(s,'scan_network_features')
save(s.groupby('Name',as_index=False).mean(numeric_only=True),'all_label_features')
sp=s.groupby('key').mean(numeric_only=True)
sp['n_scans']=s.groupby('key').size()
sp['groups']=s.groupby('key').Name.agg(lambda x:'|'.join(sorted(set(x))))
sp=sp.join(c.dropna(subset=['key']).drop_duplicates('key').set_index('key')[['life','mass','metabolism','HAGRID','Data quality']])
cov=pd.read_csv(O/'covariance.csv',index_col=0)
sp['tree']=sp.index.isin(cov.index)
sp['matched']=sp.HAGRID.notna()
save(sp.reset_index(),'species_network_features')
for fname,target,x in [('scan_robustness','robustness_curves','removed'),('scan_betti','betti_curves','threshold')]:
    t=pd.read_csv(O/(fname+'.csv')).merge(s[['Filename','key']],on='Filename',validate='m:1')
    if x=='removed':
        assert len(t)==225*21 and t.targeted.between(0,1).all()
        assert (t.groupby('Filename').targeted.diff().dropna()<=1e-10).all()
    else:assert len(t)==225*101 and t[t.threshold==1].beta1.eq(0).all()
    u=t.groupby(['key',x],as_index=False).mean(numeric_only=True)
    save(pd.concat([t.assign(level='scan'),u.assign(level='species')]),target)
a=sp[sp.matched]
assert len(a)==92 and a.life.count()==89 and len(a.dropna(subset=['life','mass','metabolism']))==45 and a.tree.all()
save(a.describe().T.reset_index(),'descriptive')
tests={'life':['targeted_auc','random_auc','attack_gap','h1_count','h1_total','modularity_binary','modularity_weighted','h1_observed'],'metabolism':['efficiency','density'],'mass':['lambda2','lambda_max','spectral_entropy']}
rng=np.random.default_rng(seed)
out=[];audit=[]
for y,features in tests.items():
    for x in features:
        required=['life','mass','BR',x]+(['metabolism'] if y=='metabolism' else [])
        d=a.dropna(subset=required)
        for k,v in sp.iterrows():
            reason='unmatched' if not v.matched else '|'.join(col for col in required if pd.isna(v[col]))
            audit.append([y,x,k,reason or 'included'])
        n=len(d)
        r,p=stats.spearmanr(d[x],d[y])
        idx=rng.integers(n,size=(3000,n))
        def ranks(col):
            z=stats.rankdata(d[col].values[idx],axis=1)
            return (z-z.mean(1,keepdims=True))/z.std(1,keepdims=True)
        low,high=np.quantile((ranks(y)*ranks(x)).mean(1),[.025,.975])
        def record(model,b,l,h,pval,controls):
            out.append(dict(trait=y,feature=x,model=model,n=n,missing_from_92=92-n,estimate=b,lower=l,upper=h,p=pval,controls=controls))
        record('spearman',r,low,high,p,'none')
        controls=['BR'] if y=='mass' else ['mass','BR']
        for mode in ['OLS','PGLS','PGLS_density']:
            if mode=='PGLS_density' and x=='density':continue
            ctrl=controls+(['density'] if mode=='PGLS_density' else [])
            v=d[[y,x]+ctrl].copy()
            for col in [y]+controls:v[col]=np.log(v[col])
            v=(v-v.mean())/v.std()
            Y=v[y].values
            X=np.column_stack([np.ones(n),v[[x]+ctrl]])
            if mode.startswith('PGLS'):
                L=np.linalg.cholesky(cov.loc[d.index,d.index].values)
                X=solve_triangular(L,X,lower=True); Y=solve_triangular(L,Y,lower=True)
            beta,_,rank,_=np.linalg.lstsq(X,Y,rcond=None)
            assert rank==X.shape[1]
            df=n-rank
            se=np.sqrt(np.linalg.inv(X.T@X)[1,1]*sum((Y-X@beta)**2)/df)
            ci=stats.t.ppf(.975,df)*se
            record(mode,beta[1],beta[1]-ci,beta[1]+ci,2*stats.t.sf(abs(beta[1]/se),df),'|'.join(ctrl))
r=pd.DataFrame(out)
r['family']=np.where(r.feature=='h1_observed','posthoc_H1',r.model)
r['q_family']=r.groupby('family').p.transform(lambda v:stats.false_discovery_control(v))
r['q_all']=stats.false_discovery_control(r.p)
save(r,'exploratory_associations')
save(pd.DataFrame(audit,columns=['trait','feature','key','reason']),'cohort_log')
print(r[r.model.isin(['spearman','PGLS'])][['trait','feature','model','n','estimate','p','q_family','q_all']].round(5).to_string(index=False))
print(r[r.model=='PGLS_density'][['feature','estimate','q_family']].round(4))
print(len(sp),s.key.isna().sum(),s.reachable.lt(1).sum(),s.groupby('reason').size())

