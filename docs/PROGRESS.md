# Progress

## 2026-12-31 — Repository bootstrap
- [x] Confirmed repository exists: Aetherfeng/mammalian-connectome-life-history.
- [x] Added project-wide Codex guardrails.
- [x] Added project charter and decision log.
- [x] Identified MaMI v3 small matrix archive: data.zip, 6.0 MB.
- [x] Identified AnAge official zipped tab-delimited dataset endpoint.
- [ ] Download MaMI data.zip locally.
- [ ] Download AnAge dataset.zip locally.
- [ ] Inspect archive members, checksums, and schemas.
- [ ] Build scan/species inventory and exact species crosswalk.

## Blocker
The current execution container could not resolve zenodo.org or genomics.senescence.info (DNS/network failure). No raw data files were downloaded in this session. Retry using the commands in data/README.md from the user's local machine or a network-enabled environment.

## Next actions
1. Download the two small archives into data/raw/.
2. Run archive inventory scripts (to be added after file formats are confirmed).
3. Update this log with exact file sizes and SHA-256 checksums.
