from pathlib import Path
import numpy as np,pandas as pd,zipfile,io,time,sys
from concurrent.futures import ProcessPoolExecutor
P=Path('results/p4'); Q=Path('results/phase3')
S=pd.read_csv(Q/'scans_base.csv').sort_values('Filename')
D=pd.read_csv(Q/'atlas.csv').set_index('key')
T=pd.read_csv(Q/'trait_dictionary.csv')
seed=41031
def matrix(name,k=100):
    with zipfile.ZipFile('data/raw/mami_data.zip') as z:
        path=f'data/connectivity/mami/conn_{k}/{name}.npy'
        if path not in z.namelist():return
        w=np.load(io.BytesIO(z.read(path))).astype(float)
        np.fill_diagonal(w,0)
        return w
def save(d,n):d.to_csv(P/(n+'.csv'),index=False)
def run(fn,workers=4):
    start=time.time()
    with ProcessPoolExecutor(workers) as pool:
        a=[]
        for i,v in enumerate(pool.map(fn,enumerate(S.Filename))):
            a.append(v)
            if (i+1)%25==0:print(i+1,round(time.time()-start,2),flush=True)
    return a
