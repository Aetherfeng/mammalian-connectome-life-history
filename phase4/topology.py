from shared import *
import gudhi
from scipy.stats import rankdata,entropy
def compute(pair):
    i,name=pair
    rows=[];bars=[];curves=[]
    for k in [50,100,150]:
        w=matrix(name,k)
        if w is None:continue
        for method in ['rank','log']:
            d=np.full_like(w,2.)
            x=w[w>0]
            d[w>0]=rankdata(-x,method='max')/len(x) if method=='rank' else 1-np.log1p(x)/np.log1p(x.max())
            np.fill_diagonal(d,0)
            st=gudhi.RipsComplex(distance_matrix=d,max_edge_length=1).create_simplex_tree(max_dimension=1)
            st.collapse_edges();st.expansion(2);st.persistence(homology_coeff_field=2,persistence_dim_max=True)
            row=dict(Filename=name,nodes=2*k,method=method)
            for h in [0,1]:
                a=st.persistence_intervals_in_dimension(h)
                birth=a[:,0];death=a[:,1];length=np.minimum(1,death)-birth
                bars.append(pd.DataFrame(dict(Filename=name,nodes=2*k,method=method,h=h,birth=birth,death=death,capped=length)))
                t=np.linspace(0,1,101)
                y=((birth[:,None]<=t)&(death[:,None]>t)).sum(0)
                curves.append(pd.DataFrame(dict(Filename=name,nodes=2*k,method=method,h=h,t=t,beta=y)))
                for f,val in zip(['count','open','total','entropy','median','p90','max','peak'],[len(a),np.isinf(death).sum(),length.sum(),entropy(length) if length.sum() else 0,np.median(length),np.quantile(length,.9),length.max(),y.max()]):
                    row[f'h{h}_{f}']=val
            rows.append(row)
    return pd.DataFrame(rows),pd.concat(bars),pd.concat(curves)
if __name__=='__main__':
    for n,arr in zip(['tda','diagrams','betti'],zip(*run(compute,3))):
        pd.concat(arr).to_csv(P/(n+'.csv.gz'),index=False)
