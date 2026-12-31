from atlas_data import *
d=pd.read_csv(P/'atlas.csv').set_index('key')
r=pd.read_csv(P/'all_tests.csv')
a=r.dropna(subset=['q_primary']).nsmallest(5,'p')
cov=pd.read_csv(O/'covariance.csv',index_col=0)
c=pd.read_csv(P/'scans_base.csv').merge(pd.read_csv(P/'h1_cap.csv'),validate='1:1')
d=d.join(c.groupby('key')[['capped_max','open_loop','SNR','DTI resolution']].mean())
def slope(b,x,y,extras):
    v=b[[x,'mass','BR']+extras].copy()
    for k in [x,'mass','BR']:
        if k!='temperature_K':v[k]=np.log(v[k])
    X=np.column_stack([np.ones(len(v)),(v-v.mean())/v.std()])
    Y=(b[y]-b[y].mean())/b[y].std()
    W=np.linalg.inv(cov.loc[b.index,b.index].values)
    V=np.linalg.inv(X.T@W@X)
    return (V@X.T@W@Y.values)[1],np.linalg.inv(np.corrcoef(X[:,1:].T))[0,0]
rows=[];loo=[]
for t in a.itertuples():
    x,y=t.trait,t.feature
    b=d.dropna(subset=[x])
    assert abs(slope(b,x,y,[])[0]-t.estimate)<1e-7
    for k in b.index:loo.append([x,y,k,slope(b.drop(k),x,y,[])[0]])
    for f in ([y,'capped_max'] if y=='h1_max' else [y]):
        for extra in [[],['density'],['SNR','DTI resolution']]:
            beta,vif=slope(b,x,f,extra)
            rows.append([x,f,'+'.join(extra) or 'none',len(b),beta,vif])
save(pd.DataFrame(loo,columns=['trait','feature','removed','beta']),'leave_species_out')
w=pd.DataFrame(rows,columns=['trait','feature','extra','n','beta','OLS_VIF'])
save(w,'posthoc_diagnostics')
print(w.round(3).to_string(index=False))
print(c.open_loop.sum())
print(pd.DataFrame(loo).groupby([0,1])[3].agg(['min','max']))
ext=['aotus lemurinus','colobus guereza','galago senegalensis','lagothrix lagothricha','lophocebus albigena','pithecia pithecia','cebus apella']
save(pd.DataFrame({'external_taxon':ext,'atlas_overlap':[x in d.index for x in ext]}),'external_screen')
print(set(ext)&set(d.index))
