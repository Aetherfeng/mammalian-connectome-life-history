from shared import *
import scipy.stats as st
from sklearn.model_selection import KFold,GroupKFold,LeaveOneGroupOut
from threadpoolctl import threadpool_limits
def aggregate(x):
    return x.join(S.set_index('Filename').key).groupby('key').mean().reindex(D.index)
def null():
    return aggregate(pd.read_csv(P/'nulls.csv').pivot(index='Filename',columns='feature',values='z')).add_prefix('Z_')
def topo():
    t=pd.read_csv(P/'tda.csv.gz')
    return aggregate(t[t.nodes==200].pivot(index='Filename',columns='method',values=['h1_entropy','h0_entropy','h1_open','h1_total','h1_max','h1_peak']).pipe(lambda a:a.set_axis(['_'.join(k) for k in a.columns],axis=1)))
if __name__=='__main__':
    threadpool_limits(1)
    b=np.log(D[['mass','BR']])
    old=pd.read_csv(Q/'network_dictionary.csv')
    sets={'baseline':b,'graph':b.join(D[old[old.family.isin(['density','integration','segregation','nodes','spectrum'])].feature]),'tda':b.join(D[old[old.family=='topology'].feature]).join(topo()),'null_z':b.join(null())}
    targets='metabolic_W BMR_O2 temperature_K population_density home_range social_group gestation female_maturity litter_size birth_mass lifespan'.split()
    pred=[];scores=[];splits=[]
    for target in targets:
        d=D.dropna(subset=[target]);y=d[target].values
        if target!='temperature_K':y=np.log(y)
        order=d.Order.to_numpy(dtype=str)
        for validation in ['species','order']:
            outer=KFold(5,shuffle=True,random_state=seed) if validation=='species' else LeaveOneGroupOut()
            plans=[]
            for fold,(tr,te) in enumerate(outer.split(y,groups=order if validation=='order' else None)):
                inner=KFold(4,shuffle=True,random_state=seed+fold) if validation=='species' else GroupKFold(4)
                innerids=[(tr[a],tr[c]) for a,c in inner.split(tr,groups=order[tr] if validation=='order' else None)]
                for j,(a,c) in enumerate(innerids+[(tr,te)]):
                    assert not set(a)&set(c)
                    if validation=='order':assert not set(order[a])&set(order[c])
                    splits.append([target,validation,fold,j,'|'.join(d.index[a]),'|'.join(d.index[c])])
                plans.append((tr,te,innerids))
            for model,X in sets.items():
                x=X.loc[d.index].values
                def predict(a,c):
                    xx=np.column_stack([x,order[:,None]==np.unique(order[a])])
                    mu=np.nanmean(xx[a],0);sd=np.nanstd(xx[a],0)
                    z=np.nan_to_num((xx-mu)/np.where(sd>1e-9,sd,1))
                    z[:,sd<1e-9]=0
                    u,s,v=np.linalg.svd(z[a],full_matrices=False)
                    return (z[c]@v.T)@((s[:,None]/(s[:,None]**2+alphas))*(u.T@(y[a]-y[a].mean()))[:,None])+y[a].mean()
                alphas=np.array([.1,1,10,100,1000])
                hat=np.zeros(len(y))
                for fold,(tr,te,innerids) in enumerate(plans):
                    losses=sum(((predict(a,c)-y[c,None])**2).sum(0) for a,c in innerids)
                    j=losses.argmin();hat[te]=predict(tr,te)[:,j]
                    pred.extend([target,validation,model,fold,d.index[i],order[i],alphas[j],y[i],hat[i]] for i in te)
                r2=1-sum((y-hat)**2)/sum((y-y.mean())**2)
                mae=np.abs(y-hat).mean()
                if model=='baseline':base=r2;err=mae
                scores.append([target,validation,model,len(y),r2,r2-base,mae,err-mae,st.spearmanr(y,hat).statistic])
    save(pd.DataFrame(scores,columns='trait validation model n R2 delta_R2 MAE MAE_gain rho'.split()),'scores')
    save(pd.DataFrame(pred,columns='trait validation model fold key order alpha y prediction'.split()),'predictions')
    save(pd.DataFrame(splits,columns='trait validation outer inner_4_is_outer train test'.split()),'splits')
    print(len(scores),len(pred),len(splits),'passed')



