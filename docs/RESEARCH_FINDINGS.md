# Research findings ledger

Apply the [project discovery rules](../AGENTS.md). This ledger tracks questions and their history. The complete result tables preserve every test, including nulls, sparse contrasts and unestimated models. Grouping correlated measures here does not establish replication.

## Entry format

Copy for each new candidate. Append dated changes under its stable ID, preserving the original judgment.

- ID, date, question, phase and source rows or file paths
- Evidence including N, estimates, uncertainty, test family, multiplicity and related observations
- A. Evidence grade and rationale using the four labels in AGENTS.md
- B. Scientific-interest grade and rationale using High, Medium or Low
- Publication readiness including the strongest defensible claim and the boundary on stronger claims
- Diagnostics completed and pending, alternative biological and technical explanations
- Next discriminating experiment, expected informative contrast and reason for any revision

## 2026-12-31 · Initial provisional assessments

These judgments interpret existing results. They add no tests or changes to the [locked protocol](PHASE3_LOCK.md). See the [Phase 3 report](PHASE3_REPORT.md), local results/phase3/all_tests.csv, sensitivity.csv, posthoc_diagnostics.csv, leave_order_out.csv and leave_species_out.csv. Phase 2 estimates are in results/phase2/verified/exploratory_associations.csv. All entries remain open.

### F01 · Metabolism and longest H1 interval

- **A. Preliminary statistical support.** AnAge metabolic rate and PanTHERIA oxygen use gave negative PGLS slopes at N=46 and 34, primary q=0.0033 and 0.029. They share 31 species and nearly identical ranks. Neither strict subset passed global FDR.
- **B. High.** Does metabolic scaling track loop structure, or does network construction create this pattern?
- **Publication readiness.** Report an exploratory association conditional on the model. An independent energetic mechanism remains unverified.
- **Uncertainty and next experiment.** Removing Carnivora attenuated the AnAge slope from −3.43 to −0.56. Size collinearity and artificially closed loops are plausible explanations. Compare capped and uncapped persistence in the same mass ranges and orders, with scan quality and resolution matched. Examine metabolic measurement provenance.

### F02 · Population density and attack tolerance

- **A. Preliminary statistical support.** Targeted AUC and the random-minus-targeted gap share one component. Both primary q values were about 0.031 at N=56. Both slopes reversed at strict N=32.
- **B. High.** Ecological differences and taxonomic selection could produce distinguishable patterns.
- **Publication readiness.** Report the reversal. A general direction of association is unresolved.
- **Uncertainty and next experiment.** Single-species deletions retained direction. Separate loss of species from scan reassignment by fitting the original aggregation on the same 32 keys before changing aggregation. Compare order balance, density provenance, size collinearity, resolution and SNR across retained and excluded taxa.

### F03 · Body temperature and maximum node strength

- **A. Exploratory observation.** Primary q=0.0415 at N=60. The strict estimate was near zero at N=43 and deletion of Cervus elaphus reversed the slope.
- **B. Medium.** Temperature-linked physiology and tractography scaling are competing explanations.
- **Publication readiness.** Describe leverage and model dependence only.
- **Next experiment.** Verify temperature measurement conditions and deer identity. Compare maximum strength with upper quantiles after accounting for total streamline load, resolution, order and size.

### F04 · Eight-species bat cluster

- **A. Exploratory observation.** All eight members of one fixed Ward cluster were bats. Seven other bats belonged to other clusters. See order_clusters.csv and cluster_quality.csv.
- **B. High.** Flight-related specialization, brain size and acquisition differences offer distinct hypotheses.
- **Publication readiness.** Describe the observed partition only. Its evolutionary interpretation is unresolved.
- **Next experiment.** Compare within-bat variation and matched non-bats on size, SNR and resolution. Assess cluster membership under density adjustment, alternative edge definitions and species resampling. Record any lack of common support.

### F05 · Habitat breadth and strength variability

- **A. Preliminary statistical support.** The quadratic screen gave global q=0.00049. Only 4 of 74 species occupy the highest level, versus 56 and 14 at the lower levels.
- **B. Medium.** The pattern could reflect habitat specialization or sparse coding of a discrete trait.
- **Publication readiness.** Report a three-level contrast hypothesis. A continuous optimum is unsupported.
- **Next experiment.** Compare level-specific means with the quadratic model. Delete each highest-level species in turn and inspect leverage, order, measurement quality and network scale.

