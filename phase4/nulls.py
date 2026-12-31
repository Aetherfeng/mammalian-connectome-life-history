from shared import *
import igraph as ig,random
def stats(g):
    return [g.transitivity_undirected(),g.transitivity_avglocal_undirected(mode='zero'),g.assortativity_degree(directed=False)]
def compute(pair,n=100):
    i,name=pair
    rng=np.random.default_rng(seed+i)
    ig.set_random_number_generator(random.Random(seed+i))
    w=matrix(name);u,v=np.where(np.triu(w>0,1));weights=w[u,v]
    g=ig.Graph(200,list(zip(u.tolist(),v.tolist())))
    m=len(u); deg=g.degree()
    def strength(x):
        a=np.bincount(u,x,minlength=200)+np.bincount(v,x,minlength=200)
        return [a.std()/a.mean(),a.max(),np.corrcoef(a,deg)[0,1]]
    rows=[]
    for model in ['density','degree','weight']:
        obs=np.array(strength(weights) if model=='weight' else stats(g))
        sims=[]
        for j in range(n):
            if model=='weight':sims.append(strength(rng.permutation(weights)));continue
            if model=='degree':
                h=g.copy();h.rewire(n=5*m)
                assert h.degree()==deg
            else:h=ig.Graph.Erdos_Renyi(n=200,m=m)
            assert h.is_simple() and h.ecount()==m
            sims.append(stats(h))
        b=np.array(sims);delta=obs-b.mean(0);sd=b.std(0,ddof=1)
        fields=['strength_cv','strength_max','degree_strength_r'] if model=='weight' else ['transitivity','clustering','assortativity']
        for k,f in enumerate(fields):
            rows.append([name,model+'_'+f,n,obs[k],b[:,k].mean(),sd[k],delta[k],delta[k]/sd[k] if sd[k]>1e-10 else np.nan,((b[:,k]<obs[k]).sum()+.5*(b[:,k]==obs[k]).sum())/n])
    return rows
if __name__=='__main__':
    t=time.time();compute((0,S.Filename.iloc[0]),5);print('pilot one scan x5 per model seconds',time.time()-t,flush=True)
    if len(sys.argv)>1:
        save(pd.DataFrame(sum(run(compute,5),[]),columns='Filename feature repeats observed mean sd delta z percentile'.split()),'nulls')
