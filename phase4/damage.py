from shared import *
import igraph as ig
def compute(pair):
    i,name=pair
    rng=np.random.default_rng(seed+1000+i)
    orig=matrix(name)
    rows=[]
    for kind in ['node','edge']:
        for j in range(4):
            w=orig.copy();alive=np.ones(200,bool)
            total=200 if kind=='node' else int((w>0).sum()/2)
            prev=0
            for k in range(21):
                target=round(total*k/20)
                if k:
                    deg=(w>0).sum(1)
                    if kind=='node':
                        ids=np.where(alive)[0];score=deg[ids]
                    else:
                        u,v=np.where(np.triu(w>0,1));ids=np.arange(len(u));score=deg[u]*deg[v]
                    ix=ids[np.lexsort((rng.random(len(ids)),-score))[:target-prev]] if j==0 else rng.choice(ids,target-prev,replace=False)
                    if kind=='node':w[ix,:]=0;w[:,ix]=0;alive[ix]=False
                    else:w[u[ix],v[ix]]=w[v[ix],u[ix]]=0
                prev=target
                u,v=np.where(np.triu(w>0,1))
                g=ig.Graph(200,list(zip(u.tolist(),v.tolist())))
                sizes=sorted(g.connected_components().sizes(),reverse=True)[:alive.sum()]
                dist=np.array(g.distances())
                eff=(1/dist[dist>0]).sum()/39800
                rows.append([name,kind,'target' if not j else 'random',j,k/20,target,eff,(sizes+[0])[0]/200,(sizes+[0,0])[1]/200,len(sizes)])
    return pd.DataFrame(rows,columns='Filename kind strategy rep fraction removed efficiency giant second components'.split())
if __name__=='__main__':
    t=time.time();compute((0,'Addax'));print('pilot seconds',time.time()-t,flush=True)
    a=pd.concat(run(compute,3))
    a['eff_loss']=1-a.efficiency/a.groupby(['Filename','kind','rep']).efficiency.transform('first')
    save(a,'damage')
    out=[]
    for key,g in a.groupby(['Filename','kind','strategy','rep']):
        row=list(key)
        for x in ['efficiency','giant']:
            v=g[x].values
            assert (np.diff(v)<1e-8).all()
            row.extend([np.trapezoid(v/v[0],dx=.05),np.argmax(v<=v[0]/2)/20])
        row.append(g.second.values.argmax()/20 if g.second.max()>0 else np.nan)
        out.append(row)
    save(pd.DataFrame(out,columns='Filename kind strategy rep eff_auc eff_half giant_auc giant_half second_peak'.split()),'damage_stats')
