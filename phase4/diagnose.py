from shared import *
from scipy.stats import spearmanr
rows=[]
for k in [50,100,150]:
    for name in S.Filename:
        w=matrix(name,k)
        if w is not None:
            rows.append([name,2*k,w.sum()/2,(w>0).sum()/len(w)/(len(w)-1)])
a=pd.DataFrame(rows,columns=['Filename','nodes','edge_sum','density'])
t=pd.read_csv(P/'tda.csv.gz')
t=t[t.method=='rank'].merge(a).merge(S[['Filename','key']])
save(t,'resolution_audit')
print(t.groupby('nodes')[['density','edge_sum','h1_open']].median())
common=t.groupby('Filename').nodes.count()
t=t[t.Filename.isin(common[common==3].index)]
print('common scans',t.Filename.nunique())
for k,g in t.groupby('nodes'):
    b=g.groupby('key').mean(numeric_only=True).join(D[['metabolic_W','BMR_O2','temperature_K','Chiroptera']],how='inner')
    print(k,len(b),b[['density','h1_open','h1_max','metabolic_W','BMR_O2','temperature_K','Chiroptera']].corr('spearman').h1_max.round(3).tolist())
for f in ['scores','predictions']:
    b=pd.read_csv(P/(f+'.csv'),keep_default_na=False)
    b.model=b.model.replace('null','null_z')
    save(b,f)
b=b[b.validation=='order'].pivot(index=['trait','key','order','y'],columns='model',values='prediction').reset_index()
for model in ['null_z','graph','tda']:
    b[model]=(b.y-b.baseline)**2-(b.y-b[model])**2
save(b.groupby(['trait','order'])[['null_z','graph','tda']].sum().reset_index(),'order_gain')
print(b[b.trait=='social_group'].groupby('order').null_z.sum())
