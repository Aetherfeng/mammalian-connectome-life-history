from shared import *
from scipy.stats import rankdata
import gudhi
def compute(pair):
    i,name=pair
    w=matrix(name)
    u,v=np.where(np.triu(w>0,1));x=w[u,v].astype(int)
    assert (x==w[u,v]).all()
    rng=np.random.default_rng(seed+3000+i)
    rows=[]
    for j in range(10):
        a=rng.multivariate_hypergeometric(x,4000)
        keep=a>0
        d=np.full_like(w,2.)
        d[u[keep],v[keep]]=d[v[keep],u[keep]]=rankdata(-a[keep],method='max')/keep.sum()
        np.fill_diagonal(d,0)
        s=gudhi.RipsComplex(distance_matrix=d,max_edge_length=1).create_simplex_tree(max_dimension=2)
        s.persistence(homology_coeff_field=2)
        b=s.persistence_intervals_in_dimension(1)
        rows.append([name,j,keep.sum()/19900,np.isinf(b[:,1]).sum(),(np.minimum(1,b[:,1])-b[:,0]).max()])
    return rows
if __name__=='__main__':
    a=pd.DataFrame(sum(run(compute),[]),columns='Filename repeat density h1_open h1_max'.split())
    save(a,'thin')
    print(a.median(numeric_only=True))
