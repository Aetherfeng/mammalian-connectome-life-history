from shared import *
import shutil,hashlib,json,platform,importlib.metadata as md
from PIL import Image
root=Path('phase4')
for n in ['logs','summary']:(root/n).mkdir(exist_ok=True)
for p in P.glob('*.log'):shutil.copyfile(p,root/'logs'/p.name)
for p in P.glob('*.png'):
    Image.open(p).verify()
    shutil.copyfile(p,root/p.name)
for n in ['bat_profile','diagnostics','scores','stability','loadings','order_gain']:
    shutil.copyfile(P/(n+'.csv'),root/'summary'/(n+'.csv'))
pd.read_csv(P/'models.csv').drop(columns='excluded').to_csv(root/'summary/models.csv',index=False)
def hashes(paths):return {str(p.as_posix()):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
inputs=[Path('data/raw/mami_data.zip'),Path('results/phase2/verified/covariance.csv')]+[Q/(k+'.csv') for k in ['scans_base','atlas','trait_dictionary','clusters','alternative','network_dictionary']]
meta=dict(seed=seed,python=platform.python_version(),versions={k:md.version(k) for k in ['numpy','pandas','scipy','igraph','texttable','gudhi','scikit-learn','threadpoolctl','matplotlib','pillow']},inputs=hashes(inputs),outputs=hashes(P.glob('*.*')),scripts=hashes(root.glob('*.py')),parameters='phase4/README.md')
(root/'manifest.json').write_text(json.dumps(meta,indent=2))
print(len(meta['outputs']))
