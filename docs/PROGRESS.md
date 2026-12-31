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

## 2026-12-31 — Phase 2 executed
User ZIP confirms Build 15. Actual nonblank rows 4645, identical lines to mirror. All 225 scans processed, 106 candidate binomials, 92 exact matches with complete NDexp tree coverage. 89 species with lifespan, 45 with metabolism in that cohort. 15 conflicts and 14 unmatched labels remain outside inference, seven candidate names await verification. No species added for significance.
- Eight requested feature dimensions, curves and 51 association rows saved in results/phase2/verified. See docs/PHASE2.md. All efficiencies and H1 counts independently recomputed. Initial layout-dependent shortest-path error resolved by contiguous arrays and Dijkstra.
- Lifespan versus H1 total rho -0.552, adjusted PGLS beta -0.207, P 0.121. No primary PGLS test survived BH (minimum q 0.371). Density sensitivity also negative for discovery. Exploratory only.
- Next evaluate posterior trees, scan reliability and acquisition confounding, review 29 labels and quantitatively align structural TDA baseline. Preserve ecological and other charter dimensions.

## 2026-12-31 — Phase 3 broad-discovery direction approved
- [x] Defined expanded scope across life history/ageing, physiology/metabolism, ecology/behavior and evolutionary context.
- [x] Defined candidate external sources: AnAge, EltonTraits and PanTHERIA, subject to provenance and coverage audit.
- [x] Specified a trait-by-feature discovery matrix, variable-specific N reporting, model diagnostics and multiple-testing rules.
- [ ] Complete Phase 2 audit: TDA filtration, robustness endpoints, scan reliability, posterior-tree sensitivity.
- [ ] Build trait_inventory.csv and feature_dictionary.csv.
- [ ] Match added trait sources against the frozen MaMI species crosswalk and publish coverage_report.md.
- [ ] Run broad discovery matrix only after trait definitions and test families are recorded.
- [ ] Publish complete null and positive results with diagnostics; do not select only significant pairs.

See docs/BROAD_DISCOVERY_PLAN.md. No new Phase 3 data or results are claimed by this planning commit.

## 2026-12-31 — Phase 3 Broad Discovery
- Phase 3A–F run locally. 225 scans per network definition, 92 matched species. 46 trait/contrast rows, 29 network features. 9628 planned records, 8004 estimable. Primary Brownian PGLS BH 5/1102, global BH 308/8004 across all methods. No top-five pair passed global BH in all settings. The two metabolic measures overlap by 31 species. Review collinearity and artificial H1 endpoints before follow-up.
- 3G remains open. Only 1/7 listed Primate Brain Bank MRI species matches. See external_screen.csv. Keep ecology, social structure, domestication, ageing and the D-003 numeric TDA comparison open.
- See PHASE3_REPORT.md for report text and results/phase3/ for local files (including report.md with working relative links). Checks in atlas_qa.py passed. Local Chrome headless rendered 1380 cells including 46 trait labels and five stars.
- Reproduce after Phase 2 using the same Python environment and requirements-phase2.txt. From repository root run python scripts/atlas_sources.py, then atlas_alt.py, atlas_data.py, atlas_models.py, atlas_cap.py, atlas_diagnostics.py, atlas_view.py, atlas_qa.py in scripts/ in order. Use a fresh output directory for a new run. Logs in original run captured by shell redirection.

## 2026-12-31 — Discovery rules and findings ledger
Updated AGENTS.md, charter and workflow. Opened RESEARCH_FINDINGS.md with provisional F01–F07 assessments from existing outputs. Verified the gestation contrast counts against atlas.csv. No models rerun. Pending checks include metabolic collinearity and filtration, strict-match composition, deer leverage, bat clustering after acquisition controls, sparse habitat levels, gestation overlap and lifespan across trees. External confirmation remains open without blocking exploratory retention.

## 2026-12-31 — Phase 4
A–F executed. See phase4/README.md, report.md, manifest.json and logs. 67500 random networks, 1314 filtration runs, 2250 thin replicates, 37800 damage rows, 2578 regression tests and 88 nested scores verified. Phase 3 retained. Corrected pandas order encoding before the successful CV run and separated resolution-specific missingness in bat models. No external validation. Next investigate matched budgets, alternative bridge attacks, phylogenetic tree uncertainty and order-blocked replication. F01 and F04 updated, F08–12 added.
