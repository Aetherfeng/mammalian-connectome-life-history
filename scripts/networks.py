import os,io,zipfile
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np,pandas as pd,networkx as nx,gudhi
from scipy.sparse.csgraph import shortest_path,connected_components,laplacian
from scipy.stats import rankdata
O=Path('results/phase2/verified')
A=Path('data/processed/audit')
seed=20261231
def extract(pair,cutoff=0):
    i,name=pair
    rng=np.random.default_rng(seed+i)
    with zipfile.ZipFile('data/raw/mami_data.zip') as z:
        w=np.load(io.BytesIO(z.read('data/connectivity/mami/conn_100/'+name+'.npy'))).astype(float)
    w[w<=cutoff]=0
    np.fill_diagonal(w,0)
    assert w.shape==(200,200) and np.array_equal(w,w.T) and w.min()>=0
    a=np.ascontiguousarray(w>0,dtype=float)
    g=nx.from_numpy_array(a)
    d=shortest_path(a,directed=False,unweighted=True,method='D')
    paths=d[(d>0)&np.isfinite(d)]
    eig=np.linalg.eigvalsh(laplacian(a,normed=True)).clip(0)
    p=eig[eig>1e-10]/eig.sum()
    r=dict(Filename=name,density=a.mean()*200/199,efficiency=(1/paths).sum()/39800,
           path_length=paths.mean(),reachable=len(paths)/39800,clustering=nx.average_clustering(g),
           lambda2=eig[1],lambda_max=eig[-1],spectral_entropy=-sum(p*np.log(p))/np.log(200))
    edges=w[w>0]
    r['edge_cv']=edges.std()/edges.mean()
    for typ,v in [('degree',a.sum(1)),('strength',w.sum(1))]:
        r.update({typ+'_mean':v.mean(),typ+'_sd':v.std(),typ+'_max':v.max()})
        for q in [10,50,90]:r[typ+str(q)]=np.percentile(v,q)
    for kind,weight in [('binary',None),('weighted','weight')]:
        graph=g if weight is None else nx.from_numpy_array(w)
        communities=nx.community.louvain_communities(graph,weight=weight,seed=seed)
        r['modularity_'+kind]=nx.community.modularity(graph,communities,weight=weight)
    # Weight rank in all possible pairs. Absent edges enter at 1.
    f=np.ones_like(w)
    f[w>0]=rankdata(-w[w>0],method='max')/39800
    np.fill_diagonal(f,0)
    st=gudhi.RipsComplex(distance_matrix=f,max_edge_length=1).create_simplex_tree(max_dimension=1)
    st.collapse_edges()
    st.expansion(2)
    st.persistence(homology_coeff_field=2,persistence_dim_max=True)
    t=np.linspace(0,1,101)
    topo={'Filename':name,'threshold':t}
    for h in [0,1]:
        bar=st.persistence_intervals_in_dimension(h)
        topo['beta'+str(h)]=((bar[:,0,None]<=t)&(bar[:,1,None]>t)).sum(0)
        length=np.diff(bar,axis=1).ravel()
        length=length[np.isfinite(length)]
        r.update({f'h{h}_count':len(length),f'h{h}_total':length.sum(),f'h{h}_max':length.max(initial=0),f'h{h}_to_one':sum(bar[:,1]==1)})
    assert r['h0_count']==199 and topo['beta1'][-1]==0
    topo['edges']=[];topo['triangles']=[]
    for x in t:
        b=(f<=x).astype(float)
        np.fill_diagonal(b,0)
        topo['edges'].append(int(b.sum()/2))
        topo['triangles'].append(int(((b@b)*b).sum()/6))
    curves=[]
    for j in range(51):
        order=rng.permutation(200) if j else np.lexsort((rng.random(200),-a.sum(1)))
        y=[]
        for k in range(0,200,10):
            ids=order[k:]
            labels=connected_components(a[np.ix_(ids,ids)],directed=False)[1]
            y.append(np.bincount(labels).max()/200)
        curves.append(y+[0])
    curves=np.array(curves)
    x=np.linspace(0,1,21)
    rb=pd.DataFrame(dict(Filename=name,removed=x,targeted=curves[0],random=curves[1:].mean(0),random_sd=curves[1:].std(0)))
    for k in ['targeted','random']:r[k+'_auc']=np.trapezoid(rb[k],x)
    r['attack_gap']=r['random_auc']-r['targeted_auc']
    nodes=pd.DataFrame(dict(Filename=name,node=np.arange(200),degree=a.sum(1),strength=w.sum(1),eigenvalue_sorted=eig))
    return r,rb,pd.DataFrame(topo),nodes
if __name__=='__main__':
    s=pd.read_csv(A/'scans.csv').sort_values('Filename')
    with ProcessPoolExecutor(5) as pool:
        data=[]
        for item in pool.map(extract,enumerate(s.Filename)):
            data.append(item)
            if len(data)%25==0:print(len(data),flush=True)
    r,b,t,n=zip(*data)
    for name,tables in [('scan_robustness',b),('scan_betti',t),('nodes_spectrum',n)]:
        pd.concat(tables).to_csv(O/(name+'.csv'),index=False)
    pd.DataFrame(r).to_csv(O/'metrics.csv',index=False)


