# Phase 2 reproduction

Run from the repository root. Use Python 3.12.14, pandas 3.0.1 and numpy 2.3.5 for audit.py. For phase 2 use Python 3.11.18 with versions in requirements-phase2.txt. The original run used a local dependency directory .venv on PYTHONPATH for gudhi and biopython, MKL_NUM_THREADS and OPENBLAS_NUM_THREADS set to 1. The optional local figure layout checker runs when installed. Outputs are single panels.

1. Supply the original user-provided Build 15 archive as data/raw/anage_dataset.zip (SHA256 e3ddb66e32e973a79932859ba53013e8f60d957c6ec01c6eb573e3ea3018d630). Run python scripts/audit.py to verify pinned MaMI, Build 14 and mirror, and produce official tables.
2. Save https://zenodo.org/api/records/23338764 as data/raw/tda.json (metadata only). Save the following URL in data/raw/tree.url and its contents in data/raw/mammals.tre (SHA256 480017aa53a786858d455c5881db7f2d1eeea9f8a174d7e4ff498a1c55745d3f).

https://raw.githubusercontent.com/n8upham/MamPhy_v1/740b70189c77fc168be17bd6ade204c755bcb19b/_DATA/MamPhy_fullPosterior_BDvr_Completed_5911sp_topoCons_NDexp_MCC_v2_target.tre

3. Create results/phase2/verified and run sequentially. Archive previous runs first if needed.

~~~powershell
New-Item -ItemType Directory -Force results/phase2/verified
python scripts/networks.py
python scripts/check_h1.py
python scripts/tree_cov.py
python scripts/associate.py
python scripts/phase2_plots.py
python scripts/phase2_report.py
~~~

The manifest indexes every output against shared parameters, code and input digests. The first failed shortest-path run was isolated outside the project. Only corrected outputs using contiguous matrices and Dijkstra are included. NetworkX checked all 225 efficiencies. Review analysis_report.md for estimands, exclusions and limitations.
