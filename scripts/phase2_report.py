from pathlib import Path
import hashlib, importlib.metadata as md,platform,json,zipfile
import pandas as pd
O=Path('results/phase2/verified')
A=Path('data/processed/audit')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
with zipfile.ZipFile('data/raw/anage_dataset.zip') as z:
    assert b'Build 15' in z.read('release.html')
    assert z.read('anage_data.txt').splitlines()==Path('data/raw/anage_mirror.tsv').read_bytes().splitlines()
c=pd.read_csv(A/'crosswalk_official.csv')
v=c[c.reason.isin(['conflict','no_exact_match'])][['Name','scans','common','info_species','list_binomial','key','reason']].copy()
lookup={'Asian Otter':'aonyx cinereus','Goat':'capra hircus','Horse':'equus caballus','Donkey':'equus asinus','Ind Hog Deer':'axis porcinus','Meerkat':'suricata suricatta','Wilderbeest':'connochaetes taurinus'}
v['candidate_only']=v.Name.map(lookup)
assert set(lookup.values())<=set(pd.read_csv(A/'mammals_official.csv').key)
v['action']=v.reason.map({'conflict':'check specimen identity and original source','no_exact_match':'review synonym and species boundaries'})
v['included']=False
v.to_csv(O/'taxonomy_review.csv',index=False)
r=pd.read_csv(O/'exploratory_associations.csv')
assert len(r)==51 and r.notna().all().all() and (r.lower<=r.estimate).all() and (r.upper>=r.estimate).all()
assert (r[r.model=='PGLS'].q_family>.05).all()
assert len(pd.read_csv(O/'scan_network_features.csv'))==225
assert len(pd.read_csv(O/'species_network_features.csv'))==106
assert len(pd.read_csv(O/'robustness_curves.csv'))==331*21
assert len(pd.read_csv(O/'betti_curves.csv'))==331*101
versions={k:md.version(k) for k in ['pandas','numpy','scipy','gudhi','networkx','biopython','matplotlib','pillow']}
params=dict(seed=20261231,workers=5,vertices=200,positive_binary=True,self_loops=False,louvain_resolution=1,field=2,filtration='descending rank max / 19900; missing at 1',random_orders=50,static_degree_orders=1,removed_step=.05,bootstrap=3000,phylogeny='Upham NDexp completed MCC Brownian',correction='BH per family and global',versions=versions,python=platform.python_version(),audit_python=json.loads((A/'run.json').read_text())['Python'])
inputs=[Path('data/raw')/n for n in ['mami_data.zip','anage_dataset.zip','mammals.tre','tda.json','anage_mirror.tsv','anage_build14.zip']]+[A/n for n in ['scans.csv','species_official.csv','crosswalk_official.csv','mammals_official.csv']]
params['inputs']={str(p):sha(p) for p in inputs}
params['tree_url']=Path('data/raw/tree.url').read_text().strip()
params['scripts']={p.name:sha(p) for p in Path('scripts').glob('*.py')}
text="""# MaMI × AnAge 第二阶段探索报告

## 主要发现

89 个物种中，最高寿命的中位数为 22.1 年，四分位数为 17.0 和 30.5 年。针对高连接节点的攻击耐受性与寿命的秩相关较弱（ρ = 0.164）。随机移除时相关更强（ρ = 0.327），但校正体重、脑容量和亲缘关系后接近零（标准化 β = 0.013）。不能据此认为长寿物种的网络更耐攻击。

H1 总持续长度与寿命的原始相关最强（ρ = −0.552，物种自助法 95% 区间 −0.689 至 −0.367）。控制体重和脑容量的普通回归系数转正，加入系统发育后 β = −0.207，95% 区间 −0.469 至 0.056。方向和大小依赖模型。只积分至实际边用尽的事后敏感性分析得到 ρ = −0.447，PGLS β = −0.074。现阶段不能将 H1 解释为独立寿命标志。

普通回归中，定向攻击 AUC 和随机减定向的差值通过组内 BH 校正（均 q ≈ 0.008），两者共享同一个指标。加入亲缘关系后，12 项主要 PGLS 检验最小 q 为 0.371。代谢与效率、密度的正相关及体重与最大特征值的负相关也未在校正后保留。无显著证据不等于不存在效应。

![各模型估计](correlation_heatmap.png)

![寿命与定向攻击](lifespan_vs_robustness.png)

## 数据和排除

用户提供的 AnAge ZIP 内 release.html 确认 Build 15，TSV 与镜像逐行相同。公告为 4671，实际非空记录 4645，其中哺乳动物 1349。依据实际数据计数。MaMI v3 共 225 次扫描、124 个标签。15 个冲突标签涉及 25 次扫描，仅保留扫描和标签结果。其余标签按学名合并狗与狼、家猪与野猪、家兔与野兔，得到 106 个候选学名。14 个未匹配标签涉及 22 次扫描。92 个匹配物种均有成年体重，3 个无寿命，89 个进入寿命和体重分析（175 次扫描，44 个物种仅一次）。其中 44 个缺代谢率，45 个进入代谢分析（82 次扫描）。未因质量等级、显著性、离群或连通性删样本。taxonomy_review.csv 中的候选只供复核。

逐扫描计算后，同一学名内对所有扫描取算术平均，模型中每物种等权。BR 与 GM + WM 一致，作为脑容量，成年体重用 Adult weight (g)，代谢用 Metabolic rate (W)，寿命用 Maximum longevity (yrs)。完整物种清单见 species_network_features.csv，逐检验去留见 cohort_log.csv，原始冲突保留在 taxonomy_review.csv。descriptive.csv 概括 92 个匹配物种的逐列非缺失值，代谢率单列有 46 个。

## 方法与边界

- 200 节点矩阵去自环，正权即边。二值全局效率按全部有序异节点对平均，不可达贡献零。5 张非全连通网络的路径长度仅按可达对平均。全局效率逐一扫描用 NetworkX 复核。平均局部聚类含零值。Louvain 二值和原始权重各运行一次，分辨率 1。节点度、强度和归一化拉普拉斯升序谱见 nodes_spectrum.csv，谱序号与节点无对应关系。谱熵按 log(200) 归一化。
- 鲁棒性按初始度从大到小静态移除，平度随机打破一次，另随机排列 50 次取均值。每次移除 10 个节点，以最大连通分量除以原始 200，梯形积分上限 0.5。曲线接近上限，存在天花板效应。物种曲线的 random_sd 为扫描内标准差的平均值。随机种子 20261231，移除序列加文件名字典序从零起的索引。
- [García-Avello Bofías 的 MaMI TDA 基线](https://zenodo.org/records/23338764) 已报告结构和模拟活动网络的 f-vector 与 Betti 曲线。本轮按其结构网络输出类型保存 101 个阈值的边、三角形、β0 和 β1，顶点固定 200。未读取其 2.87 GB 的 100 分区 pickle，未逐值复现其滤过或活动模拟，不主张首次应用。
- GUDHI 旗复形按正权从大到小加入，平权同时进入，阈值为累积边数除以 19900，缺边在 1 补齐。边折叠后展开至二维，系数域 F2，仅统计正长度有限区间，H0 排除永久分支。H1 长环可能来自补边规则。另用不折叠、无补边复形复核全部 225 张图，环数及开放环数一致，按密度截尾后的总长度与原值满足精确分解。H1 不直接对应解剖结构。
- 双侧 Spearman 使用渐近 P、3000 次物种重抽样百分位区间，原始分析忽略亲缘依赖。OLS 和 PGLS 使用对数性状、对数成年体重和对数 BR，体重作结局时只调 BR。所有连续列在各队列内标准化，含截距，经典 t 区间。PGLS 用 [Upham 等](https://doi.org/10.1371/journal.pbio.3000494) 的 NDexp 完整 MCC 单树，92 个二名法精确匹配，协方差为从共同祖先到两物种最近共同祖先的共享枝长，固定布朗运动假设。未传播树不确定性。额外调密度时跳过密度自身。效率和密度可能高度共线。
- 热图展示 12 项原始相关和两类回归，颜色表示估计方向，ρ 和 β 含义不同。按各模型 12、12、12、11 项分别 BH 校正，事后 H1 截尾的四项另为一组。另列全部 51 项合并校正。未按结果筛选。后续需检查多树、体型共线性、重复扫描稳定性、采集质量、家养分组和匹配不确定性。生态、繁殖、衰老及其他研究维度继续保留。

## 全部估计

life 为最长寿命，metabolism 为代谢率，mass 为成年体重。区间为 95%。q 为组内 BH。

|性状|指标|方法|N|估计 [下限, 上限]|P|q|
|---|---|---|---:|---:|---:|---:|
"""
for x in r.itertuples():
    text+=f'|{x.trait}|{x.feature}|{x.model}|{x.n}|{x.estimate:.3f} [{x.lower:.3f}, {x.upper:.3f}]|{x.p:.3g}|{x.q_family:.3g}|\n'
text+='\n## 复现记录\n\n每项输出的校验值和公共运行参数见 [manifest.json](manifest.json)。按 docs/PHASE2.md 复跑。\n\n~~~json\n'+json.dumps(params,indent=2)+'\n~~~\n'
(O/'analysis_report.md').write_text(text,encoding='utf8')
params['outputs']={p.name:sha(p) for p in O.iterdir() if p.is_file() and p.name!='manifest.json'}
(O/'manifest.json').write_text(json.dumps(params,indent=2))
print(len(params['outputs']),versions)
