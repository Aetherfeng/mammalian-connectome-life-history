# Mammalian Connectome & Life-History

Cross-species analysis of mammalian structural brain networks and their associations with longevity, ageing, metabolism, body size, and ecological/life-history traits.

**Status:** project setup / data audit. No scientific results have been generated yet.

## Research idea

Use the public MaMI mammalian connectome matrices as network data and join them, at the species level, with AnAge life-history and longevity traits. Additional ecological and phylogenetic covariates may be added after their provenance and species overlap are audited.

The central question is not simply whether one network metric correlates with lifespan. It is whether reproducible aspects of mammalian connectome organization are associated with life-history traits after accounting for body/brain size, phylogenetic relatedness, repeated scans, missingness, and multiple testing.

## Data sources

| Source | Contents | Official source |
|---|---|---|
| MaMI v3 | Connectivity matrices from 225 scans across 124 mammalian species | https://doi.org/10.5281/zenodo.7143143 |
| AnAge | Animal longevity and life-history traits; Build 15 lists 4,671 entries | https://genomics.senescence.info/species/ |
| MaMI TDA follow-up | Public 2026 TDA-derived results; must be reviewed for novelty positioning | https://zenodo.org/records/23338764 |

Do not commit downloaded raw datasets unless redistribution is explicitly permitted. Use `data/raw/` locally (git-ignored) and commit only provenance, scripts, and permitted derived outputs.

## Protected project scope

Read [AGENTS.md](AGENTS.md) and [Project Charter](docs/PROJECT_CHARTER.md) before making changes. Scope reductions require a documented decision; they must never happen silently.

## Initial workflow

1. Download the small MaMI matrix archive (6 MB; not the 9 GB raw-results archive).
2. Download the AnAge tab-delimited archive.
3. Inventory archive contents, checksums, schemas, scan IDs, and species labels.
4. Build an explicit species crosswalk; do not fuzzy-match silently.
5. Extract network features per scan, then aggregate or model repeated scans at species level.
6. Join life-history traits and report variable-specific sample sizes.
7. Run baseline associations, then phylogenetically informed and robustness analyses.
8. Review existing MaMI TDA work before defining any TDA novelty claim.

## Repository layout

```
data/
  README.md              # provenance and download instructions
  raw/                   # local raw archives; ignored by Git
  interim/               # local intermediate files; ignored by Git
  processed/             # local processed tables; ignored by Git
docs/
  PROJECT_CHARTER.md
  DECISIONS.md
  PROGRESS.md
notebooks/               # exploratory notebooks
src/                     # reusable analysis code
scripts/                 # reproducible command-line workflows
tests/                   # tests and synthetic fixtures
results/                 # generated results; ignored by Git
figures/                 # generated figures; ignored by Git
```

## Reproducibility

Python setup instructions will be added after the initial file inventory. Do not infer the matrix file format or data schema from filenames alone; inspect the downloaded archive first.

## Citation

Please cite the original MaMI dataset and AnAge source according to their official citation guidance. See [data/README.md](data/README.md).

## Current limitations

- The execution environment used to initialize this repository could not resolve the external dataset hosts during download. No raw data are claimed to have been downloaded yet.
- Species overlap between MaMI and each AnAge variable is not yet known.
- MaMI contains 225 scans, including repeated scans, for 124 species; scans are not independent species-level observations.
- The MaMI parcels are data-driven connectivity parcels, not universally named anatomical regions.

## Phase 4 · Deep Discovery
[Results](phase4/report.md) · [Methods](phase4/README.md) · [Findings ledger](docs/RESEARCH_FINDINGS.md) · [Manifest](phase4/manifest.json)
