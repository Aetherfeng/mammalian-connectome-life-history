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