### F06 · Gestation, primates and strength heterogeneity

- **A. Preliminary statistical support.** Global interaction q=0.0030 at N=88, including 19 primates and 69 other species.
- **B. High.** Does developmental investment relate differently to network heterogeneity across lineages?
- **Publication readiness.** Report a candidate interaction. A primate-specific mechanism requires further evidence.
- **Next experiment.** Plot overlapping gestation ranges, assess leverage within groups and compare slopes within common support. Examine shared ancestry, allometry and acquisition differences.

### F07 · Longevity and network organization

- **A. Currently unsupported** for a stable adjusted lifespan association. The Phase 3 minimum primary q was 0.634 at N=89. Phase 2 raw lifespan versus H1 total had rho −0.552 and adjusted PGLS P=0.121.
- **B. High.** The difference between raw and adjusted estimates raises a question about shared ancestry and size scaling.
- **Publication readiness.** Report the null adjusted screen alongside raw results. No equivalence or absence of biological effects is established.
- **Next experiment.** On fixed species, compare size-only, phylogenetic, quality-restricted and capped-filtration models. Track uncertainty and influence across trees.

## Follow-up record

Keep additional nonlinear and interaction rows, including nulls, in all_tests.csv under their exact trait, feature, method and variant identifiers. Add a dated entry for each new candidate when interpreting it. Record inconclusive and contrary findings alongside supportive evidence. Strong confirmation requires independent external data. The current external coverage gap is documented in external_screen.csv.

## 2026-12-31 · Phase 4 follow-up

[Report](../phase4/report.md) and [all regression estimates](../phase4/summary/models.csv). The following grades concern the named observations. Strong external confirmation remains open. Keep F02, F03 and F05–F07 active with their previous diagnostics.

### F01 update · Weight budget
Evidence grade — Preliminary statistical support for measurement dependence. Scientific interest — High. Same 43 species, rank H1 maximum versus metabolism changed from −3.10 to +1.41 after thinning to 4000 units. Both signs persist after quality adjustment. Publication readiness — a within-data methods observation only. Sampling, ties and biological differences in density compete. Test a dose series using reprocessed tractograms.

### F04 update · Bat segregation
Evidence grade — Exploratory observation. Scientific interest — High. Seven of eight remain together after thresholding, yet joint residualization disperses them. Spectral connectivity and random attack AUC distinguish the eight from the other seven. Full phylogenetic intervals span zero. Publication readiness — descriptive partition only. Test matched resolution and density separately across independent acquisitions.

### F08 · H1 entropy and metabolic scaling
Evidence grade — Preliminary statistical support. Scientific interest — High. Six negative slopes across two filtrations and three scales share animals. At 300 nodes rank entropy beta −2.86, global q 0.0016, N 43. Temperature beta +0.50, N 57. Publication readiness — exploratory conditional association. Open intervals, temperature measurement conditions and size collinearity may explain it. Compare uncensored finite intervals and matched budgets by clade.

### F09 · Excess transitivity
Evidence grade — Preliminary statistical support. Scientific interest — High. Metabolic rate and degree-null transitivity Z, N 46, beta 3.10, strict subset 0.33. Publication readiness — report attenuation. Compare chain lengths, spatial nulls and common-species contrasts before invoking wiring constraints.

### F10 · Damage response
Evidence grade — Strong statistical support for within-sample directional consistency only. Scientific interest — High. Across 92 species targeted node removal reduced efficiency AUC relative to random in 92, targeted edges in 49. Publication readiness — simulated perturbation only. Compare bridge targeting with endpoint degree, more random runs and finer steps. Weaning mass half-loss signal (36 taxa) remains exploratory given steep attenuation under strict matching.

### F11 · Latent axes
Evidence grade — Preliminary statistical support for reproducibility of two axes. Scientific interest — Medium. Loading congruence medians 0.983 and 0.963. Publication readiness — descriptive axes. Repeated topology descriptors and resolution may dominate. Reweight families and bootstrap orders. Nocturnality on less stable PC4 remains exploratory given within-route q 0.374.

### F12 · Incremental prediction
Evidence grade — Currently unsupported for general improvement. Scientific interest — High. Across 11 targets, gains depended on split design. For 46 metabolic records order-held-out baseline R² was 0.970. Social group gains concentrated in primates and pooled R² remained negative. Publication readiness — internal benchmark. Test repeated partitions, order-balanced loss and independent scans.
