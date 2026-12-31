# Decision Log

Record consequential methodological and scope decisions here. Do not silently change the charter.

## D-001 — Species-level comparative unit
- Status: accepted
- Decision: species is the primary unit for cross-species life-history association.
- Reason: repeated scans within a species are not independent life-history observations.
- Consequence: scan-level measurements must be aggregated or modeled hierarchically.

## D-002 — No anatomical labels inferred from parcel IDs
- Status: accepted
- Decision: MaMI K-means connectivity parcels remain unlabeled data-driven parcels unless validated spatial registration is available.
- Reason: parcel index is not an anatomical identity or cross-species homology claim.

## D-003 — TDA novelty positioning
- Status: pending literature review
- Evidence: a MaMI TDA results dataset was published on Zenodo in October 2026: https://zenodo.org/records/23338764.
- Decision: do not claim first TDA application to MaMI. Review its methods, data products, and papers before defining a distinct contribution.

## D-004 — Raw data distribution
- Status: accepted
- Decision: raw archives remain local and git-ignored; repository contains scripts, metadata, checksums, and citations unless redistribution terms explicitly permit more.

## D-005 — Provisional coverage rules, pending review
Count unique lower-case genus and epithet pairs. Collapse subspecies for coverage only. Preserve all labels, including domestic and wild forms, for later sensitivity analysis. Use info.csv and expand list1.csv genus initials by Name. Flag incompatible keys, plus Colobus and Mara where text conflicts. Single-source keys include spelling issues such as Dego. No fuzzy matches. Secondary counts require two supporting tables (both) or at least one scan linked at all resolutions (all_k). Neither rule changes the charter. Quality sensitivity requires acceptable or high AnAge data quality, without certifying trait validity. Revisit conflicts using original specimen records and documented synonyms. Verify domestic forms before assigning species traits.

## D-006 — Exploratory phase 2, 2026-12-31
Use all conn_100 scans, average within binomial before inference. Preserve unmatched and conflicting labels. No candidate reassignments. Freeze the requested 89/45 cohorts. Binary positive-edge baseline, weighted modularity and strength, rank filtration, static degree attacks and random failure. Full settings in scripts and local manifest. Report all tests. Compare Spearman, size-adjusted OLS and Brownian PGLS with density sensitivity. BH by model and globally. After observing endpoint-sensitive H1 intervals, add an explicitly post hoc observed-edge integration check. No novelty claim. D-003 remains open for numeric reproduction and methods comparison. No charter changes.

## D-007 — Broad discovery scope, 2026-12-31
- Status: accepted as project direction; individual analyses remain subject to coverage and quality audit.
- Decision: expand beyond lifespan to life-history, physiology/metabolism, ecology/behavior and evolutionary context. Candidate sources include AnAge, EltonTraits and PanTHERIA.
- Reason: the MaMI species-level connectomes support a broader comparative question than a single lifespan association.
- Guardrails: build a trait inventory and coverage report before modeling; retain null results; predefine test families; report variable-specific N; correct for multiple testing; account for phylogenetic dependence; do not infer causation.
- Execution: first audit Phase 2 endpoints and phylogenetic sensitivity, then build the Phase 3 discovery matrix. No existing trait or feature dimension is silently removed.

## D-007a — Broad Discovery implementation, 2026-12-31
User expanded exploration across life history, physiology, ecology and clades. Retain the original charter and scope. Local lock e084093 preceded Phase 3 matrix estimation but not Phase 2. See PHASE3_LOCK.md for all eligibility, transformations, test families, sensitivities, validation and thresholds. PGLS with network outcome is the primary family. Global FDR includes all estimable models, including nonlinear and interaction screens. Leave-species-out, observed-only H1 maximum, additional density and acquisition adjustments are post hoc descriptive diagnostics. Never use an alternative fit as a replacement selected by P.
- Locomotion A vs T data were retrieved after the first run. Re-ran the entire matrix. Only 12 eligible, no additional P values. Paired domestic labels are not independent species. Data limitations and phylogenetic dependence preclude claims of coevolution or confirmed discovery.
- External Primate Brain Bank MRI listed seven species, one exact overlap, below 15. Continue searching for comparable independent data. Do not equate a second trait source or MaMI rescan with external validation.

## D-008 — Scientific discovery principle, 2026-12-31
Accepted by user instruction. Apply AGENTS.md to all phases. Grade statistical support and scientific interest separately, and state publication readiness independently. Retain nulls, sensitivity changes, distinctive clusters and nonlinear or interaction hypotheses. Investigate competing explanations and preserve updates in RESEARCH_FINDINGS.md. Existing test families and external confirmation requirements remain unchanged.

## D-009 — Phase 4 Deep Discovery
Separate exploratory family from Phase 3. All six routes retained. See phase4/README.md for methods. Post hoc weight thinning and influence checks are diagnostics. Do not interpret unequal edge budgets as pure resolution effects or predictive fold gains as external confirmation. Public outputs restricted to code, aggregate results, logs and manifest. Keep raw inputs and detailed tables local.
