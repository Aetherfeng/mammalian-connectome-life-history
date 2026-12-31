from atlas_data import *
import hashlib,platform,importlib.metadata as md,json
from atlas_sources import sources
from scipy.stats import spearmanr,false_discovery_control
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
d=pd.read_csv(P/'atlas.csv').set_index('key')
r=pd.read_csv(P/'all_tests.csv')
s=pd.read_csv(P/'scans_base.csv')
t=pd.read_csv(P/'scans_alt.csv')
assert len(d)==92 and d.index.is_unique and len(s)==len(t)==225
assert (t.density<=s.density+1e-12).all()
assert not r.duplicated(['trait','feature','method','variant']).any()
assert len(r)==9628 and r.p.count()==8004 and r.q_primary.count()==1102
assert (r.q_primary<.05).sum()==5 and (r.q_global<.05).sum()==308
assert np.allclose(false_discovery_control(r.p.dropna()),r.q_global.dropna())
assert np.allclose(d.density*199,d.degree_mean)
mask=pd.read_csv(P/'eligibility.csv')
n=mask.availability.eq('eligible').groupby([mask.variant,mask.trait]).sum()
assert (r.n.values==n.reindex(pd.MultiIndex.from_frame(r[['variant','trait']])).values).all()
for v in r[r.method.eq('Spearman')&r.p.notna()].itertuples():
    ab=d[[v.trait,v.feature]].dropna()
    corr,p=spearmanr(ab.iloc[:,0],ab.iloc[:,1])
    assert np.allclose([corr,p],[v.estimate,v.p],atol=1e-10)
pgls=r[r.method.eq('PGLS')]
x=pgls.pivot(index=['trait','feature'],columns='variant',values=['n','estimate','q_global'])
x.columns=['_'.join(k) for k in x.columns]
x=x.join(r[r.q_primary.notna()].set_index(['trait','feature'])[['q_primary']])
save(x.sort_values('q_primary').reset_index(),'sensitivity')
clusters=pd.read_csv(P/'clusters.csv').set_index('key')
g=s.groupby('key')[['SNR','DTI resolution','density','BR']].mean().join(clusters,how='inner')
save(g.groupby('cluster').median(numeric_only=True).reset_index(),'cluster_quality')
(P/'report.md').write_bytes(Path('docs/PHASE3_REPORT.md').read_bytes())
(P/'protocol.md').write_bytes(Path('docs/PHASE3_LOCK.md').read_bytes())
files=[A/'species_official.csv',A/'crosswalk_official.csv',A/'scans.csv',O/'scan_network_features.csv',O/'scan_betti.csv',O/'metrics.csv',O/'covariance.csv',Path('data/raw/mami_data.zip'),Path('data/raw/anage_dataset.zip'),Path('data/raw/mammals.tre')]+list(R.iterdir())
meta=dict(protocol='e084093',seed=20261231,python=platform.python_version(),versions={k:md.version(k) for k in ['numpy','pandas','scipy','networkx','gudhi','matplotlib']},sources=sources,inputs={str(f):digest(f) for f in files},scripts={p.name:digest(p) for p in Path('scripts').glob('*.py')},outputs={p.name:digest(p) for p in P.iterdir() if p.name!='manifest.json'},parameters='protocol.md and report.md',checks='225 aligned scans, alternate edge counts, 92 unique keys, 9628 N checks, 1102 Spearman estimates and P, BH, contrast uniqueness')
(P/'manifest.json').write_text(json.dumps(meta,indent=2))
print('Checks passed',len(meta['outputs']))
