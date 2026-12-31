from networks import *
def check(name):
    with zipfile.ZipFile('data/raw/mami_data.zip') as z:
        w=np.load(io.BytesIO(z.read('data/connectivity/mami/conn_100/'+name+'.npy'))).astype(float)
    np.fill_diagonal(w,0)
    d=np.ones_like(w)
    d[w>0]=rankdata(-w[w>0],method='max')/39800
    np.fill_diagonal(d,0)
    end=(w>0).sum()/39800
    st=gudhi.RipsComplex(distance_matrix=d,max_edge_length=end).create_simplex_tree(max_dimension=2)
    st.persistence(homology_coeff_field=2)
    bars=st.persistence_intervals_in_dimension(1)
    return name,len(bars),sum(np.isinf(bars[:,1])),(np.minimum(end,bars[:,1])-bars[:,0]).sum()
if __name__=='__main__':
    r=pd.read_csv(O/'metrics.csv')
    with ProcessPoolExecutor(4) as p:
        t=pd.DataFrame(p.map(check,r.Filename),columns=['Filename','observed_count','open','h1_observed'])
    assert (t.observed_count==r.h1_count).all() and (t.open==r.h1_to_one).all()
    assert np.allclose(t.h1_observed+t.open*(1-r.density),r.h1_total)
    t.to_csv(O/'observed.csv',index=False)
    print('225 H1 checks passed')
