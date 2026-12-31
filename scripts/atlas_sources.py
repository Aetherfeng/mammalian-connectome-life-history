"""Fetch fixed Phase 3 inputs. Run at repo root after Phase 2."""
import urllib.request as u,hashlib,zipfile,io
from pathlib import Path
root=Path('data/raw/atlas')
sources={
'pan.tsv':('https://raw.githubusercontent.com/pedroj/Megafauna/178af39dc4d839cc3ec297e136e199b7b848bef6/datasets/PanTHERIA_1-0_WR05_Aug2008.txt','f9520c4058add0b0a440ada195448b7e6ee1fffeb14577fba452884f44c9de2a'),
'phyl.zip':('https://codeload.github.com/MegaPast2Future/PHYLACINE_1.2/zip/refs/heads/master','2fb87f0b994ee82daa6691931f15971535322a2e'),
'observations.csv':('https://raw.githubusercontent.com/animaltraits/animaltraits.github.io/06c872793e83d448538a12f6f98dbad389a86703/docs/observations.csv','0e77db32c83825fc89cad8de7a2de88267bdce955d446b864f2e47b7c33169e0'),
'loc.csv':('https://media.githubusercontent.com/media/jonnations/Locomotion_Book/16f70336cd0aa0f06ec0ff399421e6b40682bce9/Data/Extant_Master.csv','6b5208f47343eb4872a9ec31abc01f6c6b894402b32ae55a35552ec3f16bb6de')}
if __name__=='__main__':
    root.mkdir(exist_ok=True,parents=True)
    Path('results/phase3').mkdir(exist_ok=True,parents=True)
    for n,(url,pin) in sources.items():
        dest=root/n
        data=dest.read_bytes() if dest.exists() else u.urlopen(url,timeout=180).read()
        if n=='phyl.zip':
            if zipfile.ZipFile(io.BytesIO(data)).comment.decode()!=pin and not dest.exists():
                data=u.urlopen(url.replace('refs/heads/master',pin),timeout=180).read()
            assert zipfile.ZipFile(io.BytesIO(data)).comment.decode()==pin
        else:assert hashlib.sha256(data).hexdigest()==pin
        if not dest.exists():dest.write_bytes(data)
        print(n,len(data))
