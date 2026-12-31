from pathlib import Path
import io,re
import pandas as pd,numpy as np
from Bio import Phylo
from itertools import combinations_with_replacement
def covariance(file,keys):
    s=Path(file).read_text().splitlines()
    names={}
    for line in s[s.index(next(x for x in s if x.strip()=='Translate'))+1:]:
        if line.strip()==';':break
        idx,name=line.strip().rstrip(',').split()
        key=' '.join(name.split('_')[:2]).lower()
        if key in keys:
            assert key not in names
            names[key]=idx
    raw=next(x for x in s if x.startswith('tree TREE1'))
    tree=Phylo.read(io.StringIO(re.sub(r'\[.*?\]','',raw.split('=',1)[1]).strip()),'newick')
    tips={t.name:t for t in tree.get_terminals()}
    assert len(tips)==5912
    depth=tree.depths()
    paths={k:set(tree.get_path(tips[i])) for k,i in names.items()}
    base=max(depth[x] for x in set.intersection(*paths.values()))
    c=pd.DataFrame(0.,index=sorted(paths),columns=sorted(paths))
    for k,l in combinations_with_replacement(paths,2):
        c.loc[k,l]=c.loc[l,k]=max(depth[x] for x in paths[k]&paths[l])-base
    np.linalg.cholesky(c.to_numpy())
    return c
if __name__=='__main__':
    a=pd.read_csv('data/processed/audit/species_official.csv')
    c=covariance('data/raw/mammals.tre',set(a.key))
    print(len(c),set(a.key)-set(c.index),np.diag(c).min(),np.diag(c).max())
    c.to_csv('results/phase2/verified/covariance.csv')
