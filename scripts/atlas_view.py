from atlas_data import *
import json,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import sys
r=pd.read_csv(P/'all_tests.csv')
d=pd.read_csv(P/'atlas.csv').sort_values(['Order','key'])
m=pd.read_csv(P/'trait_dictionary.csv')
b=r[(r.method=='PGLS')&(r.variant=='base')]
mat=b.pivot(index='trait',columns='feature',values='estimate').loc[m.trait,list(ff)]
q=b.pivot(index='trait',columns='feature',values='q_primary').loc[m.trait,list(ff)]
plt.rcParams.update({'font.family':'Arial','font.size':9})
def export(fig,name):
    path=Path.home()/'.codex/skills/nature-figure/scripts'
    if path.exists():
        sys.path.insert(0,str(path))
        from audit_panel_alignment import require_matplotlib_panel_alignment
        require_matplotlib_panel_alignment(fig,json_out=P/(name+'_layout.json'))
    fig.savefig(P/(name+'.png'),dpi=180)
    plt.close(fig)
fig,ax=plt.subplots(figsize=(12,14))
fig.subplots_adjust(left=.23,right=.97,top=.9,bottom=.15)
cm=plt.get_cmap('RdBu_r').copy()
cm.set_bad('#d6dedf')
ax.imshow(mat,aspect='auto',vmin=-1,vmax=1,cmap=cm)
for i,j in zip(*np.where(q.values<.05)):ax.text(j,i,'*',color='white',fontsize=16,ha='center',va='center_baseline')
ax.set_yticks(range(len(m)),[f'{x.trait}   ({x.N})' for x in m.itertuples()])
ax.set_xticks(range(len(ff)),list(ff),rotation=60,ha='right')
for i in [2,4,7,15,18,26]:ax.axvline(i-.5,color='white',lw=1.4)
for i in [13,22,39]:ax.axhline(i-.5,color='white',lw=1.4)
fig.text(.04,.957,'Mammalian connectome and life history',fontsize=21,weight='bold',color='#133747')
fig.text(.04,.928,'Brownian PGLS    /    Blue = negative    •    Red = positive    •    Grey = untested    •    * primary BH q < 0.05',fontsize=12)
fig.text(.04,.028,'Colors saturate at ±1. Standardized slopes for continuous traits and adjusted differences in outcome SD for binary traits. Counts in parentheses.')
export(fig,'association_map')
fig,ax=plt.subplots(figsize=(16,12))
fig.subplots_adjust(left=.16,right=.98,top=.91,bottom=.24)
u=d[m.trait].notna().astype(int).values
quality=d['Data quality'].map({'low':2,'questionable':2,'acceptable':3,'high':4}).values
ax.imshow(np.column_stack([u,quality]).T,aspect='auto',cmap=ListedColormap(['#ebefee','#247e81','#d5733d','#88afd1','#284c75']),vmin=0,vmax=4)
ax.set_xticks(range(len(d)),d.key,rotation=90,fontsize=7)
ax.set_yticks(range(len(m)+1),m.trait.tolist()+['AnAge quality'])
for j in np.where(d.Order.values[1:]!=d.Order.values[:-1])[0]:ax.axvline(j+.5,color='white',lw=1.3)
fig.text(.04,.954,'Trait coverage across 92 species',fontsize=20,weight='bold',color='#133747')
fig.text(.04,.926,'Teal = available    /    Grey = missing or outside contrast    /    Last row: orange = low or questionable, light blue = acceptable, dark blue = high. White lines separate orders.',fontsize=11)
export(fig,'coverage')
labels='雌性成熟|雄性成熟|妊娠期|断奶年龄|每胎数量|年产胎次|繁殖间隔|出生体重|断奶体重|成年体重|生长率|最长寿命|初始死亡率|死亡率倍增时间|代谢率 W|代谢测量体重|体温 K|基础耗氧率|脑重量 g|脑重体重比|脑容量|脑容量体重比|食谱宽度|栖息地宽度|活动范围|种群密度|社会群体大小|草食|杂食|肉食|离地活动|仅夜行|仅昼行|植物食物占比|陆生|海洋|淡水|飞行|树栖对地栖|灵长目|食肉目|翼手目|啮齿目|偶蹄目|啮齿目对食肉目|家养对野生'.split('|')
assert len(labels)==len(m)
html="""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>哺乳动物脑网络图谱</title>
<style>body{font:15px/1.6 'Microsoft Yahei',sans-serif;background:#f5f7f6;color:#153847;max-width:1450px;margin:auto;padding:24px}h1{margin:3px 0}small{letter-spacing:2px;color:#17786b}section{background:white;border:1px solid #dde6e6;padding:16px;margin:12px 0;border-radius:10px}select{padding:9px;border:1px solid #bdd1d4;border-radius:5px;font-size:14px}table{border-collapse:separate;border-spacing:2px;width:100%;font-size:12px}th{background:white;position:sticky;top:0;z-index:1;white-space:nowrap}td{text-align:center;padding:4px;cursor:pointer;min-width:26px}td:first-child,th:first-child{text-align:left;position:sticky;left:0;background:white;min-width:155px}th:first-child{z-index:3}td:hover{outline:2px solid #0f424c}th span{writing-mode:vertical-rl;transform:rotate(180deg);padding:5px}#grid{overflow:auto;max-height:64vh}#note{padding:10px 0;min-height:52px}a{color:#12766c}</style>
<small>PHASE 3　 /　 BROAD DISCOVERY</small><h1>哺乳动物生命史与脑网络图谱</h1>
92 个物种　·　46 个变量与对比　·　29 个网络指标　·　8,004 项可估计检验
<section><b>主分析有 5 项通过组内 FDR，均待独立验证。</b> 代谢与最长 H1 区间的关系受体重共线性和补边规则影响。严格匹配后，种群密度和体温结果改变方向。<br>原始相关、校正后的回归和交互项含义不同。蓝色为负，红色为正，颜色在绝对值 1 饱和。灰色为未估计。星号表示所选校正范围内 q &lt; 0.05。</section>
<select id="mode"><option value="PGLS/base">系统发育校正</option><option value="OLS/base">普通回归</option><option value="Spearman/base">秩相关</option><option value="PGLS/strict">严格匹配</option><option value="PGLS/median">扫描中位数</option><option value="PGLS/alternative">去除弱边</option><option value="quadratic/base">二次项</option><option value="interaction/base">灵长目交互项</option></select>
<select id="scope"><option value="q_primary">主分析 FDR</option><option value="q_global">全局 FDR</option><option value="q_family">家族 FDR</option></select>
<section><div id="note">点击方格查看样本量、估计值、95% 区间和校正结果。</div><div id="grid"></div></section>
<a href="coverage.png">数据覆盖图</a>　<a href="all_tests.csv">全部检验</a>　<a href="trait_dictionary.csv">变量字典</a>　<a href="report.md">报告</a>
<script>
const rows=ROWS, labels=LABELS, feats=FEATS;
const el=id=>document.getElementById(id),num=x=>x==null?'—':Number(x).toPrecision(3);
function render(){
let mode=el('mode').value,scope=el('scope');scope.options[0].disabled=mode!='PGLS/base';if(scope.options[0].disabled&&scope.value=='q_primary')scope.value='q_global';
let data=rows.filter(r=>r.method+'/'+r.variant==mode),tab=document.createElement('table');
tab.innerHTML='<thead><tr><th>变量（可用 N）</th>'+feats.map(x=>'<th><span>'+x+'</span></th>').join('')+'</tr></thead>';
let body=tab.createTBody();
for(let [key,label] of Object.entries(labels)){
let sub=data.filter(r=>r.trait==key);if(!sub.length)continue;let tr=body.insertRow();tr.insertCell().textContent=label+' ('+sub[0].n+')';
for(let r of sub){let c=tr.insertCell(),v=r.estimate;c.textContent=v==null?'·':r[scope.value]!=null&&r[scope.value]<.05?'★':' ';c.style.background=v==null?'#dce1e2':'rgba('+(v<0?'39,110,158':'192,69,45')+','+(.05+.85*Math.min(1,Math.abs(v)))+')';c.title=label+' × '+r.feature;c.onclick=()=>{el('note').textContent=c.title+'　N = '+r.n+'　'+(v==null?r.reason:'估计 '+num(v)+'　95% 区间 ['+num(r.lower)+', '+num(r.upper)+']　P '+num(r.p)+'　主分析 q '+num(r.q_primary)+'　全局 q '+num(r.q_global)+'　家族 q '+num(r.q_family))}}
}
el('grid').replaceChildren(tab);el('note').textContent='点击方格查看具体结果。当前模型可估计 '+data.filter(x=>x.p!=null).length+' 项。'}
el('mode').onchange=el('scope').onchange=render;render()</script></html>"""
(P/'atlas.html').write_text(html.replace('ROWS',r.to_json(orient='records',double_precision=15)).replace('LABELS',json.dumps(dict(zip(m.trait,labels)))).replace('FEATS',json.dumps(list(ff))),encoding='utf8')
