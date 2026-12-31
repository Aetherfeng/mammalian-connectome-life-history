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

## 2026-12-31 — Local audit supersedes bootstrap status
Ran scripts/download_data.py (MaMI MD5 passed, official AnAge connection timed out), scripts/inspect_archives.py and scripts/audit.py. See data/README.md for exact hashes, versions and retry. Provisional coverage only. Official Build 15 release notes report 4671 entries, mirror has 4645. Do not infer which records differ from totals.
- info.csv and extra_info.csv each link 225 unique scans. All conn_100 matrices pass basic shape, finite, nonnegative, symmetric and nonempty edge checks. No imaging quality certification. conn_50 and conn_150 each have 226 matrices, 216 exact links, 10 unlinked files and 9 missing scan names. list1 has 125 rows, n sums to 227, Mountain Gazelle is list-only.
- 124 labels minus 15 unresolved conflicts and 14 absent exact matches yield 95 labels, 92 unique keys after dog/wolf, pig/boar and rabbit pairs. Build 14 and mirror matched the same labels. Mirror lifespan plus adult weight 89, plus metabolism 45. Acceptable/high gives 87 and 44. Requiring both MaMI tables gives 60 and 32 before quality filtering. Both IMR and MRDT individually available for four.
- Next verify current official ZIP, reconcile names and matrix links, check scan quality, brain units and phylogeny. Preserve all charter dimensions. No model, association test or novelty claim.
