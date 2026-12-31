"""Reproducible provisional audit. Run after obtaining MaMI. No fuzzy matching."""
import hashlib, io, json, platform, re, urllib.request, zipfile
from pathlib import Path
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parents[1]
raw = root/'data/raw'
out = root/'data/processed/audit'
out.mkdir(exist_ok=True, parents=True)
urls = {
 'mami_data.zip':'https://zenodo.org/records/7143143/files/data.zip?download=1',
 'anage_mirror.tsv':'https://raw.githubusercontent.com/trwilcoxson/animal-longevity-analysis/4beecc5510b822154996126fafd1fd31509bfbf1/data/anage_data.txt',
 'anage_build14.zip':'https://hagr.ageing-map.org/species/dataset.zip'}
if (raw/'anage_dataset.zip').exists():
    urls['anage_dataset.zip']='https://genomics.senescence.info/species/dataset.zip'
manifest = {}
for file,url in urls.items():
    p = raw/file
    if not p.exists():
        data = urllib.request.urlopen(url,timeout=120).read()
        p.write_bytes(data)
    data = p.read_bytes()
    manifest[file] = dict(url=url, bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    if file.endswith('.zip'):
        with zipfile.ZipFile(p) as archive:
            assert archive.testzip() is None
            manifest[file]['members'] = archive.namelist()
assert manifest['anage_build14.zip']['sha256']=='9f7b97f96fd7e1fecb852fe22f28e2418b220f7ff1f8038b066ca8ad7e54c48f'
assert manifest['mami_data.zip']['sha256']=='2fe007a7af5e3fa88b21dad8ff89ca76bffff8dd09a20719c9cb3d7ef5c06328'
assert manifest['anage_mirror.tsv']['sha256']=='98867969fbd4d0bed6bab415c2715bb19079dbd7f92bdc26e5961856aa1c1519'
(out/'inputs.json').write_text(json.dumps(manifest,indent=2))
z = zipfile.ZipFile(raw/'mami_data.zip')
def table(name):
    return pd.read_csv(z.open('data/info/'+name+'.csv'),encoding='latin1').replace(r'\s+',' ',regex=True)
def save(df,name):
    df.to_csv(out/(name+'.csv'),index=False,encoding='utf-8-sig')
info,extra,listing = map(table,['info','extra_info','list1'])
scans = info.merge(extra,on='Filename',how='outer',validate='1:1',suffixes=('','_extra'))
assert len(scans)==len(info)==len(extra)==225 and scans.Name.nunique()==124
checks=[]
for k in [50,100,150]:
    for n in sorted(z.namelist()):
        if f'/conn_{k}/' not in n or not n.endswith('.npy'):
            continue
        x=np.load(io.BytesIO(z.read(n)),allow_pickle=False)
        ok=x.shape==(2*k,2*k) and np.isfinite(x).all() and (x>=0).all() and np.array_equal(x,x.T) and np.any(np.triu(x,1)>0)
        checks.append([k,Path(n).stem,n,x.shape[0],np.count_nonzero(x.diagonal()),bool(ok)])
qc=pd.DataFrame(checks,columns=['k','Filename','member','nodes','nonzero_diag','pass'])
qc['linked']=qc.Filename.isin(scans.Filename)
save(qc,'matrix_qc')
for k,t in qc.groupby('k'):
    scans[f'qc{k}']=scans.Filename.map(t.set_index('Filename')['pass']).eq(True)
save(scans,'scans')
save(listing[~listing.Name.isin(info.Name)],'list_only')
def clean(s):
    return ' '.join(s.lower().split()[:2])
groups=[]
for name,g in scans.groupby('Name'):
    l=listing[listing.Name==name]
    assert len(l)==1
    genus,abbr=l.iloc[0][['Genus','Species']]
    ref=''
    if pd.notna(abbr) and len(abbr.split())>=2 and abbr.startswith(genus[0]+'.'):
        ref=clean(genus+' '+abbr.split()[1])
    names={clean(s) for s in g.Species.dropna() if re.match(r'^[A-Za-z]+ [a-zA-Z]+',s) and s.split()[0].lower() in set(g.Genus.dropna().str.lower())}
    keys=names|({ref} if ref else set())
    status='conflict' if len(keys)>1 or name in ['Colobus','Mara'] else ('both' if names and ref else 'single' if keys else 'missing')
    key=next(iter(keys)) if status in ['both','single'] else ''
    groups.append([name,len(g),g.qc100.sum(),g[['qc50','qc100','qc150']].all(axis=1).sum(),g['Common-Name'].iloc[0],'|'.join(sorted(g.Species.dropna().unique())),ref,status,key])
cross=pd.DataFrame(groups,columns=['Name','scans','pass100','pass_all','common','info_species','list_binomial','status','key'])
assert cross.scans.sum()==225
summary={'Python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__}
sources = [('mirror',raw/'anage_mirror.tsv'),('build14',zipfile.ZipFile(raw/'anage_build14.zip').open('anage_data.txt'))]
if 'anage_dataset.zip' in urls:
    sources.append(('official',zipfile.ZipFile(raw/'anage_dataset.zip').open('anage_data.txt')))
for label,source in sources:
    a=pd.read_csv(source,sep='\t',encoding='latin1',dtype={'HAGRID':str})
    traits=list(a.columns[9:21])+list(a.columns[25:30])
    life,weight,bmr=traits[11],traits[9],traits[-3]
    save(pd.DataFrame({'field':a.columns,'dtype':a.dtypes.astype(str).values,'nonmissing':a.count().values}),'dictionary_'+label)
    m=a[a.Class=='Mammalia'].copy()
    m['key']=(m.Genus+' '+m.Species).str.strip().str.lower()
    assert m.key.is_unique
    save(m,'mammals_'+label)
    c=cross.merge(m,on='key',how='left',validate='m:1')
    c['reason']=np.select([c.status.isin(['conflict','missing']),c.pass100.eq(0),c.HAGRID.isna(),c[life].isna()],[c.status,'no_network','no_exact_match','missing_lifespan'],default='lifespan_present')
    save(c,'crosswalk_'+label)
    save(c[c.reason!='lifespan_present'],'exclusions_'+label)
    counts=[]
    for mode,mask in [('eligible',c.pass100.gt(0)),('both',c.pass100.gt(0)&c.status.eq('both')),('all_k',c.pass_all.gt(0))]:
        b=c[mask & c.HAGRID.notna()]
        s=b.drop_duplicates('key').copy()
        good=s['Data quality'].isin(['acceptable','high'])
        s['groups']=s.key.map(b.groupby('key').Name.agg('|'.join))
        if mode=='eligible':
            save(s,'species_'+label)
        for t in traits:
            s['missing_'+t]=s[t].isna()
        save(s[['key']+['missing_'+t for t in traits]],'missing_'+label+'_'+mode)
        counts.append(dict(mode=mode,groups=len(b),species=len(s),**s[traits].count().to_dict(),
            life_weight=len(s.dropna(subset=[life,weight])),life_weight_bmr=len(s.dropna(subset=[life,weight,bmr])),
            quality_life=len(s[good].dropna(subset=[life])),quality_triple=len(s[good].dropna(subset=[life,weight,bmr]))))
    if label=='mirror':
        mirror=set(c.index[c.HAGRID.notna()])
        baseline=a.copy()
    else:
        print(label,'different matched group indices',sorted(mirror ^ set(c.index[c.HAGRID.notna()])))
        diff=baseline.merge(a,on=['Genus','Species'],how='outer',indicator=True,suffixes=('_mirror','_'+label))
        save(diff,'comparison_'+label)
    save(pd.DataFrame(counts),'counts_'+label)
    summary[label]=dict(rows=len(a),mammals=len(m),counts=counts)
(out/'run.json').write_text(json.dumps(summary,indent=2))
print(qc.groupby('k')[['pass','linked']].sum(),cross.status.value_counts())
print(cross[cross.status=='conflict'][['Name','info_species','list_binomial']])
print(pd.read_csv(out/'counts_mirror.csv').to_string(index=False))
