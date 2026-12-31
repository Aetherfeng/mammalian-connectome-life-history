from networks import *
from functools import partial
P=Path('results/phase3')
if __name__=='__main__':
    s=pd.read_csv(A/'scans.csv').sort_values('Filename')
    with ProcessPoolExecutor(5) as pool:
        items=list(pool.map(partial(extract,cutoff=1),enumerate(s.Filename)))
    m,b,t,n=zip(*items)
    r=pd.DataFrame(m)
    r['h1_observed']=r.h1_total-r.h1_to_one*(1-r.density)
    assert r.h1_observed.min()>=0
    r.to_csv(P/'alt_metrics.csv',index=False)
    pd.concat(t).to_csv(P/'alt_betti.csv',index=False)
    pd.concat(b).to_csv(P/'alt_curves.csv',index=False)
    print(len(r),r.density.describe())
