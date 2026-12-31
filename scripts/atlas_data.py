from networks import A,O,np,pd,Path,zipfile,io
P=Path('results/phase3')
R=Path('data/raw/atlas')
features=dict(density=['density','edge_cv'],integration=['efficiency','path_length'],segregation=['clustering','modularity_binary','modularity_weighted'],nodes=[f'{a}_{b}' for a in ['degree','strength'] for b in ['mean','sd','max','cv']],spectrum=['lambda2','lambda_max','spectral_entropy'],topology=['h0_total','h0_max','h1_count','h1_total','h1_max','h1_observed','beta0_area','beta1_peak'],robustness=['targeted_auc','random_auc','attack_gap'])
ff={x:k for k,v in features.items() for x in v}
def save(d,n):d.to_csv(P/(n+'.csv'),index=False)
def key(s):return s.str.replace('_',' ',regex=False).str.lower().str.strip().str.replace(r'\s+',' ',regex=True)
def build():
    a=pd.read_csv(A/'species_official.csv').set_index('key').sort_index()
    pan=pd.read_csv(R/'pan.tsv',sep='\t',encoding='latin1').replace(-999,np.nan)
    pan.index=key(pan.MSW05_Binomial)
    z=zipfile.ZipFile(R/'phyl.zip')
    ph=pd.read_csv(z.open(next(i for i in z.namelist() if i.endswith('/Data/Traits/Trait_data.csv'))),encoding='latin1')
    ph.index=key(ph['Binomial.1.2'])
    assert pan.index.is_unique and ph.index.is_unique
    b=pd.read_csv(R/'observations.csv',low_memory=False)
    b=b[(b['class']=='Mammalia')&b['original brain size - units'].isin(['g','mg'])&b['brain size'].notna()].copy()
    assert b['brain size - units'].eq('kg').all()
    b['key']=key(b.species)
    save(b[b.key.isin(a.index)],'brain_sources')
    mass=b.groupby('key')['brain size'].median()*1000
    p=pan.reindex(a.index)
    h=ph.reindex(a.index)
    s=pd.read_csv(O/'scan_network_features.csv')
    audit=pd.read_csv(A/'crosswalk_official.csv')
    strict=set(audit.loc[audit.status=='both','key'])
    d=a[['groups','Order','Data quality','Sample size','Specimen origin']].copy()
    d['strict']=d.index.isin(strict)
    d['pan_match']=d.index.isin(pan.index)
    d['phyl_match']=d.index.isin(ph.index)
    d['BR']=s.groupby('key').BR.mean()
    meta=[]
    def add(x,v,source,field,family='ecology',kind='log'):
        d[x]=v
        if kind=='log':assert (d[x].dropna()>0).all(),x
        meta.append([x,source,field,family,kind])
    an=['female_maturity','male_maturity','gestation','weaning','litter_size','litter_frequency','interbirth','birth_mass','weaning_mass','mass','growth','lifespan','IMR','MRDT','metabolic_W','measurement_mass','temperature_K']
    cols=a.loc[:,'Female maturity (days)':'Maximum longevity (yrs)'].columns.tolist()+a.loc[:,'IMR (per yr)':'Temperature (K)'].columns.tolist()
    for x,col in zip(an,cols,strict=True):
        add(x,a[col],'AnAge',col,'physiology' if x in ['mass','metabolic_W','measurement_mass','temperature_K'] else 'life','raw' if x=='temperature_K' else 'log')
    add('BMR_O2',p.iloc[:,11],'PanTHERIA',p.columns[11],'physiology')
    add('brain_g',mass,'AnimalTraits','median kg x 1000, original g/mg','physiology')
    add('brain_ratio',d.brain_g/d.mass,'derived','brain_g/mass','physiology')
    add('brain_volume',d.BR,'MaMI','BR','physiology')
    add('volume_ratio',d.BR/d.mass,'derived','BR/mass','physiology')
    for x,j in [('diet_breadth',13),('habitat_breadth',16),('home_range',17),('population_density',25),('social_group',28)]:
        add(x,p.iloc[:,j],'PanTHERIA',p.columns[j])
    for x,j,k in [('herbivore',31,1),('omnivore',31,2),('carnivore',31,3),('above_ground',30,2),('nocturnal',5,1),('diurnal',5,3)]:
        v=p.iloc[:,j]
        add(x,v.eq(k).astype(float).where(v.notna()),'PanTHERIA',p.columns[j]+'='+str(k),kind='binary')
    add('plant_pct',h['Diet.Plant'].where(h['Diet.Method']=='Reported 000 Species'),'PHYLACINE','reported Diet.Plant',kind='raw')
    for x in ['Terrestrial','Marine','Freshwater','Aerial']:
        add(x,h[x].where(h['Life.Habit.Method']=='Reported'),'PHYLACINE',x+' reported only',kind='binary')
    loco=pd.read_csv(R/'loc.csv',usecols=['Genus_species','Loc_mode_Categorical'])
    loco.index=key(loco.Genus_species)
    loco=loco[loco.index.isin(d.index)].drop_duplicates()
    save(loco.reset_index(drop=True),'locomotion_candidates')
    assert loco.index.is_unique
    add('arboreal',loco.Loc_mode_Categorical.map({'A':1.,'T':0.}),'Nations','A vs T only',kind='binary')
    for x,n in a.Order.value_counts().items():
        if n>=10:add(x,a.Order.eq(x).astype(float),'AnAge','Order vs rest','clade','binary')
    add('rodent_vs_carnivore',a.Order.eq('Rodentia').astype(float).where(a.Order.isin(['Rodentia','Carnivora'])),'AnAge','Order within contrast','clade','binary')
    add('domestic',np.nan,'MaMI','paired only, no unique species label','clade','binary')
    m=pd.DataFrame(meta,columns=['trait','source','field','family','kind'])
    m['N']=m.trait.map(d.count())
    m['missing_or_outside']=92-m.N
    m['ones']=[d[x].sum() if k=='binary' else np.nan for x,k in zip(m.trait,m.kind)]
    save(m,'trait_dictionary')
    save(pd.DataFrame(ff.items(),columns=['feature','family']),'network_dictionary')
    with zipfile.ZipFile('data/raw/mami_data.zip') as archive:
        def edge(n):
            w=np.load(io.BytesIO(archive.read('data/connectivity/mami/conn_100/'+n+'.npy')))
            v=w[np.triu(w>0,1)]
            return v.std()/v.mean()
        s['edge_cv']=s.Filename.map(edge)
    for mode in ['base','alt']:
        if mode=='alt':s=s[['Filename','Name','key','BR','status']].merge(pd.read_csv(P/'alt_metrics.csv'),validate='1:1')
        t=pd.read_csv(O/'scan_betti.csv' if mode=='base' else P/'alt_betti.csv')
        s['beta1_peak']=s.Filename.map(t.groupby('Filename').beta1.max())
        s['beta0_area']=s.Filename.map(t.groupby('Filename').beta0.agg(lambda v:np.trapezoid(v,dx=.01)))
        for k in ['degree','strength']:s[k+'_cv']=s[k+'_sd']/s[k+'_mean']
        assert len(s)==225 and np.isfinite(s[list(ff)]).all().all()
        save(s,'scans_'+mode)
        g=s.groupby('key')[list(ff)].mean().reindex(a.index)
        assert g.notna().all().all()
        if mode=='base':
            save(d.join(g).reset_index(),'atlas')
            save(s.groupby('key')[list(ff)+['BR']].median().reindex(a.index).reset_index(),'median')
            save(s[s.status=='both'].groupby('key')[list(ff)+['BR']].mean().reset_index(),'strict')
            rows=[]
            for left,right in [('Dog','Wolf'),('Porcine','Wild Boar'),('Rabbit','Wild Rabbit')]:
                for x in ff:
                    l=s.loc[s.Name==left,x];r=s.loc[s.Name==right,x]
                    rows.append([left,right,x,len(l),len(r),l.mean(),r.mean(),l.mean()-r.mean()])
            save(pd.DataFrame(rows,columns=['domestic_label','wild_label','feature','n1','n2','mean1','mean2','delta']),'paired_labels')
        else:save(g.reset_index(),'alternative')
    print(m[['trait','N','ones']].to_string(index=False))
if __name__=='__main__':build()


