# Data provenance and download instructions

Raw data are not committed to Git. Store downloads locally under `data/raw/`.

## 1. MaMI v3 connectivity matrices

- DOI: https://doi.org/10.5281/zenodo.7143143
- Landing page: https://zenodo.org/records/7143143
- Small archive: `data.zip`, 6.0 MB
- MD5 reported by Zenodo: `bf52dfd87b20fc565dd2bca626a7f65a`
- Contents: connectivity matrices derived from MRI scans.
- Do not download `raw_results.zip` (9.0 GB) for the initial workflow.

Download (PowerShell):
```powershell
New-Item -ItemType Directory -Force data/raw | Out-Null
Invoke-WebRequest "https://zenodo.org/records/7143143/files/data.zip?download=1" -OutFile "data/raw/mami_data.zip"
Get-FileHash "data/raw/mami_data.zip" -Algorithm SHA256
```

Download (macOS/Linux):
```bash
mkdir -p data/raw
curl -L --fail "https://zenodo.org/records/7143143/files/data.zip?download=1" -o data/raw/mami_data.zip
sha256sum data/raw/mami_data.zip
```

## 2. AnAge

- Official page: https://genomics.senescence.info/species/
- Official download endpoint: https://genomics.senescence.info/species/dataset.zip
- Format: zipped tab-delimited raw data.
- Build shown on official site at project setup: Build 15 (2023-07-03), 4,671 entries. Verify build after download.

PowerShell:
```powershell
Invoke-WebRequest "https://genomics.senescence.info/species/dataset.zip" -OutFile "data/raw/anage_dataset.zip"
Get-FileHash "data/raw/anage_dataset.zip" -Algorithm SHA256
```

macOS/Linux:
```bash
curl -L --fail "https://genomics.senescence.info/species/dataset.zip" -o data/raw/anage_dataset.zip
sha256sum data/raw/anage_dataset.zip
```

## 3. Integrity and licensing
- Preserve the original archives unchanged.
- Record download date, source URL, byte size, SHA-256, archive member names, and license/terms in the project data manifest.
- MaMI v3 landing page identifies CC BY 4.0. Cite the dataset and attribute the authors.
- Check AnAge's current terms before redistributing data. Do not assume that a public download means unrestricted redistribution.
- Never commit raw archives by default. This avoids large binaries and license ambiguity.

## 4. Important cohort facts
MaMI v3 describes 124 mammalian species and 225 scans including replicas. Do not treat 225 scans as 225 independent species.

## Phase 1 inventory, 2026-12-31
Run python scripts/audit.py from the root with numpy and pandas. It retrieves missing audit inputs and checks pinned hashes. Retry python scripts/download_data.py for the current official ZIP first, then rerun the audit to add official outputs. Inspect release.html before assigning a build. Keep all data local per D-004 and HAGR conditions.
- MaMI v3 data.zip 5957909 bytes SHA256 2fe007a7af5e3fa88b21dad8ff89ca76bffff8dd09a20719c9cb3d7ef5c06328
- AnAge provisional TSV 786146 bytes SHA256 98867969fbd4d0bed6bab415c2715bb19079dbd7f92bdc26e5961856aa1c1519. Source URLs in scripts/audit.py. Same bytes at danielquinterovall/longevity-vertebrates@801d6ef5e2d0d5bb871359cc3b539e94fe8580ad/anage_data.txt. Same lines at eslamhussienabuelella/anage-lifespan-eda@b8352cb46becc1624478cee44053a123f6db7b2d/data/anage_data.txt. 4645 parsed records, 1349 Mammalia. Highest ID 4671 does not establish version.
- HAGR ageing-map ZIP 151620 bytes SHA256 9f7b97f96fd7e1fecb852fe22f28e2418b220f7ff1f8038b066ca8ad7e54c48f. Embedded release.html states Build 14. 4219 parsed records. Never join releases on HAGRID.

Local data/processed/audit contains inputs.json (members and hashes), run.json (versions, N), scans.csv (Filename join of info and extra_info, BR and SNR as supplied), matrix_qc.csv (k is folder suffix, nodes=2k), list_only.csv, dictionaries (original field names with units), mammals, crosswalk (one row per Name), exclusions (lifespan endpoint), species (one per key, groups lists all labels, other group fields show first row only), missing flags, comparisons and counts. Use scans and crosswalk for replication counts. Adult weight is distinct from Body mass in the metabolic fields. No imputation. No random steps.

## Phase 2 local inputs
AnAge Build 15 official ZIP supplied locally, 169150 bytes, 4645 nonblank data rows, 1349 mammals. Exact TSV line agreement with the pinned mirror. See docs/PHASE2.md for checksums and the Upham NDexp MCC tree source. Zenodo 23338764 metadata used for structural TDA baseline scope only.

## Phase 3 sources
Pinned files and verification in scripts/atlas_sources.py and local results/phase3/manifest.json. PHYLACINE 1.2 repository archive commit 2fb87f0b994ee82daa6691931f15971535322a2e, PanTHERIA WR05 from pedroj/Megafauna, AnimalTraits standardized observations (original mass units only for brain), Nations et al. Extant_Master.csv. Sources and scientific limitations are listed in docs/PHASE3_REPORT.md. Dryad API 401 for Burger file 94072 and Figshare 403 for COMBINE, both excluded. AnimalTraits and PanTHERIA used instead. Raw and individual derived data remain local.

Phase 4 uses only existing local matrices, Phase 2 covariance and Phase 3 tables. See phase4/manifest.json for input hashes and phase4/README.md for regeneration.
